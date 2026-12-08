import sys,os,json
sys.path.insert(0,'/home/user/sorgenti/src/episodi/g2611_work'); sys.path.insert(0,'/home/user/sorgenti/src/escA')
from lib import *
from common import card_front, svg, hid
b=[R(0,0,215,150,'#cde')]
b.append(L(0,100,215,100,'#000',1))
b.append(nico(30,100,.5)); b.append(sofia(70,100,.5)); b.append(toni(110,100,.5)); b.append(leo(150,100,.4)); b.append(becco(190,100,.5))
b.append(nico(30,100,1.0)) if 0 else None
s=svg(150,''.join(b),'t','')
json.dump({'t':card_front('LUOGO',1,'TEST',150,s,text='x')},open('/tmp/claude-0/s/t.json','w'))
