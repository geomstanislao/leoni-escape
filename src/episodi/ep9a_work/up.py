from PIL import Image
import sys
S=sys.argv[1]
for n in ['40','52','9','31']:
    im=Image.open(f'{S}/card{n}.png'); im.resize((im.width*2,im.height*2),Image.LANCZOS).save(f'{S}/big{n}.png')
