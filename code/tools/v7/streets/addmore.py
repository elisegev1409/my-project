import json,math,subprocess,os
G=json.load(open('geo.json'));o=json.load(open('more.json'));S=json.load(open('sel.json'))
SK={'Istanbul','Mexico City','Seoul','São Paulo','Lagos','Jakarta','Tokyo','New York City','London','Bangkok','Sydney','Berlin','Nairobi','Paris','Tel Aviv','Jaffa','East Jerusalem','West Jerusalem','Cuauhtémoc','Benito Juárez','Miguel Hidalgo','Benito Juarez','Islington','Şişli','Üsküdar','Esenler','South Boston','Sector 2','West Raleigh','Çankaya','Honchō','Kahrīz','Guli','Shangyu','Dombivli','Okene','Kāmārhāti','Bhātpāra','Mandaluyong City','New Delhi','Birkenhead','Ambattūr','Tanggu','Givatayim','Shuangyashan'}
def km(a,b,c,d):
    x=math.radians(d-b)*math.cos(math.radians((a+c)/2));return math.hypot(x,math.radians(c-a))*6371
n0=len(S);R={'Shivaji Nagar':'Pune','Ra’s Bayrūt':'Beirut','Kalyān':'Kalyan','Orël':'Oryol','Shiqi':'Zhongshan','Volzhskiy':'Volzhsky','Chānda':'Chandrapur','Patiāla':'Patiala','Bhīlwāra':'Bhilwara','Dhūlia':'Dhule','Sahāranpur':'Saharanpur','Hŭngnam':'Hungnam','Wŏnsan':'Wonsan','Qiryat Yam':'Kiryat Yam','Qiryat Bialik':'Kiryat Bialik'}
for p,n,c,k,m,f,nm in o:
    g=G[k]
    if n in SK:continue
    if c!='IL' and m<300:continue
    near=[s['n'] for s in S if abs(g['la']-s['la'])<.06 and km(g['la'],g['lo'],s['la'],s['lo'])<(3.2 if c!='IL' else 1.5)]
    if near:print('skip',n,near);continue
    out=f'x/{k}_{f[:-4]}.bin';subprocess.run(['./cut','d/'+f,str(g['la']),str(g['lo']),'2000',out],stdout=subprocess.DEVNULL)
    S.append({**g,'n':R.get(n,n),'m':m,'f':out,'more':1})
json.dump(S,open('sel.json','w'),ensure_ascii=False);print(n0,len(S),[s['n'] for s in S[n0:]])
