import typst
try:
 typst.compile('positive.typ',output='Positive.pdf')
except typst.TypstError as e:
 print(e.diagnostic)
 raise
