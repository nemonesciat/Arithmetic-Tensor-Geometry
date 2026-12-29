import typst
try:
 typst.compile('admissible.typ',output='Admissible.pdf')
except typst.TypstError as e:
 print(e.diagnostic)
 raise
