# makes one garment: sewing, falling, and a picture to look at.   python3 run.py male tee [levels]
import sys,time,os
os.environ['TMPS']=str(os.getpid())
import sys;sys.path.insert(0,'.')
import numpy as np,gar,sim,garms
def one(g,kind,B,SS,lv=2,pic=True):
    t=time.time();G,mat,o=garms.make(kind,B);G.start();nh=o.pop('nohead',0);S=SS
    if kind in garms.BOTS:S=[SS[len(SS)-1]] # legs do not move
    if nh:
        yy=SS.o[1]+sim.H*np.arange(SS.g0.shape[1]);keep=SS.g0.copy();SS.g0[:,yy>(1.575 if g=='male' else 1.51)]=.075
    sim.hang(G,S,mat,levels=lv,log='-v' in sys.argv,**o)
    if nh:SS.g0[:]=keep
    h_=G.hist+[(G.F,len(G.U),G.w)];np.savez(f'out/{g}_{kind}.npz',x=G.x,U=G.U,PI=G.PI,lv=lv,**{f'F{i}':q[0] for i,q in enumerate(h_)},**{f'n{i}':q[1] for i,q in enumerate(h_)},**{f'w{i}':q[2] for i,q in enumerate(h_)})
    import pickle;pickle.dump({'pieces':[(p.name,[(a,np.asarray(b)) for a,b in p.edges],p.part) for p in G.pieces],'BE':G.BE,'sew':G.sew,'waist':getattr(B,'waist',0)},open(f'out/{g}_{kind}.pkl','wb'))
    if pic:
        import rend;y=.62 if kind in garms.BOTS else .95 if kind in('kdress','adress','maxi','coat','kurta') else 1.15;d=3.0 if kind not in('kdress','adress','maxi','coat','kurta') else 4.2
        rend.sheet(f'/home/claude/work/v9/s/g_{g}_{kind}.png',G,PV[g],B.f,cams=[((0,y+.05,d),(0,y,0)),((d*.66,y+.15,d*.7),(0,y,0)),((-d*.4,y+.15,-d*.93),(0,y,0))],w=360,h=500,spp=6)
    d=np.linalg.norm(G.x[G.w[G.F[:,0]]]-G.x[G.w[G.F[:,1]]],axis=1);print(g,kind,'%.1fs'%(time.time()-t),'points',G.n,'nan' if not np.isfinite(G.x).all() else '',flush=True)
PV={}
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);g=sys.argv[1];ks=garms.ALL if sys.argv[2]=='all' else sys.argv[2].split(',');lv=int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3].isdigit() else 2;pic='-p' in sys.argv;B=gar.Body(g);SS=gar.Series(B);PV[g]=gar.standing(B)[0]
    for k in ks:
        try:one(g,k,B,SS,lv,pic)
        except Exception as e:
            import traceback;print(g,k,'ERROR',repr(e)[:300],traceback.format_exc()[-400:],flush=True)
