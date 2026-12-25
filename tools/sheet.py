import sys
from PIL import Image
# sheet.py OUT COLUMNS WIDTH HEIGHT PICTURES...
o,c,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);f=sys.argv[5:]
s=Image.new('RGB',(c*w,(len(f)+c-1)//c*h))
for i,p in enumerate(f): s.paste(Image.open(p).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
s.save(o)
