"""Stand-in for manim, used only to read narration out of the video sources.

Every manim name is a Dummy that accepts any call, attribute or arithmetic, so a
scene's construct() runs in well under a second without rendering anything."""
import sys, types
class Dummy:
    __array_ufunc__ = None
    def __init__(self,*a,**k): pass
    def __call__(self,*a,**k): return Dummy()
    def __getattr__(self,n):
        if n.startswith('__') and n.endswith('__'): raise AttributeError(n)
        return Dummy()
    def __setattr__(self,n,v): pass
    def __iter__(self): return iter([])
    def __len__(self): return 1
    def __getitem__(self,k): return Dummy()
    def __array__(self,*a,**k):
        import numpy as np; return np.zeros(3)
    def __setitem__(self,k,v): pass
    def __contains__(self,k): return False
    def __bool__(self): return True
    def __enter__(self): return self
    def __exit__(self,*a): return False
    def __float__(self): return 0.0
    def __int__(self): return 0
    def __index__(self): return 0
    def __format__(self,s): return '0'
    def __str__(self): return ''
    def __hash__(self): return id(self)
    def __eq__(self,o): return self is o
    def __lt__(self,o): return False
    __gt__=__le__=__ge__=__lt__
    def __round__(self,*a): return 0
    def __abs__(self): return Dummy()
    def __neg__(self): return Dummy()
    __pos__=__invert__=__neg__
    def _op(self,*a): return Dummy()
    for _n in 'add sub mul truediv floordiv mod pow matmul and or xor lshift rshift'.split():
        locals()['__%s__'%_n]=_op; locals()['__r%s__'%_n]=_op
    del _n
class _SceneBase:
    def __init__(self,*a,**k): pass
    def __getattr__(self,n):
        if n.startswith('__'): raise AttributeError(n)
        return Dummy()
    time = 0.0
for _c in ['Scene','ThreeDScene','MovingCameraScene','ZoomedScene']:
    globals()[_c]=type(_c,(_SceneBase,),{})
class _Cfg(Dummy):
    pass
config=_Cfg()
import numpy as np
for _n in ['UP','DOWN','LEFT','RIGHT','UL','UR','DL','DR','ORIGIN','IN','OUT']:
    globals()[_n]=np.array([0.0,0.0,0.0])
PI=np.pi; TAU=2*np.pi; DEGREES=np.pi/180
SMALL_BUFF=0.1; MED_SMALL_BUFF=0.25; MED_LARGE_BUFF=0.5; LARGE_BUFF=1.0
DEFAULT_MOBJECT_TO_EDGE_BUFFER=0.5; DEFAULT_MOBJECT_TO_MOBJECT_BUFFER=0.25
def __getattr__(n):
    if n.startswith('__'): raise AttributeError(n)
    if n[:1].isupper() and n.isupper() is False: return type(n,(Dummy,),{})
    return Dummy()
__all__=[]  # star-import handled below
