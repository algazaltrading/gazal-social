"""Al Gazal photo pipeline: analyze -> report opportunities -> fix. Usage: gazal_enhance.py in.jpg out.jpg"""
import cv2, numpy as np, sys, json
def analyze(img):
    h,w=img.shape[:2]; g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    neu=(hsv[...,1]<45)&(g>110)&(g<235)  # bright neutral pixels only (white walls/floor), never product or styled dark backdrops
    a=lab[...,1][neu].mean()-128 if neu.mean()>0.05 else 0.0
    b=lab[...,2][neu].mean()-128 if neu.mean()>0.05 else 0.0
    r={"size":f"{w}x{h}","brightness":round(float(g.mean()),1),
       "contrast":round(float(g.std()),1),
       "sharpness":round(float(cv2.Laplacian(cv2.resize(g,(1600,int(1600*h/w))),cv2.CV_64F).var()),1),
       "cast_green_magenta":round(float(a),2),"cast_blue_yellow":round(float(b),2),
       "saturation":round(float(hsv[...,1].mean()),1),
       "clipped_highlights_%":round(float((g>250).mean()*100),2),
       "noise":round(float(np.median(np.abs(g.astype(np.float32)-cv2.medianBlur(g,3)))),2)}
    ops=[]
    if max(w,h)<2000: ops.append("upscale")
    if abs(a)>1.5 or abs(b)>2.5: ops.append("color_cast")
    if r["brightness"]<115: ops.append("brighten")
    if r["contrast"]<55: ops.append("contrast")
    if r["sharpness"]<350: ops.append("sharpen_strong")
    if r["saturation"]<45: ops.append("vibrance")
    if r["noise"]>2.5: ops.append("denoise")
    if w/h>1.9 and w>=3000: ops.append("ultrawide_lens_fix")
    r["opportunities"]=ops; return r
def fix(img,ops):
    h,w=img.shape[:2]
    if "upscale" in ops:
        s=2000/max(w,h); img=cv2.resize(img,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4)
        try:
            sr=cv2.detailEnhance(img,sigma_s=8,sigma_r=0.12); img=cv2.addWeighted(img,0.6,sr,0.4,0)
        except Exception: pass
        h,w=img.shape[:2]
    if "ultrawide_lens_fix" in ops:
        K=np.array([[w*.55,0,w/2],[0,w*.55,h/2],[0,0,1]],np.float32); D=np.array([-.08,.01,0,0],np.float32)
        nK,_=cv2.getOptimalNewCameraMatrix(K,D,(w,h),0); img=cv2.undistort(img,K,D,None,nK)
    if "denoise" in ops: img=cv2.fastNlMeansDenoisingColored(img,None,4,4,7,15)
    # white balance always (gentle), stronger if cast
    if "color_cast" in ops:  # correct using neutral pixels only
        hs=cv2.cvtColor(img,cv2.COLOR_BGR2HSV); gg=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        neu=(hs[...,1]<45)&(gg>110)&(gg<235); f=img.astype(np.float32); m=f[neu].mean(0)
        f*=(1+.7*(m.mean()/m-1)); img=np.clip(f,0,255).astype(np.uint8)
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB); L,A,B=cv2.split(lab)
    L=cv2.createCLAHE(clipLimit=2.0 if "contrast" in ops else 1.5,tileGridSize=(8,8)).apply(L)
    if "brighten" in ops:
        lut=np.array([((i/255)**0.92)*255 for i in range(256)],np.uint8); L=cv2.LUT(L,lut)
    img=cv2.cvtColor(cv2.merge([L,A,B]),cv2.COLOR_LAB2BGR)
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(np.float32); s=hsv[...,1]
    v=.22 if "vibrance" in ops else .12; hsv[...,1]=np.clip(s+(255-s)*v*(s/255),0,255)
    img=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
    amt=.7 if "sharpen_strong" in ops else .45
    bl=cv2.GaussianBlur(img,(0,0),1.5); img=cv2.addWeighted(img,1+amt,bl,-amt,0)
    return img
if __name__=="__main__":
    img=cv2.imread(sys.argv[1]); r=analyze(img); out=fix(img,r["opportunities"])
    cv2.imwrite(sys.argv[2],out,[cv2.IMWRITE_JPEG_QUALITY,94]); r["after"]=analyze(out); r.pop("after")["opportunities"]
    print(json.dumps({"file":sys.argv[1],**r},ensure_ascii=False))
