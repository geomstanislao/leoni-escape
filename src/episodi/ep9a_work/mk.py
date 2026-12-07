import json,re,sys,base64,io
from PIL import Image
H={'40':184,'52':148,'9':165,'31':150}
def datauri(path,h,focus=(0.5,0.5),q=78):
    im=Image.open(path).convert('RGB'); W2,H2=430,2*h
    r=max(W2/im.width,H2/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=int((im.width-W2)*focus[0]); y=int((im.height-H2)*focus[1]); im=im.crop((x,y,x+W2,y+H2))
    b=io.BytesIO(); im.save(b,'WEBP',quality=q); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def swap(html,k,inner):
    m=re.search(r'(<svg viewBox="0 0 215 %d"[^>]*>)(.*?)(</svg>)'%H[k],html,re.S)
    return html[:m.start()]+m.group(1)+inner+m.group(3)+html[m.end():]
def img(uri,h): return '<image href="%s" x="0" y="0" width="215" height="%d" preserveAspectRatio="xMidYMid slice"/>'%(uri,h)
def prep(path,top=0.085):
    im=Image.open(path); w,h=im.size; im=im.crop((0,int(h*top),w,h)); p=path.split('/')[-1]+'.crop.png'; im.save('/home/user/pippit/'+p); return '/home/user/pippit/'+p
if __name__=='__main__':
    D='/mnt/user-data/uploads/Downloads/'
    src=json.load(open('/home/user/leoni/src/episodi/ep9a_work/ep9a_ricco.json'))
    out=dict(src)
    out['52']=swap(src['52'],'52',img(datauri(prep(D+'galea_veneziana_acquerello.png'),148,(0.5,0.75)),148))
    out['9']=swap(src['9'],'9',img(datauri(prep(D+'bussola_carta_nautica_acquerello.png'),165,(0.5,0.5)),165))
    json.dump(out,open('/home/user/pippit/ep9a_pippit.json','w'))
    for k,v in out.items(): print(k,len(v)//1024,'KB')
    out['31']=swap(src['31'],'31',img(datauri(prep(D+'nico_sofia_leo_galea.png',0.07),150,(0.5,0.4)),150))
    json.dump(out,open('/home/user/pippit/ep9a_pippit.json','w'))
    print('31',len(out['31'])//1024)
