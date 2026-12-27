from rb import *
import sys
C=[('Female_Adult_17','f_idle_touch_hair_01',70,8,['#ff2e88','#7b4dff','#c8ff2e']),
('Male_Adult_12','m_idle_neutral_03',150,-14,['#00d9ff','#ff7a00','#ffe14d']),
('Female_Adult_12','f_idle_neutral_01',120,16,['#39ff88','#b04dff','#39ff88']),
('Male_Adult_17','m_idle_neutral_01',120,14,['#ff3b3b','#2e7bff','#ffffff']),
('Female_Adult_05','f_idle_neutral_03',150,-16,['#ffb300','#ff2bd6','#ff7ab8']),
('Male_Adult_18','m_idle_breathe_01',60,-18,['#c8ff2e','#00c2a8','#c8ff2e']),
('Female_Adult_11','f_idle_neutral_01',200,14,['#ff7a00','#ff2e63','#ffd21f']),
('Male_Adult_20','m_idle_neutral_03',60,18,['#b04dff','#00e5ff','#ff2bd6']),
('Female_Adult_08','f_idle_neutral_03',60,-12,['#2effd5','#ff4d2e','#fff04d']),
('Male_Adult_01','m_idle_neutral_01',220,-16,['#ffd21f','#ff2e88','#2e7bff']),
('Female_Adult_01','f_idle_breathe_01',60,16,['#4d7bff','#ffb300','#ff2bd6']),
('Male_Adult_09','m_idle_look_around_01',10,14,['#ff2e2e','#39ff88','#ffffff'])]
sel=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(C))
spp,W,H=(64,760,1400) if sys.argv[1]=='full' else (8,270,500)
for i in sel:
    n,a,f,y,p=C[i];arm,me=load(n);setup(spp);A=pose(arm,a,f)
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    for o in (arm,A):o.parent=e
    e.rotation_euler[2]=math.radians(y);lights(p);cam(W,H,loc=(0,-4.6,.98),to=(0,0,.945),lens=84);bpy.context.view_layer.update()
    go(f'/home/claude/work/cast/{i}.png');print('DONE',i,n,flush=True)
