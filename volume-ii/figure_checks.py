"""Clearance checks for flat vector figures with centered labels."""
from reportlab.graphics.shapes import Circle, Line, String
from reportlab.pdfbase.pdfmetrics import stringWidth


def crosses(line, bounds):
    """Clip a segment against the label box expanded by half the stroke."""
    lo, hi = 0., 1.
    pad = line.strokeWidth / 2
    for x, end, left, right in ((line.x1, line.x2, *bounds[:2]),
                                (line.y1, line.y2, *bounds[2:])):
        if end == x:
            if not left-pad <= x <= right+pad:
                return False
            continue
        a, b = sorted(((left-pad-x)/(end-x), (right+pad-x)/(end-x)))
        lo, hi = max(lo, a), min(hi, b)
    return lo <= hi


def check_labels(name, drawing):
    labels = []
    for t in drawing.contents:
        if not isinstance(t, String):
            continue
        size = t.fontSize
        half = stringWidth(t.text, t.fontName, size)/2 + 1.5
        l, r = t.x-half, t.x+half
        b, u = t.y-.22*size-1, t.y+.76*size+1
        for left, right, bottom, top, text in labels:
            if l < right and r > left and b < top and u > bottom:
                raise ValueError(f'{name} labels {text!r} and {t.text!r} overlap')
        labels.append((l, r, b, u, t.text))
        for shape in drawing.contents:
            if isinstance(shape, Line) and crosses(shape, (l, r, b, u)):
                raise ValueError(f'{name} line too close to {t.text!r}')
            if isinstance(shape, Circle):
                dx = max(l-shape.cx, shape.cx-r, 0)
                dy = max(b-shape.cy, shape.cy-u, 0)
                if dx*dx + dy*dy <= shape.r**2:
                    raise ValueError(f'{name} dot too close to {t.text!r}')
