import numpy as np,pickle,glob,gar,os
for g in('male','female'):
    B=gar.Body(g);SS=gar.standing(B);PV=SS[0];J=SS[1] if len(SS)>1 else None
    for f in sorted(glob.glob(f'out/{g}_*.npz')):
        k=os.path.basename(f)[len(g)+1:-4]
        try:z=np.load(f);p=pickle.load(open(f[:-4]+'.pkl','rb'))
        except Exception as e:print(k,e);continue
        x,w,PI=z['x'],z['w%d'%int(z['lv'])],z['PI'];nm=[q[0] for q in p['pieces']];r=[]
        for s in'LR':
            if 'c'+s in nm:
                m=np.unique(w[PI==nm.index('c'+s)]);q=x[m];
                # wrist of the standing body
                W=B.W/B.W.sum(1,keepdims=True);h=W[:,B.ix[s+' Hand']]>.35;fo=W[:,B.ix[s+' Forearm']]>.6;c0=PV[fo].mean(0);wr=PV[h&(W[:,B.ix[s+' Forearm']]>.2)].mean(0);d=wr-c0;d/=np.linalg.norm(d);t=(q-wr)@d;o=np.linalg.norm(q-wr-t[:,None]*d,axis=1);r.append('%s far %.3f along %.3f..%.3f'%(s,o.max(),t.min(),t.max()))
        if r:print(g,k,' | '.join(r),flush=True)
