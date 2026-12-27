import sys, io, contextlib, os
os.environ['OHNE_BOX']='1'
import render as RD
for k in sys.argv[1:]:
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): RD.render([k])
    w=[l for l in buf.getvalue().splitlines() if '!!' in l]
    print(k, 'WARN' if w else 'ok', w)
