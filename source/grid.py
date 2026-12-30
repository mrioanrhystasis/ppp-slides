import sys
from PIL import Image
pre, idxs, out = sys.argv[1], [int(x) for x in sys.argv[2].split(',')], sys.argv[3]
ims=[Image.open(f'{pre}_{i:02d}.png') for i in idxs]
w,h=ims[0].size; cols=2; rows=(len(ims)+1)//2
s=Image.new('RGB',(w*cols//2,h*rows//2),'white')
for j,im in enumerate(ims): s.paste(im.resize((w//2,h//2)),((j%cols)*w//2,(j//cols)*h//2))
s.save(out)
