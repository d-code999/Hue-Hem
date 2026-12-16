import numpy as np, cv2, torch, spandrel, time
from PIL import Image
m=spandrel.ModelLoader().load_from_file('/tmp/claude-0/s/150566073075/scratchpad/esr/anime6B.pth').eval()
torch.set_num_threads(4)
boards={f:cv2.imread(f'board{f}.png') for f in 'AB'}; T={f:np.load(f'tiles{f}.npy') for f in 'AB'}
def tile(f,i):
    x0,y0,x1,y1=T[f][i]; return boards[f][y0+2:y1-2,x0+2:x1-2].copy()
def sharp(im): return cv2.Laplacian(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.CV_64F).var()
def clean(im):
    h,w=im.shape[:2]; c=im[:40,:70]; g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)
    dark=(g<75).astype(np.uint8); ys,xs=np.where(dark)
    mask=np.zeros((h,w),np.uint8)
    if len(xs)>30:
        x1,y1=min(xs.max()+3,69),min(ys.max()+3,39); mask[:y1+1,:x1+1]=255
    return cv2.inpaint(im,mask,5,cv2.INPAINT_TELEA), mask.sum()>0
for i in range(43):
    a,b=tile('A',i),tile('B',i); pick='A' if sharp(a)>sharp(b) else 'B'; im=a if pick=='A' else b
    im,had=clean(im); cv2.imwrite(f'tiles/S{i+1:02d}.png',im)
    t=time.time()
    x=torch.from_numpy(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).permute(2,0,1).float().unsqueeze(0)/255
    with torch.no_grad(): y=m(x).clamp(0,1)[0].permute(1,2,0).numpy()
    Image.fromarray((y*255).round().astype(np.uint8)).save(f'images/S{i+1:02d}.png')
    print(f'S{i+1:02d}',pick,im.shape[1],'x',im.shape[0],'badge' if had else 'nobadge',round(time.time()-t,1),'s',flush=True)
