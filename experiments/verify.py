"""Run both experiments independently, compare their records and test failures."""
import importlib.util
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT/name/'run.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


first = load('01-orbits')
second = load('02-seven-products')


class Experiments(unittest.TestCase):
    def test_rebuild(self):
        with tempfile.TemporaryDirectory() as tmp:
            for folder, name in [('01-orbits', 'census.csv'), ('02-seven-products', 'ledger.csv')]:
                with self.subTest(folder=folder):
                    script = ROOT/folder/'run.py'
                    path = Path(tmp)/name
                    subprocess.run([sys.executable, str(script), '--csv', str(path)],
                                   cwd=tmp, check=True, capture_output=True, text=True)
                    self.assertEqual(path.read_text('utf8'), (script.parent/name).read_text('utf8'))

    def test_basis_and_order(self):
        f = first
        self.assertEqual(f.bits(f.I), (1,0,0,1))
        for i,j,k,l in product(range(2), repeat=4):
            self.assertEqual(f.multiply(1 << (2*i+j), 1 << (2*k+l)),
                             1 << (2*i+l) if j == k else 0)
        self.assertEqual(f.cost(f.recipe(f.I, f.I, f.I)), (5,5,8))
        self.assertEqual(f.cost(f.recipe(f.I, 11, f.I)), (7,7,8))

    def test_triangle_prediction(self):
        # Predict costs by which nonzero column is sent to (1,1).
        f = first
        def heavy(m):
            return next(x for x in (1,4,5) if f.multiply(m,x)==5)
        for a,b,c in product(f.INVERSE, repeat=3):
            x,y,z = map(heavy, (a,b,c))
            self.assertEqual(sum(f.cost(f.recipe(a,b,c))),
                             18+2*((x!=y)+(y!=z)+(z!=x)))

    def test_broken_orbit(self):
        f = first
        # Delete the contribution of the first term to the upper left corner.
        rows = list(f.recipe(f.I,f.I,f.I))
        l,r,w = rows[0]
        rows[0] = l,r,w^1
        with self.assertRaisesRegex(ValueError, 'X=1000, Y=1000'):
            f.verify(rows, [(1,1,1)])

    def test_broken_sign(self):
        g = second
        rows = list(g.ROWS)
        weight, v = rows[4]
        rows[4] = -weight, v
        with self.assertRaisesRegex(ValueError, 'aaa: 1/2 != 0'):
            g.ledger(rows)

    def test_slices_and_fractional_inputs(self):
        g = second
        self.assertEqual(g.determinant(), (['dcba','c0a0','ba00','a000'],{'aaaa':1}))
        # Collect the nine addresses directly as four output expressions.
        x = (g.Q(-1,2), 2, -3, 5)
        y = (4, g.Q(2,3), 0, -7)
        a,b,c,d = x
        e,f,h,k = y
        self.assertEqual(g.evaluate(g.ROWS,x,y),
                         (a*k+b*h+c*f+d*e, a*h+c*e, a*f+b*e, a*e))


if __name__ == '__main__':
    unittest.main(verbosity=2)
