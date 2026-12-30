// poses. hands, feet, hips and head are given where they should be; every body bends itself to reach them (see STAGE pose)
// [id, name, where it comes from, pose, faces this way]
const POSES=[
['none','Natural','Just standing, breathing',null,0],
['shift','Weight on one leg','Greek statues, about 450 BC. Every model stand comes from this one',{hip:[-.045,-.014,0],pel:[0,-.10,.085],sp:[0,.08,-.12],hd:[.02,-.10,.05],fL:[.125,.088,.13,.35,0,1],fR:[-.05,.088,-.05,-.15,0,1],hL:[.245,.86,.05,.6,-.3,-.7],hR:[-.265,.88,-.01,-.6,-.3,-.7]},-.12],
['hip','Hand on hip','Paris salons, 1950s, and every catwalk since',{hip:[-.04,-.012,0],pel:[0,-.16,.07],sp:[0,.14,-.09],hd:[0,-.08,.04],fL:[.11,.088,.16,.3,0,1],fR:[-.045,.088,-.05,-.15,0,1],hL:[.185,1.005,.035,.95,-.05,-.55],wL:[0,-.9,.5],hR:[-.26,.88,.0,-.6,-.3,-.7]},.18],
['power','Both hands on hips','Power dressing, 1980s',{hip:[0,-.02,0],pel:[0,0,0],sp:[-.05,0,0],hd:[-.06,0,0],fL:[.20,.088,.02,.4,0,1],fR:[-.20,.088,.02,-.4,0,1],hL:[.185,1.01,.03,1,.0,-.5],wL:[0,-.9,.5],hR:[-.185,1.01,.03,-1,.0,-.5],wR:[0,.9,-.5]},0],
['arms','Crossed arms','Street style',{hip:[-.02,-.008,0],pel:[0,-.05,.03],sp:[-.03,.03,-.03],hd:[.02,0,.03],fL:[.13,.088,.05,.3,0,1],fR:[-.10,.088,0,-.2,0,1],hL:[-.10,1.19,.185,.75,-.75,-.05],wL:[.1,-.7,0],hR:[.095,1.145,.21,-.75,-.75,-.05],wR:[.1,.7,0]},0],
['pocket','Hands in pockets','Minimal shows, 1990s',{hip:[-.03,-.012,.02],pel:[-.04,-.05,.05],sp:[.05,.04,-.06],hd:[.03,-.04,.05],fL:[.13,.088,.08,.3,0,1],fR:[-.08,.088,-.02,-.2,0,1],hL:[.178,.90,.055,.85,-.15,-.55],wL:[.2,-.35,.15],hR:[-.178,.90,.055,-.85,-.15,-.55],wR:[.2,.35,-.15]},0],
['couture','Couture turn','Fashion houses in Paris, 1947 to 1957',{hip:[-.03,-.004,0],pel:[0,-.35,.04],sp:[-.06,.24,-.07],hd:[-.10,.30,.05],fL:[.035,.088,.17,.2,0,1],tL:[0,.35,0],fR:[-.03,.088,-.06,-.25,0,1],tR:[0,-.45,0],hL:[.165,1.03,-.02,.9,.05,-.6],wL:[0,-.9,.5],hR:[-.34,1.02,.14,-.7,-.3,-.6],wR:[-.5,0,.5]},.5],
['mod','Mod','London, 1960s: knees in, arms out',{hip:[0,-.016,0],pel:[0,0,0],sp:[.02,0,.03],hd:[.05,.08,.20],fL:[.135,.088,.03,-.2,0,1],tL:[0,-.42,0],fR:[-.135,.088,.03,.2,0,1],tR:[0,.42,0],hL:[.34,.93,.03,.5,-.2,-.8],wL:[0,0,.7],hR:[-.34,.93,.03,-.5,-.2,-.8],wR:[0,0,-.7]},0],
['stride','Big stride','Disco and wide legs, 1970s',{hip:[0,-.055,.02],pel:[0,.18,0],sp:[-.04,-.22,0],hd:[-.02,.06,0],fL:[.07,.088,.34,.1,0,1],fR:[-.09,.115,-.34,-.1,0,1],tR:[.45,0,0],hL:[.30,.92,-.20,.5,-.1,-.9],hR:[-.27,1.00,.24,-.6,-.6,-.3]},-.45],
['vogue','Vogue','Harlem ballrooms, New York, 1980s',{hip:[-.03,-.012,0],pel:[0,-.12,.08],sp:[-.05,.10,-.13],hd:[-.08,-.16,.10],fL:[.13,.088,.12,.3,0,1],fR:[-.05,.088,-.04,-.2,0,1],hL:[.02,1.86,.06,1,.25,.05],wL:[0,0,1.3],hR:[-.10,1.50,.17,-1,-.35,.15],wR:[-.3,0,-1.1]},.08],
['back','Over the shoulder','The end of the runway: the back of the dress first',{hip:[-.03,-.01,0],pel:[0,-.1,.06],sp:[0,.42,-.06],hd:[.02,.62,.02],fL:[.11,.088,.08,.3,0,1],fR:[-.05,.088,-.05,-.2,0,1],hL:[.185,1.0,.03,.95,-.05,-.55],wL:[0,-.9,.5],hR:[-.25,.88,-.02,-.6,-.3,-.7]},-2.35],
['collar','Hand on the collar','Tailoring shows',{hip:[-.03,-.010,0],pel:[0,-.08,.05],sp:[-.03,.07,-.06],hd:[.0,.10,.02],fL:[.12,.088,.12,.3,0,1],fR:[-.06,.088,-.03,-.2,0,1],hL:[.178,.90,.055,.85,-.15,-.55],wL:[.2,-.35,.15],hR:[-.075,1.33,.155,-.8,-.65,.1],wR:[-.2,.2,-.9]},.15],
['hair','Hand in the hair','Beauty campaigns, 1990s',{hip:[-.04,-.012,0],pel:[0,-.12,.09],sp:[-.04,.08,-.14],hd:[-.03,-.12,-.12],fL:[.13,.088,.13,.3,0,1],fR:[-.045,.088,-.04,-.2,0,1],hL:[.185,1.0,.03,.95,-.05,-.55],wL:[0,-.9,.5],hR:[-.13,1.66,.01,-1,.25,.10],wR:[0,0,-1.6]},.1],
['hero','Hero','Film posters and sportswear',{hip:[0,-.05,0],pel:[0,0,0],sp:[-.08,0,0],hd:[-.10,0,0],fL:[.29,.088,0,.5,0,1],fR:[-.29,.088,0,-.5,0,1],hL:[.36,.92,.05,.7,0,-.6],hR:[-.36,.92,.05,-.7,0,-.6]},0],
['slouch','Slouch','Grunge, Seattle and Paris, 1993',{hip:[-.03,-.02,.06],pel:[-.16,-.06,.06],sp:[.17,.05,-.07],hd:[.10,-.08,.11],fL:[.12,.088,.12,.3,0,1],fR:[-.08,.088,.02,-.2,0,1],hL:[.23,.84,.10,.6,-.2,-.7],hR:[-.178,.89,.06,-.85,-.15,-.55],wR:[.2,.35,-.15]},.1],
['open','Open the jacket','Showroom, so buyers see the lining',{hip:[-.02,-.01,0],pel:[0,-.05,.03],sp:[-.06,.02,-.03],hd:[-.03,.04,0],fL:[.13,.088,.08,.3,0,1],fR:[-.09,.088,0,-.2,0,1],hL:[.27,1.13,.20,.8,-.6,-.4],wL:[0,-.5,.3],hR:[-.27,1.13,.20,-.8,-.6,-.4],wR:[0,.5,-.3]},0],
['think','Hand on the chin','Studio portraits',{hip:[-.03,-.012,0],pel:[0,-.08,.06],sp:[.03,.06,-.07],hd:[.06,-.10,.06],fL:[.12,.088,.12,.3,0,1],fR:[-.06,.088,-.03,-.2,0,1],hL:[-.06,1.10,.19,.8,-.7,-.2],wL:[.1,-.7,0],hR:[-.035,1.415,.165,-.55,-.85,.2],wR:[-.6,.1,-.4]},.12],
['up','Arms in the air','Finale, everybody claps',{hip:[0,-.012,0],pel:[0,0,0],sp:[-.10,0,0],hd:[-.16,0,0],fL:[.16,.088,.02,.4,0,1],fR:[-.16,.088,.02,-.4,0,1],hL:[.40,1.86,.05,1,-.1,-.2],hR:[-.40,1.86,.05,-1,-.1,-.2]},0],
['bow','Thank you','The designer’s bow at the end',{hip:[0,-.02,-.07],pel:[.25,0,0],sp:[.42,0,0],hd:[.22,0,0],fL:[.07,.088,.02,.2,0,1],fR:[-.07,.088,0,-.2,0,1],hL:[.13,.78,.20,.7,-.2,-.6],hR:[.05,1.18,.30,-.8,-.6,0],wR:[0,.9,0]},.2],
['laugh','Laughing','Recorded from somebody who really laughed',{},0],
['say','Telling a story','Recorded while somebody talked with their hands',{},0],
['dust','Dust off the shoulder','Hip hop, every decade',{},0],
['nails','Look at the nails','Everybody who ever had new nails',{},0],
['groove','Grooving','Waiting for the song to drop',{},0],
['sit','Sitting','Editorials: a cube and good light',{},0]];
// all of these live: they were recorded from people, or built on top of a recording. dances can be a pose too
for(const p of POSES)if(p[3])p[3].v=p[0];
const poseOf=id=>POSES.find(p=>p[0]==id)||(typeof DANCES!='undefined'&&DANCES.find(d=>d[0]==id)?danceP(id):POSES[0]);
