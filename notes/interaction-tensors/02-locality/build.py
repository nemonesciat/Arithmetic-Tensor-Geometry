import typst
try:
 typst.compile('locality.typ',output='Locality.pdf')
except typst.TypstError as e:
 print(e.diagnostic)
 raise
