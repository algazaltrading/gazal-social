import numpy as np, glob, os
from PIL import Image, ImageDraw
T='/tmp/claude-tool-results/7e6f2db1-1494-5ddb-9f0d-ab63f802ff5a/'
def f(tag): return glob.glob(T+f'mcp-Adobe-blob-*-{tag}-*.jpg')[0]
pairs={'post':('19hso7','7yqp52'),'story':('kiocx2','t1dk60'),'s0':('i74fba','wneaf2'),'s1':('d4sf3t','ydva1r'),'s2':('2gym0m','t2vinz'),'s3':('seaf5a','tjvsif'),'s4':('1oexux','798yqy'),'end':('egpeyr','au5dpw')}
def matte(k,w):
    K=np.asarray(Image.open(f(k)).convert('RGB')).astype(np.float32)
    W=np.asarray(Image.open(f(w)).convert('RGB')).astype(np.float32)
    a=1-((W-K).mean(axis=2))/255.0
    a=np.clip((a-0.04)/0.96,0,1)
    C=np.where(a[...,None]>0.01, K/np.maximum(a[...,None],1e-3),0)
    C=np.clip(C,0,255)
    out=np.dstack([C,a*255]).astype(np.uint8)
    return Image.fromarray(out,'RGBA')
for n,(k,w) in pairs.items():
    matte(k,w).save(f'mat/{n}.png')
print('ok')
