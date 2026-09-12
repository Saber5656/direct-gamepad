"""Read-only local inventory; no root, rfkill, pairing, or Wi-Fi reconfiguration."""
import json,platform,shutil
from pathlib import Path

def inventory():
 interfaces=[]
 base=Path('/sys/class/net')
 if base.exists():
  for p in sorted(base.iterdir()):
   if (p/'wireless').exists():interfaces.append({'name':p.name,'wireless':True,'tsfCandidateExists':(p/'tsf').exists()})
 return {'hostOS':platform.system(),'kernel':platform.release(),'interfaces':interfaces,'tools':{k:bool(shutil.which(k)) for k in ['iw','ffmpeg','pkg-config']},'compatibility':'UNVERIFIED','radioActionsPerformed':False,'note':'Interface presence does not prove AP, TSF export, firmware, pairing or compatibility.'}
if __name__=='__main__':print(json.dumps(inventory(),indent=2))
