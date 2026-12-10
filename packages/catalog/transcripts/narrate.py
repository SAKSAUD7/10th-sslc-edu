"""Print the narration of one ACE video by running its Manim scenes against a stand-in manim.

Usage: python3 narrate.py <video>/source <out.json>
"""
import sys, os, json, importlib, contextlib, traceback, re, builtins
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ACE = os.path.join(ROOT, 'tools', 'ace')
src, out = sys.argv[1], sys.argv[2]
sys.path[:0] = [os.path.join(HERE, 'fake'), src, ACE]
import manim
import numpy as np
D = manim.Dummy
# names used unqualified: inject common manim names into builtins so star import gaps resolve
NAMES = set()
for f in os.listdir(src):
    if f.endswith('.py'):
        NAMES |= set(re.findall(r'\b([A-Z][A-Za-z0-9]+|[a-z_]+[a-z0-9_]*)\b', open(os.path.join(src,f)).read()))
for p in [os.path.join(ACE, 'ace.py')] + ([os.path.join(src, 'ace.py')] if os.path.exists(os.path.join(src, 'ace.py')) else []):
    NAMES |= set(re.findall(r'\b([A-Za-z_][A-Za-z0-9_]*)\b', open(p).read()))
import keyword
for n in NAMES:
    if keyword.iskeyword(n) or hasattr(builtins, n) or n in vars(manim) or n.startswith('_'): continue
    if n.isupper(): setattr(manim, n, D())
    elif n[:1].isupper(): setattr(manim, n, type(n, (D,), {}))
    else: setattr(manim, n, D())
manim.__all__ = [n for n in dir(manim) if not n.startswith('_')]
lines = []
_max,_min,_next=builtins.max,builtins.min,builtins.next
def _safe(f):
    def g(*a,**k):
        try: return f(*a,**k)
        except (ValueError,TypeError,StopIteration): return D()
    return g
import itertools
_zip=builtins.zip
def zip2(*a, **k):
    if all(isinstance(x,D) for x in a): return _zip()
    return _zip(*[itertools.repeat(D()) if isinstance(x,D) else x for x in a])
builtins.zip=zip2
def next2(it, *d):
    try: return _next(it, *d)
    except StopIteration:
        if 'contextlib' in sys._getframe(1).f_code.co_filename: raise
        return 0
builtins.next=next2
builtins.max=_safe(_max); builtins.min=_safe(_min)
for fn in ['array','asarray','linspace','arange']:
    setattr(np, fn, _safe(getattr(np, fn)))
mods = [m for m in sys.modules]
main = [f for f in os.listdir(src) if re.match(r'ch\d\d_\d\d\.py$', f)][0]
@contextlib.contextmanager
def say(self, text, *a, **k):
    lines.append(ace.split_text(text)[0] if hasattr(ace, 'split_text') else text); yield D()
import ace
ace.tts = lambda s: ('', 1.0)
for cls in list(vars(ace).values()):
    if isinstance(cls, type) and 'say' in vars(cls): cls.say = say
m = importlib.import_module(main[:-3])
for modname, mod in list(sys.modules.items()):
    for cls in list(vars(mod).values()) if hasattr(mod,'__dict__') else []:
        if isinstance(cls, type) and 'say' in vars(cls): cls.say = say
scenes = sorted([v for k, v in vars(m).items() if isinstance(v, type) and re.fullmatch(r'P\d+', k)], key=lambda c: int(c.__name__[1:]))
errs = []
import signal
class TO(BaseException): pass
def _h(*a): raise TO('timeout')
signal.signal(signal.SIGALRM,_h)
for S in scenes:
    n0 = len(lines)
    try:
        signal.alarm(4); s = S.__new__(S); s.construct(); signal.alarm(0)
    except BaseException as e:
        signal.alarm(0)
        errs.append(f"{S.__name__}: {type(e).__name__}: {e} @ {[(fr.filename.split("/")[-1],fr.lineno) for fr in traceback.extract_tb(e.__traceback__)[-3:]]}")
json.dump({'lines': lines, 'errors': errs, 'scenes': len(scenes)}, open(out, 'w'))
print(len(scenes), len(lines), errs[:5])
