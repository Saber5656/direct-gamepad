"""Generate bounded RGB24 test frames, never a GamePad radio packet."""
import argparse,hashlib,json
from pathlib import Path

def frame(width:int,height:int,n:int)->bytes:
 if not (1<=width<=1920 and 1<=height<=1080 and n>=0):raise ValueError('invalid frame dimensions/index')
 out=bytearray(width*height*3);cx=(n*13)%width;cy=height//2
 for y in range(height):
  for x in range(width):
   i=(y*width+x)*3
   if abs(x-cx)<max(2,width//20) and abs(y-cy)<max(2,height//10):out[i:i+3]=bytes((238,197,98))
   else:out[i:i+3]=bytes((x*255//width,y*255//height,n%256))
 return bytes(out)

def main():
 p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);p.add_argument('--frames',type=int,default=1);p.add_argument('--width',type=int,default=854);p.add_argument('--height',type=int,default=480);a=p.parse_args()
 if not(1<=a.frames<=600 and 1<=a.width<=1920 and 1<=a.height<=1080):p.error('invalid count/dimensions')
 if a.frames*a.width*a.height*3>256*1024*1024:p.error('output limit: 256 MiB')
 a.output.parent.mkdir(parents=True,exist_ok=True);h=hashlib.sha256()
 with a.output.open('xb') as f:
  for n in range(a.frames):b=frame(a.width,a.height,n);f.write(b);h.update(b)
 print(json.dumps({'format':'rgb24','source':'SYNTHETIC_TEST_PATTERN_NOT_HARDWARE','width':a.width,'height':a.height,'frames':a.frames,'bytes':a.output.stat().st_size,'sha256':h.hexdigest(),'file':str(a.output)},indent=2))
if __name__=='__main__':main()
