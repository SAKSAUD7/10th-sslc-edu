from PIL import Image
import glob,re,sys
D=sys.argv[1]
fs=sorted(glob.glob(f'{D}/fr/*.png'),key=lambda p:(int(re.search(r'S(\d+)_',p).group(1)),p))
ims=[Image.open(f) for f in fs]; w,h=ims[0].size
cols=4
for part in range(0,len(ims),12):
    sub=ims[part:part+12]; rows=(len(sub)+cols-1)//cols
    sheet=Image.new('RGB',(w*cols,h*rows))
    for i,im in enumerate(sub): sheet.paste(im,((i%cols)*w,(i//cols)*h))
    sheet.save(f'{D}/sheet{part//12}.png'); print(sheet.size)
