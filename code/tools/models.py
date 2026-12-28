# packs the three scanner models for the page: topology and weights, squeezed, as text
import json,zlib,base64
D='/home/claude/pose/hm/package/models/';OUT='/home/claude/work/app/'   # models: npm package @vladmandic/human-models
def z(x):
    c=zlib.compressobj(9,zlib.DEFLATED,-15);return base64.b64encode(c.compress(x)+c.flush()).decode()
for src,key,out in[('movenet-lightning','movenet-lightning','m_movenet.js'),('selfie','selfie','m_selfie.js'),('facemesh','face','m_face.js')]:
    m=json.load(open(D+src+'.json'));b=open(D+src+'.bin','rb').read();t=m['modelTopology']
    for n in t['node']:n.pop('device',None)
    h=json.dumps({'m':t,'w':m['weightsManifest'][0]['weights']},separators=(',',':')).encode()
    open(OUT+out,'w').write("(window.PACK??={})['%s']=[\"%s\",\"%s\"];"%(key,z(h),z(b)))
