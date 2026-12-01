"""Membuat Gambar 1-5 paper (jalankan analisis.py lebih dulu)."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.ticker import FuncFormatter
plt.rcParams.update({'font.family':'Liberation Serif','font.size':9,'axes.linewidth':0.7,
 'axes.spines.top':False,'axes.spines.right':False,'xtick.major.width':0.7,'ytick.major.width':0.7,
 'figure.dpi':300,'savefig.dpi':300,'axes.edgecolor':'#3a3a36','text.color':'#26261f','axes.labelcolor':'#26261f','xtick.color':'#26261f','ytick.color':'#26261f'})
INK,CLAY,OCHRE,MOSS,STONE,SAND,PLUM='#2f3b3a','#a9532f','#c9a24d','#76815a','#8a8277','#dccfb4','#6f4a57'
import pandas as pd, os, json
os.makedirs('gambar',exist_ok=True)
_c=pd.read_csv('data/data_dasar_HEESI2024.csv')
d={'yrs':_c['tahun'].values,'coal':_c['batubara_kBOE'].values.astype(float),'gas':_c['gas_kBOE'].values.astype(float),
   'oil':_c['BBM_kBOE'].values.astype(float),'elec':_c['listrik_kBOE'].values.astype(float),'bio':_c['biomassa_kBOE'].values.astype(float),
   'lpg':_c['LPG_kBOE'].values.astype(float),'brq':_c['briket_kBOE'].values.astype(float),'geo':_c['panasbumi_kBOE'].values.astype(float),
   'tot':_c['total_industri_kBOE'].values.astype(float),'ghg':_c['emisi_1A2_GgCO2e'].values.astype(float),'ton':_c['tonase_batubara_ribu_ton'].values.astype(float)}
d['Efuel']=d['tot']-d['elec']; yrs=d['yrs']
idf=lambda x,dec=0: f"{x:,.{dec}f}".replace(',','X').replace('.',',').replace('X','.')
th=FuncFormatter(lambda v,p: idf(v))
# ---------- Gambar 1
fig,ax=plt.subplots(figsize=(5.5,3.3))
oth=d['lpg']+d['brq']+d['geo']
layers=[('Batu bara',d['coal'],INK,None),('Gas bumi',d['gas'],OCHRE,None),('BBM',d['oil'],CLAY,None),
        ('Listrik',d['elec'],STONE,'////'),('Biomassa industri',d['bio'],MOSS,'\\\\\\\\'),('LPG, briket, panas bumi',oth,SAND,None)]
bot=np.zeros(len(yrs))
for n,v,c,h in layers:
    ax.bar(yrs,v/1000,bottom=bot/1000,color=c,hatch=h,edgecolor='white',linewidth=0.5,width=0.72,label=n)
    bot+=v
for x,t in zip(yrs,d['tot']): ax.text(x,t/1000+10,idf(t/1000,1),ha='center',va='bottom',fontsize=7.2)
ax.set_xticks(yrs); ax.set_ylabel('Juta BOE'); ax.set_ylim(0,690)
ax.legend(loc='upper left',frameon=False,fontsize=7.6,ncol=2,handlelength=1.2,columnspacing=1)
ax.annotate('',xy=(2021.65,400),xytext=(2021.35,330),arrowprops=dict(arrowstyle='-|>',color=CLAY,lw=1))
ax.text(2020.3,395,'+78,4%\n(2021→2022)',ha='center',fontsize=7.4,color=CLAY)
ax.yaxis.set_major_formatter(th); ax.grid(axis='y',color='#e6e0d2',lw=0.5); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig('gambar/fig1.png'); plt.close()
# ---------- Gambar 2
fig,(a,b)=plt.subplots(1,2,figsize=(5.5,2.7),gridspec_kw={'width_ratios':[1.25,1]})
Ef=d['Efuel']; g=d['ghg']
a.plot(yrs,Ef/Ef[0]*100,color=INK,marker='o',ms=3,lw=1.2,label='Energi bahan bakar')
a.plot(yrs,g/g[0]*100,color=CLAY,marker='s',ms=3,lw=1.2,ls='--',label='Emisi 1.A.2')
a.set_xticks(yrs[::2]); a.set_ylabel('Indeks (2014 = 100)'); a.legend(frameon=False,fontsize=7.6,loc='upper left')
a.grid(axis='y',color='#e6e0d2',lw=0.5); a.set_axisbelow(True); a.set_title('(a) Indeks, 2014 = 100',fontsize=8.5,loc='left')
r=g/Ef
b.plot(yrs,r,color=PLUM,marker='D',ms=3,lw=1.1); b.set_ylim(0.3,0.52); b.set_xticks(yrs[::2])
b.set_ylabel('GgCO₂e per ribu BOE'); b.yaxis.set_major_formatter(FuncFormatter(lambda v,p: idf(v,2)))
b.axvspan(2022.5,2024.5,color=SAND,alpha=0.55,lw=0); b.text(2023.5,0.305,'emisi\nsementara',ha='center',fontsize=6.8,color='#5b5446')
b.grid(axis='y',color='#e6e0d2',lw=0.5); b.set_axisbelow(True); b.set_title('(b) Emisi ÷ energi bahan bakar',fontsize=8.5,loc='left')
fig.tight_layout(); fig.savefig('gambar/fig2.png'); plt.close()
# ---------- Gambar 3
_h=json.load(open('hasil.json'))['dekomposisi']; R={k:{'dC':v['dC'],'dE':v['efek_energi'],'dI':v['efek_intensitas']} for k,v in _h.items()}
keys=['2014-2021','2021-2022','2022-2024','2014-2024']; labs=['2014–2021','2021–2022','2022–2024','2014–2024']
fig,ax=plt.subplots(figsize=(5.5,2.9)); x=np.arange(4); w=0.32
dE=[R[k]['dE'] for k in keys]; dI=[R[k]['dI'] for k in keys]; dC=[R[k]['dC'] for k in keys]
ax.bar(x-w/2,dE,w,color=INK,label='Efek energi'); ax.bar(x+w/2,dI,w,color=CLAY,hatch='////',edgecolor='white',label='Efek intensitas implisit')
ax.scatter(x,dC,marker='D',s=26,color=OCHRE,edgecolor=INK,linewidth=0.6,zorder=5,label='Perubahan total emisi')
for i in range(4):
    ax.text(x[i]-w/2,dE[i]+(3500 if dE[i]>=0 else -3500),('+' if dE[i]>=0 else '−')+idf(abs(dE[i])),ha='center',va='bottom' if dE[i]>=0 else 'top',fontsize=7)
    ax.text(x[i]+w/2,dI[i]+(3500 if dI[i]>=0 else -3500),('+' if dI[i]>=0 else '−')+idf(abs(dI[i])),ha='center',va='bottom' if dI[i]>=0 else 'top',fontsize=7)
ax.axhline(0,color='#3a3a36',lw=0.7); ax.set_xticks(x); ax.set_xticklabels(labs); ax.set_ylabel('GgCO₂e'); ax.yaxis.set_major_formatter(th)
ax.set_ylim(-25000,175000); ax.legend(frameon=False,fontsize=7.6,loc='upper left'); ax.grid(axis='y',color='#e6e0d2',lw=0.5); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig('gambar/fig3.png'); plt.close()
# ---------- Gambar 4
fig,(a,b)=plt.subplots(1,2,figsize=(5.5,2.9),gridspec_kw={'width_ratios':[1.35,1]})
ton=d['ton']/1000; a.bar(yrs,ton,color=SAND,edgecolor=STONE,linewidth=0.5,width=0.7)
a.set_ylabel('Juta ton'); a.set_xticks(yrs[::2]); a.set_title('(a) Tonase dan faktor konversi',fontsize=8.5,loc='left')
a2=a.twinx(); a2.spines['right'].set_visible(True); a2.plot(yrs,d['coal']/d['ton'],color=INK,marker='o',ms=3,lw=1.3)
a2.set_ylim(3.0,4.5); a2.set_ylabel('BOE per ton',color=INK); a2.yaxis.set_major_formatter(FuncFormatter(lambda v,p: idf(v,1)))
a2.text(2018,3.62,'4,200 → 3,455',fontsize=7.6,color=INK,ha='center')
a.grid(axis='y',color='#e6e0d2',lw=0.5); a.set_axisbelow(True)
names=['Besi, baja &\nmetalurgi','Lainnya*','Semen, tekstil\n& pupuk','Pulp &\nkertas']
vals=[37.98,14.08,8.43,5.18]; cols=[INK,STONE,OCHRE,MOSS]
b.barh(range(4)[::-1],vals,color=cols,height=0.6)
for i,v in zip(range(4)[::-1],vals): b.text(v+0.8,i,idf(v,1),va='center',fontsize=7.6)
b.set_yticks(range(4)[::-1]); b.set_yticklabels(names,fontsize=7.4); b.set_xlim(0,48); b.set_xlabel('Juta ton')
b.set_title('(b) Kenaikan 2021→2022',fontsize=8.5,loc='left'); b.grid(axis='x',color='#e6e0d2',lw=0.5); b.set_axisbelow(True)
fig.tight_layout(); fig.savefig('gambar/fig4.png'); plt.close()
# ---------- Gambar 5 (kerangka)
fig,ax=plt.subplots(figsize=(5.5,2.55)); ax.set_xlim(0,100); ax.set_ylim(2,60); ax.axis('off')
def box(x,y,w,h,t,fc,tc='#26261f',fs=7.4,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.4,rounding_size=1.4',fc=fc,ec=INK,lw=0.8))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=tc,fontweight='bold' if bold else 'normal',linespacing=1.15)
def arr(p,q): ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=8,color=INK,lw=0.9))
W=21;H=15;xs=[1.5,26,50.5,75];y1=42
t1=['1  Akuisisi data\ndan metadata','2  Audit aritmetika\ntabel','3  Audit satuan dan\nfaktor konversi','4  Penyaringan\ndiskontinuitas\nlintas-edisi']
for x,t in zip(xs,t1): box(x,y1,W,H,t,SAND)
for i in range(3): arr((xs[i]+W+0.6,y1+H/2),(xs[i+1]-0.6,y1+H/2))
y2=21
box(75,y2,W,H,'5  Dekomposisi\ndua faktor +\nsensitivitas',SAND); arr((xs[3]+W/2,y1-0.6),(xs[3]+W/2,y2+H+0.6))
box(50.5,y2,W,H,'6  Klasifikasi\nkeyakinan data\n(Kelas A / B / C)',OCHRE); arr((75-0.6,y2+H/2),(50.5+W+0.6,y2+H/2))
box(26,y2,W,H,'7  Matriks keputusan\nmanufaktur\nberkelanjutan',MOSS,tc='white'); arr((50.5-0.6,y2+H/2),(26+W+0.6,y2+H/2))
box(1.5,y2,W,H,'Keluaran: prioritas\naudit energi, evaluasi\nbahan bakar, target\ndan pemantauan',INK,tc='white',fs=7); arr((26-0.6,y2+H/2),(1.5+W+0.6,y2+H/2))
ax.text(50,10.5,'Masukan: statistik energi dan emisi nasional (mis. HEESI) · data fisik (tonase, satuan asli)',ha='center',fontsize=7.4,color='#3d3b33',style='italic')
ax.text(50,5.2,'Umpan balik: temuan Kelas B/C memicu verifikasi sumber dan pengumpulan data primer pabrik',ha='center',fontsize=7.4,color='#3d3b33',style='italic')
fig.tight_layout(); fig.savefig('gambar/fig5.png'); plt.close()
print('ok')
