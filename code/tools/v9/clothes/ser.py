import sys,time;sys.path.insert(0,'.')
import gar
t=time.time();B=gar.Body(sys.argv[1]);S=gar.Series(B);print(sys.argv[1],S.D.shape,time.time()-t)
