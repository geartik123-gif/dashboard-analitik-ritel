from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from html import escape
st.set_page_config(page_title="Teman Belanja",page_icon = "🛒",layout="wide")
P=Path(__file__).parent/'data'
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Lilita+One&display=swap');
.stApp :is(h1,h2,h3,h4,h5,h6),.stApp :is(h1,h2,h3,h4,h5,h6) :is(span,p,strong),.hero b,.hero small,.tm-name,.segment-title,.brand-title,.pair strong,[data-testid="stExpander"] summary p,.stApp .st-key-alurproyek button p{
 font-family:'Lilita One','Trebuchet MS',sans-serif!important;
 font-weight:400!important;font-synthesis:none;letter-spacing:normal!important;
}

.stApp{background:radial-gradient(ellipse at 90% 0%,#fff1bb,transparent 32%),radial-gradient(ellipse at 25% 20%,#d9ecff,transparent 55%),#f3f8ff;background-attachment:fixed}
header[data-testid=stHeader]{background:transparent}
.block-container{padding:3rem 4% 4rem;max-width:1500px}
[data-testid=stSidebar]{background:#ffffffdf;border-right:1px solid white}
[data-testid="stMainBlockContainer"],.main .block-container{width:100%;max-width:1500px;margin:auto;padding-inline:clamp(18px,4.5vw,78px)!important;box-sizing:border-box}
[data-testid="stMainBlockContainer"]>div:first-child{padding:clamp(16px,2.2vw,36px);background:#ffffffb0;border-radius:24px;box-sizing:border-box}
[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"]{box-sizing:border-box}
[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"][style*="border: 1px"]{background:#ffffffd9;padding:clamp(18px,2vw,30px)!important;border-radius:18px!important;border-color:white!important}
[data-testid="stMain"] [data-testid="stVerticalBlock"]{gap:1rem}
[data-testid="stHeader"]{background:#f4f8ffed!important}
.pair{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:18px;background:white;padding:clamp(16px,2vw,30px);border-radius:20px;color:#173d71}
.pair>div{min-width:0;overflow-wrap:anywhere}
.pair small{display:block;font-size:14px;margin-bottom:8px;font-weight:600}
.pair strong{font-size:clamp(18px,1.45vw,24px);line-height:1.3}
.pair .offer{padding:20px;background:#104fa9;color:white;border-radius:14px}
.offer small{color:#ffdf77}
.arrow{font-size:30px;color:#165ac1}
.evidence{background:#fff;padding:18px 24px;border-radius:16px;color:#123562}
.evidence b{font-size:24px;color:#1058b6}
.track{background:#e4edf8;margin-top:12px;border-radius:8px;overflow:hidden}
.track div{height:10px;background:#1762be}
@media(max-width:760px){[data-testid="stMainBlockContainer"]{padding-inline:10px!important}[data-testid="stMainBlockContainer"]>div:first-child{padding:14px}.pair{grid-template-columns:1fr;gap:8px}.arrow{transform:rotate(90deg);justify-self:center}.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}
[data-testid=stSidebar] button{border:0;border-radius:12px;justify-content:flex-start;padding:12px 15px}
[data-testid=stSidebar] button[kind=secondary]{background:transparent}
[data-testid=stSidebar] button:hover{background:#daeaff;color:#123665}
.hero{margin-bottom:clamp(22px,2vw,34px);background:linear-gradient(112deg,#092e67,#125dc2 71%,#358ad9);border-radius:24px;position:relative;overflow:hidden;padding:30px;color:white;box-shadow:0 14px 28px #145fc122}
.hero b{font-size:clamp(24px,2.4vw,38px);line-height:1.12;display:block;margin:10px 0;max-width:95%;letter-spacing:-.8px}
.hero span{display:block;margin-top:16px;max-width:95%;color:#e3efff;font-size:15px}
.hero small,.brand{font-weight:800;letter-spacing:1.8px;color:#ffda57}
.art{position:absolute;right:4%;top:12%;height:78%;width:23%}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;margin:4px 0}
.tile{border-radius:19px;background:#ffffffcc;padding:18px;border:1px solid white;box-shadow:0 6px 18px #21427008;font-size:14px;color:#45607f}
.tile:first-child{background:linear-gradient(130deg,#ffe891,#ffd047);color:#183955}
.tile strong{display:block;color:#0b305d;font-size:clamp(18px,1.85vw,30px);letter-spacing:-.7px;line-height:1.5}
.note{background:#e9f3ff;border-radius:12px;border-left:4px solid #ffc526;padding:14px 18px;color:#123c70;font-size:15px}
h2,h3{letter-spacing:-.6px}
@media(max-width:950px){.kpis{grid-template-columns:1fr 1fr}.art{display:none}.hero b,.hero span{max-width:100%}.tile{padding:12px}}
.band{display:grid;grid-template-columns:8em minmax(30px,1fr) 4.5em;align-items:center;gap:8px;font-size:14px;color:#15375f}.band b{text-align:right}.hours{width:100%;font-size:14px;font-variant-numeric:tabular-nums}.hours td,.hours th{padding:10px 6px!important;text-align:center!important;white-space:nowrap;border:2px solid white!important}.hours th{background:#edf4fc;color:#123968}.hours th:first-child{position:sticky;left:0}.block-container{padding-top:5rem}.tile{overflow-wrap:anywhere}
.hero:has(.art) b,.hero:has(.art) span{max-width:72%}@media(max-width:950px){.hero:has(.art) b,.hero:has(.art) span{max-width:100%}} [data-testid=stSidebar] button[kind=primary]{background:#155ec4;color:white}</style>""",unsafe_allow_html=True)
@st.cache_resource
def load():
 d=pd.read_parquet(P/'transactions.parquet')
 r=pd.read_parquet(P/'rfm_segments.parquet')
 d['Segment']=d.CustomerID.map(r.set_index('CustomerID').Segment)
 for k in ['Description','StockCode','Country','Segment','CustomerID','Invoice']:d[k]=d[k].astype('category')
 return d,r,pd.read_csv(P/'association_rules.csv'),pd.read_csv(P/'frequent_itemsets.csv')
d,r,a,f=load()
S=['Champions','At-Risk Customers','New / Promising Customers','Lost Customers']
short=['Champions','At-Risk','New / Promising','Lost']
colors=['#105ac1','#f4bb22','#54b9ec','#637d9d']
strategies=['Tawarkan akses awal ke koleksi baru atau hadiah loyalitas. Pantau berapa banyak pelanggan yang kembali membeli.','Hubungi kembali pelanggan dengan penawaran yang sesuai riwayat belanja. Ukur berapa banyak yang kembali aktif.','Uji voucher untuk pembelian berikutnya. Pantau berapa banyak pelanggan yang kembali dalam 30 hari.','Uji promo kembali berbelanja pada kelompok kecil. Bandingkan pendapatan tambahan dengan biaya promo.']
def num(x,n=0):return f'{x:,.{n}f}'.translate(str.maketrans('.,',',.'))
def note(t):st.markdown('<div class="note">'+escape(t)+'</div>',unsafe_allow_html=True)
def kpi(*items):st.markdown('<div class="kpis">'+''.join(f'<div class="tile">{l}<strong>{v}</strong></div>' for l,v in items)+'</div>',unsafe_allow_html=True)
def chart(g,h=330):
 g.update_layout(height=max(390,h),autosize=True,margin=dict(l=94,r=54,t=48,b=100,autoexpand=True),paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(color='#173b66',size=13),legend=dict(orientation='h',y=1.04,yanchor='bottom',title_text=''),separators=',.')
 g.update_xaxes(automargin=True,title_standoff=16,tickfont_size=12)
 g.update_yaxes(automargin=True,title_standoff=16,tickfont_size=12)
 g.update_yaxes(gridcolor='#dfeafa')
 st.plotly_chart(g,use_container_width=True,theme=None,config={'displaylogo':False,'scrollZoom':False})
def save(x,name):st.download_button('Unduh '+name+' · CSV',x.to_csv(index=False).encode('utf-8-sig'),name+'.csv','text/csv',icon=':material/download:')
def panel():return st.container(border=True)
def change(i):st.session_state.page=i
def suggest(group):st.session_state.rec_seg=group;change(4)
page=st.session_state.setdefault('page',6)
menus=['Ringkasan','Eksplorasi Transaksi','Segmen Pelanggan','Pola Pembelian','Rekomendasi','Data & Metode','Beranda']
with st.sidebar:
 st.markdown('<div class="brand-title" style="color:#103e82;font-size:20px;font-weight:850;line-height:1.2;border-left:6px solid #ffcd37;padding-left:12px">Teman Belanja</div>',unsafe_allow_html=True)
 st.caption('Online Retail II  /  2009–2011')
 st.divider()
 for i in [6,0,1,2,3,4,5]:
  ic=['space_dashboard','monitoring','groups','shopping_basket','tips_and_updates','database','home'][i]
  st.button(menus[i],icon=f':material/{ic}:',type='primary' if i==page else 'secondary',on_click=change,args=(i,),use_container_width=True)
 st.divider()

 st.caption('Nilai penjualan dalam pound sterling (£).')
prof=r.groupby('Segment').agg(Pelanggan=('CustomerID','size'),Penjualan=('Monetary','sum')).loc[S]
prof['Porsi pelanggan']=prof.Pelanggan/len(r)*100
prof['Porsi penjualan']=prof.Penjualan/prof.Penjualan.sum()*100
def trend(x):
 metric=st.radio('Tampilkan',['Penjualan (£)','Transaksi','Pelanggan aktif'],horizontal=True)
 z=x.resample('MS',on='InvoiceDate').agg({'TotalPrice':'sum','Invoice':'nunique','CustomerID':'nunique'})
 z.columns=['Penjualan (£)','Transaksi','Pelanggan aktif']
 peak=z[metric].idxmax()
 months='Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov Des'.split()
 dates=[months[t.month-1]+' '+str(t.year) for t in z.index]
 fmt=lambda v:('£'+num(v,2)) if metric.startswith('Penjualan') else num(v)
 note(f'{metric} tertinggi pada {dates[z.index.get_loc(peak)]} dengan nilai {fmt(z.loc[peak,metric])} dalam periode pilihan.')
 g=go.Figure(go.Scatter(x=dates,y=z[metric],mode='lines+markers+text',text=[fmt(v) if v==z[metric].max() else '' for v in z[metric]],textposition='top center',line=dict(color='#1266cf',width=3),fill='tozeroy',fillcolor='rgba(22,127,255,0.09)'))
 g.update_xaxes(title='Bulan transaksi',tickangle=-40,nticks=9)
 g.update_yaxes(title=metric,range=[0,z[metric].max()*1.25])
 chart(g,400)
 with st.expander('Lihat nilai setiap bulan'):
  st.dataframe(pd.DataFrame({'Bulan':dates,metric:[fmt(v) for v in z[metric]]}),hide_index=True)
 st.caption('Bulan pertama atau terakhir bisa tidak lengkap. Data berakhir pada 9 Desember 2011.')
intro=['Siapa yang paling banyak menyumbang penjualan?','Temukan waktu belanja tersibuk, pasar utama, dan produk terlaris.','Kenali siapa yang sering kembali dan siapa yang mulai jarang berbelanja.','Produk apa yang sering masuk ke keranjang yang sama?','Pilih segmen dan isi keranjang untuk menemukan produk pelengkap.','Telusuri cara kami membersihkan data dan membentuk segmen.','Dari kebiasaan belanja ke pilihan produk yang relevan.']
if page!=0:
 title='Final Project | Data Mining dan Visualisasi' if page==6 else menus[page]
 st.markdown(f'<div class="hero"><small>TEMAN BELANJA · {menus[page].upper()}</small><b>{title}</b><span>{intro[page]}</span></div>',unsafe_allow_html=True)
if page==6:
 st.subheader('Siapa yang perlu dijangkau, dan apa yang bisa ditawarkan?')
 st.write('Pelanggan yang rutin membeli dan pelanggan yang sudah lama tidak kembali membutuhkan pendekatan berbeda. Kami mengelompokkan pelanggan berdasarkan kebiasaan belanja, lalu mencari produk yang sering mereka beli bersama.')
 st.write('Tim pemasaran dapat memakai dashboard ini untuk menentukan sasaran promosi, memilih produk pelengkap, dan merancang paket yang bisa diuji.')
 kpi(('Pelanggan',num(len(r))),('Transaksi',num(d.Invoice.nunique())),('Segmen',str(len(S))),('Aturan umum',num((a.Segmen=='Semua').sum())))
 st.caption('[Online Retail II di Kaggle](https://www.kaggle.com/datasets/tunguz/online-retail-ii) · 1 Desember 2009–9 Desember 2011 · Nilai belanja dalam pound sterling (£)')
 with st.container(key='alurproyek'):
  st.markdown("""<style>
.st-key-alurproyek{container-type:inline-size;background:linear-gradient(130deg,#fff7dd 0%,#fff 35%,#fff 68%,#e0efff);border:1px solid #fff;border-radius:22px;padding:26px 16px;box-shadow:0 8px 22px #1438650a}
.st-key-alurproyek h2{text-align:center;color:#103e82;font-size:clamp(26px,3vw,38px);padding:0!important;margin:0!important}
.st-key-alurproyek [data-testid="stHorizontalBlock"]{gap:0!important;flex-wrap:nowrap!important;position:relative}
.st-key-alurproyek [data-testid="stColumn"]{flex:1 1 0!important;width:0!important;min-width:0!important;position:relative}
.st-key-alurproyek button{position:relative;display:flex!important;align-items:flex-start!important;padding:47px 4px 0!important;height:230px!important;border:0!important;box-shadow:none!important;background:linear-gradient(#344e77,#344e77) center center/100% 2px no-repeat!important;color:#173b68!important;overflow:visible!important}
.st-key-alurproyek button p{font-size:15px!important;line-height:1.3!important;font-weight:700!important;white-space:normal!important;text-align:center}
.st-key-alurproyek button:before{content:var(--step);position:absolute;left:50%;transform:translateX(-50%);bottom:10px;border-radius:50%;width:42px;height:42px;display:grid;place-items:center;background:#ffca38;color:#102f5c;font-size:19px;font-weight:800;box-shadow:0 0 0 4px white,0 4px 12px #173b6822;z-index:2}
.st-key-alurproyek button:after{content:"";position:absolute;top:calc(50% - 6px);left:calc(50% - 6px);width:12px;height:80px;background:radial-gradient(circle at 50% 6px,#f39e08 5px,transparent 6px),linear-gradient(#344e77,#344e77) center/2px 100% no-repeat}
.st-key-alurproyek [data-testid="stColumn"]:nth-child(odd) button{padding-top:135px!important}
.st-key-alurproyek [data-testid="stColumn"]:nth-child(odd) button:before{bottom:auto;top:10px}
.st-key-alurproyek [data-testid="stColumn"]:nth-child(odd) button:after{transform:rotate(180deg);top:calc(50% - 74px)}
.st-key-alurproyek button:hover:before{background:#145bc2;color:white}
.st-key-alurproyek button:hover p{text-decoration:underline}
@container (max-width:760px){
.st-key-alurproyek [data-testid="stHorizontalBlock"]{flex-direction:column!important}
.st-key-alurproyek [data-testid="stColumn"]{width:100%!important;flex:auto!important}
.st-key-alurproyek [data-testid="stColumn"]:nth-child(n) button{height:68px!important;padding:0 4px 0 66px!important;align-items:center!important;justify-content:flex-start!important;background:linear-gradient(#344e77,#344e77) 26px center/2px 100% no-repeat!important}
.st-key-alurproyek [data-testid="stColumn"]:nth-child(n) button:before{left:27px;top:13px;bottom:auto}
.st-key-alurproyek button:after{display:none}
.st-key-alurproyek button p{text-align:left}
}
</style><h2>Alur Proyek</h2>""",unsafe_allow_html=True)
  stages=[('Persiapan Data',5,'Bersihkan transaksi sebelum dianalisis.'),('Eksplorasi Transaksi',1,'Lihat tren penjualan dan produk terlaris.'),('Profil RFM',2,'Ukur jeda, frekuensi, dan nilai belanja.'),('Segmentasi K-Means',2,'Bandingkan empat kelompok pelanggan.'),('Pola Pembelian',3,'Temukan produk yang sering dibeli bersama dengan Apriori.'),('Strategi Pemasaran',4,'Pilih penawaran untuk setiap segmen.')]
  st.markdown('<style>'+''.join(f'.st-key-alurproyek .st-key-langkah{i}{{--step:"{i:02d}"}}' for i in range(1,7))+'</style>',unsafe_allow_html=True)
  for i,(col,(label,target,tip)) in enumerate(zip(st.columns(6),stages),1):
   col.button(label,key=f'langkah{i}',on_click=change,args=(target,),use_container_width=True,help=tip)
  st.markdown('<div style="text-align:center;color:#425d81;font-size:14px">Pilih tahap untuk melihat hasil analisisnya.</div>',unsafe_allow_html=True)
 st.button('Lihat ringkasan hasil',type='primary',on_click=change,args=(0,))
 members=[('Nafisah Nur A','5003241023','Pembersihan data, eksplorasi transaksi, dan visualisasi penjualan.'),('Amanda Farah F','5003241123','Analisis Apriori, interpretasi pola pembelian, dan rekomendasi produk.'),('Gea Artika WinataHO','5003241173','Analisis RFM, segmentasi K-Means, dan pengembangan dashboard.')]
 palette=[('NN','#d9edff','#155ba9'),('AF','#fff0b5','#885507'),('GA','#d1f5ee','#086c65')]
 cards=[]
 for (name,nrp,work),(initial,bg,ink) in zip(members,palette):
  cards.append(f'<article style="--wash:{bg};--ink:{ink}"><div class="tm-cap"><span>{initial}</span></div><div class="tm-name">{name}</div><div class="tm-id">NRP {nrp}</div><div class="tm-role">{work}</div></article>')
 st.markdown("""<style>
.tm-wrap{margin:36px 0 18px;text-align:center;color:#123561;container-type:inline-size}
.tm-wrap h2{font-size:clamp(28px,3vw,38px);font-weight:800;color:#123561;padding:0 0 8px;letter-spacing:-1px}
.tm-wrap h2:before,.tm-wrap h2:after{content:'✦';color:#f3ad10;font-size:.62em;vertical-align:middle;margin:0 .55em}
.tm-sub{color:#426184;font-size:15px;margin:0 0 24px}
.tm-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.tm-grid article{background:#ffffffed;border:1px solid white;border-radius:24px;overflow:hidden;box-shadow:0 8px 26px #18488210}
.tm-cap{position:relative;height:82px;margin-bottom:35px;background:radial-gradient(circle at 13% 80%,#ffffff85 0 17px,transparent 18px),radial-gradient(circle at 90% 5%,#ffffff70 0 34px,transparent 35px),var(--wash);border-radius:0 0 50% 50% / 0 0 26% 26%}
.tm-cap span{display:grid;place-items:center;position:absolute;left:50%;transform:translateX(-50%);bottom:-24px;width:72px;height:72px;border:5px solid white;border-radius:50%;background:var(--ink);color:white;font-size:23px;font-weight:800;box-shadow:0 5px 12px #173b6818}
.tm-name{font-size:20px;font-weight:750;line-height:1.3;padding:0 12px}
.tm-id{display:inline-block;margin:9px auto 14px;background:var(--wash);color:var(--ink);border-radius:20px;padding:4px 13px;font-size:13px;font-weight:600}
.tm-role{padding:0 22px 26px;font-size:15px;line-height:1.6;color:#354f6b;text-wrap:pretty}
@container(max-width:760px){.tm-grid{grid-template-columns:1fr}}
</style><section class="tm-wrap"><h2>Tim Pengembang</h2><div class="tm-sub">Kelompok 7 · Statistika ITS</div><div class="tm-grid">"""+''.join(cards)+'</div></section>',unsafe_allow_html=True)
elif page==0:

 st.markdown("""<div class="hero"><small>TEMAN BELANJA · RINGKASAN</small><b>Segmentasi Pelanggan dan Pola Pembelian</b><span>Memahami karakteristik pelanggan dan keterkaitan produk untuk mendukung strategi pemasaran yang tepat sasaran.</span>
 <svg class="art" viewBox="0 0 210 154"><circle cx="115" cy="78" r="73" fill="#ffffff12"/><g transform="rotate(9 120 80)"><rect x="76" y="18" width="117" height="116" rx="21" fill="#ffffff22" stroke="#ffffff66"/><path d="M88 96L120 72 142 81 177 41" stroke="#fff" stroke-width="6" fill="none"/></g><g transform="rotate(-9 80 90)"><rect x="14" y="57" width="123" height="89" fill="#ffcf39" rx="16"/><path d="M51 76V54a24 24 0 0 1 48 0V76" fill="none" stroke="#ffeb99" stroke-width="10" stroke-linecap="round"/><path d="M51 123v-12m24 12V99m24 24V87" stroke="#163f82" stroke-width="12" stroke-linecap="round"/></g></svg></div>""",unsafe_allow_html=True)
 kpi(('Total penjualan','£'+num(d.TotalPrice.sum()/1e6,2)+' juta'),('Pelanggan',num(len(r))),('Transaksi',num(d.Invoice.nunique())),('Kode produk',num(d.StockCode.nunique())))
 st.subheader('Champions menyumbang 71,58% penjualan meski hanya 18,97% pelanggan')
 st.write('Bandingkan persentase pelanggan dengan persentase penjualan dari setiap segmen selama 1 Desember 2009–9 Desember 2011.')
 left,right=st.columns([1.55,1])
 with left,panel():
  for seg,row in prof.iterrows():
   st.markdown(f"**{seg}** · {num(row.Pelanggan)} pelanggan · £{num(row.Penjualan,2)}")
   for label,c in [('Porsi pelanggan','#1764c9'),('Porsi penjualan','#f4bb22')]:
    st.markdown(f'<div class="band"><span>{label}</span><div style="background:#e4edf7;border-radius:6px"><div style="width:{row[label]}%;background:{c};height:12px;border-radius:6px"></div></div><b>{num(row[label],2)}%</b></div>',unsafe_allow_html=True)
 with right,panel():
  st.subheader('Prioritas retensi')
  st.markdown('<div style="font-size:46px;color:#155ec4;font-weight:800">71,58%</div>',unsafe_allow_html=True)
  st.write('penjualan berasal dari 1.110 pelanggan Champions. Mereka hanya mencakup 18,97% pelanggan.')
  note('Uji hadiah loyalitas untuk menjaga pelanggan ini tetap aktif.')
  st.button('Lihat strategi per segmen',on_click=change,args=(4,),type='primary')
 with panel():
  st.subheader('Bagaimana aktivitas belanja berubah setiap bulan?')
  trend(d)
 save(prof.reset_index(),'ringkasan segmen')
elif page==1:
 st.write('Pilih periode dan pasar untuk melihat kapan pelanggan berbelanja serta produk yang paling diminati.')
 with panel():
  l,m,n=st.columns(3)
  lo,hi=d.InvoiceDate.min().date(),d.InvoiceDate.max().date()
  t=l.date_input('Periode',(lo,hi),min_value=lo,max_value=hi,format='DD/MM/YYYY')
  country=m.selectbox('Negara',['Semua']+sorted(d.Country.unique()))
  seg=n.selectbox('Segmen',['Semua']+S)
 if len(t)!=2:st.info('Pilih tanggal akhir.');st.stop()
 sel=d.InvoiceDate.between(pd.Timestamp(t[0]),pd.Timestamp(t[1])+pd.Timedelta(days=1),inclusive='left')
 if country!='Semua':sel &= d.Country==country
 if seg!='Semua':sel &= d.Segment==seg
 x=d[sel]
 if x.empty:st.info('Tidak ada transaksi. Perluas periode atau ganti negara.');st.stop()
 kpi(('Penjualan','£'+num(x.TotalPrice.sum())),('Transaksi',num(x.Invoice.nunique())),('Pelanggan',num(x.CustomerID.nunique())),('Unit terjual',num(x.Quantity.sum())))
 with panel():
  st.subheader('Tren bulanan')
  trend(x)
 with panel():
  st.subheader('Kapan transaksi paling ramai?')
  h=x.groupby([x.InvoiceDate.dt.dayofweek,x.InvoiceDate.dt.hour]).Invoice.nunique().unstack(fill_value=0).reindex(index=range(7),fill_value=0)
  h.index=['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']
  day,hour=h.stack().idxmax()
  st.write('Setiap angka menghitung transaksi unik selama periode pilihan. Biru lebih gelap berarti lebih ramai. Jam mengikuti waktu pada data.')
  table='<div style="overflow-x:auto"><table class="hours"><thead><tr><th>Hari / jam</th>'+''.join(f'<th>{j:02}.00</th>' for j in h.columns)+'</tr></thead><tbody>'
  for name,row in h.iterrows():
   table+=f'<tr><th>{name}</th>'
   for v in row:
    q=v/h.to_numpy().max()
    ink='white' if q>.58 else '#102d51'
    table+=f'<td style="background:rgba(8,75,164,{.04+.96*q});color:{ink}">{num(v)}</td>'
   table+='</tr>'
  st.markdown(table+'</tbody></table></div>',unsafe_allow_html=True)
  note(f'{day} pukul {hour:02}.00 mencatat {num(h.loc[day,hour])} transaksi sepanjang periode pilihan. Gunakan jam ramai ini sebagai titik awal untuk menguji waktu promosi.')
 with panel():
  size=st.radio('Jumlah peringkat',[5,10,20],horizontal=True,index=1)
  by=st.selectbox('Urutkan berdasarkan',['Penjualan (£)','Unit terjual','Jumlah transaksi'])
  for col,title in [('Description','Produk'),('Country','Negara')]:
   z=x.groupby(col,observed=True).agg({'TotalPrice':'sum','Quantity':'sum','Invoice':'nunique'})
   z.columns=['Penjualan (£)','Unit terjual','Jumlah transaksi']
   z=z.nlargest(size,by).iloc[::-1]
   st.subheader(title+' teratas')
   for label,v in z[by].iloc[::-1].items():
    value='£'+num(v,2) if by.startswith('Penjualan') else num(v)
    st.markdown(f'<div style="display:flex;justify-content:space-between;gap:1em;flex-wrap:wrap"><span>{escape(str(label))}</span><b>{value}</b></div><div style="height:9px;background:#e4edf7;border-radius:5px"><div style="height:9px;width:{100*v/z[by].max()}%;background:#216cd4;border-radius:5px"></div></div>',unsafe_allow_html=True)
 save(x.drop(columns='CustomerID'),'transaksi terpilih')
elif page==2:
 st.write('Segmen dihitung untuk seluruh periode dengan RFM dan K-Means. Tanggal acuan 10 Desember 2011.')
 cid=st.text_input('Cari CustomerID','',placeholder='Contoh 12347').strip()
 if cid:
  u=r[r.CustomerID==cid]
  if u.empty:st.warning('ID tidak ditemukan. Masukkan nomor lengkap.')
  else:
   v=u.iloc[0]
   note(f'{cid} · {v.Segment} · {v.Recency} hari sejak belanja terakhir · {v.Frequency} transaksi · £{num(v.Monetary,2)}')
   with st.expander('Riwayat pembelian'):
    st.dataframe(d.loc[d.CustomerID==cid,['InvoiceDate','Invoice','Description','Quantity','TotalPrice']].sort_values('InvoiceDate',ascending=False),hide_index=True)
 st.subheader('Empat segmen, empat kebiasaan belanja')
 st.write('Angka berikut adalah median per pelanggan. Jeda dihitung sejak pembelian terakhir hingga 10 Desember 2011. Semakin kecil jedanya, semakin baru pelanggan berbelanja.')
 descriptions=['Paling sering kembali dan paling banyak berbelanja.','Pernah berbelanja berulang kali, tetapi sudah lama tidak kembali.','Baru saja berbelanja, dengan frekuensi yang masih rendah.','Umumnya hanya sekali berbelanja dan paling lama tidak kembali.']
 for j,seg in enumerate(S):
  group=r[r.Segment==seg]
  medians=group[['Recency','Frequency','Monetary']].median()
  with panel():
   st.markdown(f'<div style="border-left:6px solid {colors[j]};background:{colors[j]}30;color:#132f50;border-radius:14px;padding:18px 22px;margin-bottom:14px;line-height:1.7"><strong class="segment-title" style="font-size:21px;color:#12396b">{seg}</strong> · {num(len(group))} pelanggan ({num(len(group)*100/len(r),2)}%)<br>{descriptions[j]}</div>',unsafe_allow_html=True)
   kpi(('Jeda belanja',num(medians.Recency)+' hari'),('Transaksi',num(medians.Frequency)+' kali'),('Total belanja','£'+num(medians.Monetary,2)),('Porsi penjualan',num(prof.loc[seg,'Porsi penjualan'],2)+'%'))
   st.caption('Ide pemasaran · '+strategies[j].split('.')[0]+'.')
 with st.expander('Bandingkan nilai rata-rata keempat segmen'):
  st.dataframe(r.groupby('Segment')[['Recency','Frequency','Monetary']].mean().loc[S].round(2).rename(columns={'Recency':'Jeda (hari)','Frequency':'Transaksi','Monetary':'Belanja (£)'}),use_container_width=True)



 with panel():
  st.subheader('Bagaimana sebaran perilaku belanja?')
  field=st.radio('Indikator',['Recency','Frequency','Monetary'],horizontal=True)
  st.caption('Recency menunjukkan hari sejak transaksi terakhir. Frequency menghitung transaksi unik. Monetary menjumlahkan belanja dalam £. Garis tengah kotak menunjukkan median.')
  units={'Recency':'Hari sejak transaksi terakhir','Frequency':'Jumlah transaksi per pelanggan','Monetary':'Total belanja per pelanggan (£)'}
  med=r.groupby('Segment')[field].median().loc[S]
  st.write('Median per segmen · '+units[field])
  kpi(*[(label,num(v,2 if field=='Monetary' else 1)) for label,v in zip(short,med)])
  note({'Recency':'Separuh pelanggan Champions terakhir berbelanja dalam 15 hari sebelum tanggal acuan. Median kelompok Lost mencapai 399 hari.','Frequency':'Median Champions mencapai 13 transaksi per pelanggan, sedangkan median Lost hanya satu transaksi.','Monetary':'Median belanja Champions mencapai £5.117,68 per pelanggan, dibandingkan £291,25 pada kelompok Lost.'}[field])
  chart(px.box(r.assign(Segment=r.Segment.replace(dict(zip(S,short)))),labels={field:units[field]},x=field,y='Segment',color='Segment',category_orders={'Segment':short},color_discrete_map=dict(zip(short,colors)),log_x=field!='Recency',points=False).update_layout(showlegend=False).update_yaxes(title=''))
  st.caption('Skala logaritmik untuk frekuensi dan nilai belanja. Titik ekstrem disembunyikan agar kotak mudah dibaca.')
 with panel():
  st.subheader('Peta kemiripan pelanggan')
  chart(px.scatter(r,x='PC1',y='PC2',color='Segment',color_discrete_map=dict(zip(S,colors)),hover_data=['CustomerID','Recency','Frequency','Monetary'],opacity=.55),440)
  st.caption('Setiap titik mewakili satu pelanggan. Titik yang berdekatan menunjukkan profil yang mirip. Dua sumbu PCA merangkum 95,1% variasi data RFM yang telah diolah.')
  z=np.log1p(r[['Recency','Frequency','Monetary']])
  chart(px.imshow(((z-z.mean())/z.std(ddof=0)).groupby(r.Segment).mean().loc[S].rename(index=dict(zip(S,short))),text_auto='.2f',color_continuous_scale=['#ffcc44','white','#185cb5'],color_continuous_midpoint=0,aspect='auto'),245)
  st.caption('Biru menunjukkan nilai di atas rata-rata setelah transformasi, kuning di bawahnya. Recency rendah berarti pelanggan baru saja berbelanja.')
 with st.expander('Unduh profil pelanggan'):
  subset=st.multiselect('Segmen yang disertakan dalam CSV',S,default=S)
  if subset:save(r[r.Segment.isin(subset)],'profil pelanggan')
elif page in (3,4):
 if page==4:
  one,two=st.columns([1,2])
  seg=one.selectbox('Segmen pelanggan',['Semua']+S,index=1,key='rec_seg')
 else:
  seg=st.selectbox('Kelompok pelanggan',['Semua']+S)
 x=a[a.Segmen==seg].copy()
 if page==3:
  st.write('Pilih kelompok pelanggan untuk melihat isi keranjang mereka. Analisis mencakup transaksi dengan setidaknya dua kode produk berbeda.')
  with st.expander('Saring kombinasi berdasarkan produk atau persentase'):
   st.caption('Support mengukur seberapa umum kombinasi itu. Confidence mengukur seberapa sering pelengkap ikut dibeli saat produk awal ada. Lift membandingkannya dengan rata-rata kelompok.')





   l,m,n=st.columns(3)
   sup=l.slider('Support minimum (%)',1. if seg=='Semua' else 2.,10.,step=.1)
   conf=m.slider('Confidence minimum (%)',40 if seg=='Semua' else 50,100)
   lift=n.slider('Lift minimum',1.,float(max(2,np.ceil(x.lift.max()))),step=.5)
   q=st.text_input('Cari nama atau kode produk').strip().upper()
   count=st.radio('Ukuran kombinasi',['Semua',2,3],horizontal=True)
   mask=(x.support>=sup/100)&(x.confidence>=conf/100)&(x.lift>=lift)
   if q:mask &= x[['jika_beli','maka_beli','kode_jika_beli','kode_maka_beli']].astype(str).agg(' '.join,axis=1).str.upper().str.contains(q,regex=False)
   if count!='Semua':mask &= (x.kode_jika_beli+' + '+x.kode_maka_beli).str.count(r'\+')==count-1
  y=x[mask].copy()
  st.write(f'{len(y)} dari {len(x)} aturan sesuai filter.')
  if len(y):
   y['Support (%)']=100*y.support
   y['Confidence (%)']=100*y.confidence
   best=y.sort_values(['confidence','support'],ascending=False).iloc[0]
   st.subheader('Pelengkap yang paling sering ikut dibeli saat produk awal ada')
   total={'Semua':33836,S[0]:20271,S[1]:7429,S[2]:3460,S[3]:2676}[seg]
   both=round(total*best.support)
   base=round(total*best['antecedent support'])
   st.markdown(f'<div class="pair"><div><small>Jika membeli</small><strong>{escape(best.jika_beli.title())}</strong></div><span class="arrow">→</span><div class="offer"><small>Sering juga membeli</small><strong>{escape(best.maka_beli.title())}</strong></div></div>',unsafe_allow_html=True)
   note(f'Dari {num(base)} keranjang berisi produk awal, {num(both)} juga memuat pelengkap ({num(best.confidence*100,2)}%). Di seluruh kelompok, kombinasi ini ditemukan dalam {num(both)} dari {num(total)} keranjang.')
   st.button('Cari ide penawaran untuk kelompok ini',on_click=suggest,args=(seg,),type='primary')



   st.subheader('Seberapa umum dan konsisten tiap kombinasi?')
   chart(px.scatter(y,x='Support (%)',y='Confidence (%)',color='lift',labels={'lift':'Lift (×)'},hover_data=['jika_beli','maka_beli'],color_continuous_scale=['#ffc836','#1159b9']).update_xaxes(ticksuffix='%').update_yaxes(ticksuffix='%'),460)
   st.caption('Setiap titik mewakili satu aturan. Makin ke kanan, makin banyak keranjang memuat kombinasi itu. Makin tinggi, makin sering pelengkap ikut dibeli. Biru lebih gelap berarti hubungan lebih kuat.')
   st.subheader('Produk mana yang bisa ditawarkan bersama?')
   ordered=y.sort_values(['confidence','support'],ascending=False)
   table=ordered[['jika_beli','maka_beli','Confidence (%)','Support (%)','lift']].copy()
   for key in ['Confidence (%)','Support (%)','lift']:
    table[key]=table[key].map(lambda v:num(v,2)+('×' if key=='lift' else '%'))
   table.columns=['Jika membeli','Juga membeli','Ikut dibeli','Dari semua keranjang','Kekuatan hubungan']
   st.dataframe(table,hide_index=True,use_container_width=True)
   st.markdown('**Cara membaca tabel** · Baca dari kiri ke kanan. Tanda + berarti semua produk di kolom itu ada bersama. Urutan kolom tidak menunjukkan urutan waktu pembelian.')
   st.write(f'Pada baris teratas sebelum tabel diurutkan ulang, **{num(best.confidence*100,2)}%** keranjang berisi produk awal juga memuat pelengkap. Jika dihitung dari seluruh keranjang kelompok ini, **{num(best.support*100,2)}%** memuat keduanya.')
   st.caption(f'Kekuatan hubungan {num(best.lift,2)}× berarti pelengkap muncul {num(best.lift,2)} kali lebih sering ketika produk awal ada dibandingkan rata-rata kelompok. Pola ini bisa menjadi ide paket promosi, tetapi belum membuktikan dampaknya.')

   save(y,'aturan terpilih')
   with st.expander('Jaringan produk pelengkap'):
    start=st.selectbox('Produk awal untuk peta',y.jika_beli.unique())
    sub=y[y.jika_beli==start].nlargest(6,'lift')
    st.write('Setiap garis menghubungkan produk awal dengan satu rekomendasi. Angka pada garis menunjukkan lift.')
    graph=go.Figure()
    for j,rec in enumerate(sub.itertuples()):
     graph.add_scatter(x=[0,1],y=[(len(sub)-1)/2,j],mode='lines+markers',line=dict(color='#6ca6ee',width=3),marker=dict(size=14,color=['#ffce35','#1764cc']),hoverinfo='skip')
     graph.add_annotation(x=.56,y=.44*(len(sub)-1)/2+.56*j,text=num(rec.lift,2)+'×',showarrow=False,bgcolor='white')
     graph.add_annotation(x=1,y=j,text=str(j+1),showarrow=False,xshift=20)
    graph.update_layout(showlegend=False)
    graph.update_xaxes(visible=False,range=[-.1,1.17])
    graph.update_yaxes(visible=False,range=[-.4,len(sub)-.6])
    chart(graph,150+40*len(sub))
    for j,label in enumerate(sub.maka_beli):st.write(f'{j+1}. {label}')
  else:st.info('Longgarkan filter untuk menemukan aturan lain.')
  if seg=='Semua':
   with panel():
    st.subheader('Kombinasi terpopuler di seluruh pasar')
    st.caption('Peringkat ini mencakup semua kombinasi yang mencapai support 1%, terpisah dari filter aturan di atas.')
    size=st.radio('Jumlah produk',[2,3],horizontal=True)
    z=f[f.ukuran==size].nlargest(10,'support')
    for row in z.itertuples():st.progress(float(row.support/z.support.max()),text=f'{num(row.support*100,2)}%  ·  {row.produk}')
    st.caption('Persentase menunjukkan bagian dari 33.836 keranjang yang memuat seluruh produk pada baris itu. Batang terpanjang menandai kombinasi paling umum dalam daftar.')
    save(f,'kombinasi produk')
 else:
  x['Pilihan']=x.jika_beli+'  ·  '+x.kode_jika_beli
  prod=two.selectbox('Produk dalam keranjang',x.Pilihan.unique(),help='Tanda + berarti semua produk yang tercantum dibeli bersama.')
  choices=x[x.Pilihan==prod]
  order=st.radio('Urutkan berdasarkan',['Paling sering ikut dibeli','Keterkaitan terkuat'],horizontal=True) if len(choices)>1 else ''
  y=choices.sort_values(['lift' if order.startswith('Keter') else 'confidence','support'],ascending=False)
  item=y.iloc[0]
  def names(t):return '<br>+ '.join(escape(v.title()) for v in t.split(' + '))
  st.markdown(f'<div class="pair"><div><small>Di keranjang</small><strong>{names(item.jika_beli)}</strong></div><span class="arrow">→</span><div class="offer"><small>Tawarkan juga</small><strong>{names(item.maka_beli)}</strong></div></div>',unsafe_allow_html=True)
  pct=100*item.confidence
  st.markdown(f'<div class="evidence"><b>≈ {round(pct)} dari 100</b> keranjang yang berisi produk awal juga memuat produk pelengkap.<div class="track"><div style="width:{pct}%"></div></div></div>',unsafe_allow_html=True)
  action={'Champions':'Tawarkan kombinasi ini sebagai penawaran khusus pelanggan loyal.','At-Risk Customers':'Uji penawaran paket ini untuk mengajak pelanggan kembali berbelanja.','New / Promising Customers':'Tawarkan voucher produk pelengkap untuk pembelian berikutnya.','Lost Customers':'Uji paket ini pada sebagian kecil pelanggan yang lama tidak berbelanja.','Semua':'Tampilkan produk pelengkap saat pembeli memasukkan produk awal ke keranjang.'}
  note('Ide promosi · '+action[seg])
  if len(y)>1:
   st.subheader('Pilihan pelengkap lainnya')
   for alt in y.iloc[1:5].itertuples():
    st.write(f'{alt.maka_beli.title()} · {num(alt.confidence*100,1)}% ikut dibeli · lift {num(alt.lift,2)}×')
  with st.expander('Lihat angka dan cara membacanya'):
   st.write(f'**Confidence {num(pct,2)}%** — persentase keranjang berisi produk awal yang juga memuat pelengkap.')
   st.write(f'**Support {num(item.support*100,2)}%** — persentase seluruh keranjang di kelompok ini yang memuat kombinasi tersebut.')
   st.write(f'**Lift {num(item.lift,2)}×** — produk pelengkap muncul {num(item.lift,2)} kali lebih sering saat produk awal ada dibandingkan rata-rata kelompok.')
   st.caption('Analisis hanya mencakup keranjang dengan minimal dua kode produk berbeda. Angka menunjukkan pola belanja historis. Dampak promosi perlu diuji terpisah.')
   st.caption('Ambang aturan · '+('support ≥ 1%, confidence ≥ 40%, lift > 1' if seg=='Semua' else 'support ≥ 2%, confidence ≥ 50%, lift > 1'))
   st.dataframe(y[['maka_beli','kode_maka_beli','confidence','support','lift']],hide_index=True)
  save(y,'rekomendasi produk')
else:
 st.subheader('Dari data mentah ke transaksi yang dianalisis')
 steps=pd.DataFrame({'Tahap':['Data awal','Identitas dan deskripsi lengkap','Tanpa duplikat','Tanpa pembatalan','Harga dan jumlah positif','Hanya kode produk'],'Baris':[1067371,824364,797885,779495,779425,776577]})
 steps['Dihapus pada tahap ini']=-steps.Baris.diff().fillna(0).astype(int)
 st.dataframe(steps,hide_index=True,use_container_width=True)
 st.write('Satu invoice bisa memuat beberapa baris produk. Sebanyak 776.577 baris bersih mewakili 36.594 transaksi dari 41 negara. Penjualan dihitung dari harga dikali jumlah unit, setelah pembatalan dikeluarkan. Nilai ini tidak mengukur laba.')
 with st.expander('Mengapa empat segmen?',expanded=True):
  st.write('Kami menghitung RFM per pelanggan, memakai log(1+x) dan menyamakan skala sebelum K-Means. Dua kelompok unggul pada tiga indeks. Empat dipilih karena penurunan inertia mulai melandai dan tim bisa membedakan empat sasaran pemasaran.')
  e=pd.read_csv(P/'cluster_evaluation.csv')
  field=st.selectbox('Indeks evaluasi',e.columns[1:])
  chart(px.line(e,x='k',y=field,markers=True,text=e[field].map(lambda v:num(v,3))).update_traces(textposition='top center').add_vline(x=4,line_color='#f2b800'),245)
  st.caption('Inertia dan Davies-Bouldin lebih rendah lebih baik. Silhouette dan Calinski-Harabasz lebih tinggi lebih baik. Evaluasi menggunakan 10 inisialisasi, model akhir 20 dengan seed 123.')
  st.write('VIF setelah transformasi log menunjukkan Recency 1,46, Frequency 3,94 dan Monetary 3,63.')
  chart(px.imshow(r[['Recency','Frequency','Monetary']].corr(method='spearman'),text_auto='.2f',aspect='auto',color_continuous_scale=['#ffd13c','white','#1256af'],zmin=-1,zmax=1),235)
  st.caption('Korelasi Spearman mendekati 1 berarti dua indikator cenderung naik bersama. Nilai negatif menunjukkan arah yang berlawanan.')
 st.subheader('Bagaimana Apriori menemukan pola?')
 with panel():
  st.write('Apriori mencari produk yang sering masuk ke keranjang yang sama. Satu nomor transaksi dihitung sebagai satu keranjang, berapa pun jumlah barangnya.')
  kpi(('Keranjang berisi ≥ 2 produk','33.836'),('Produk yang sering muncul','619'),('Pasangan produk','311'),('Kombinasi tiga produk','65'))
  st.markdown('**Mengapa mulai dari satu produk?** Jika satu produk muncul kurang dari 339 kali, pasangan yang memuatnya juga tidak mungkin mencapai 339 keranjang. Apriori bisa melewati pasangan itu. Prinsip yang sama berlaku saat mencari kombinasi tiga produk.')
  st.caption('Batas 339 keranjang berasal dari 1% × 33.836, dibulatkan ke atas. Setiap kode dihitung sekali per keranjang.')
  st.subheader('Coba lihat dua warna cangkir Regency')
  direction=st.radio('Pilih warna yang sudah ada di keranjang',['Merah muda','Hijau'],horizontal=True)
  first,second=('merah muda','hijau') if direction=='Merah muda' else ('hijau','merah muda')
  pair=a[(a.Segmen=='Semua') & (a.kode_jika_beli.astype(str)=='22698') & (a.kode_maka_beli.astype(str)=='22697')].iloc[0]
  n=33836
  na,nb=[round(n*pair[k]) for k in ['antecedent support','consequent support']]
  if first=='hijau':na,nb=nb,na
  both=round(n*pair.support)
  st.markdown(f'<div class="pair"><div><small>Cangkir {first}</small><strong>{num(na)} keranjang</strong></div><span class="arrow">→</span><div class="offer"><small>Juga berisi cangkir {second}</small><strong>{num(both)} keranjang</strong></div></div>',unsafe_allow_html=True)
  st.markdown(f'**Seberapa sering cangkir {second} ikut dibeli?**')
  for label,ratio in [(f'Saat cangkir {first} ada',both/na),('Di seluruh keranjang',nb/n)]:
   st.progress(ratio,text=f'{label}  ·  {num(ratio*100,2)}%')
  note(f'Dari 100 keranjang berisi cangkir {first}, sekitar {round(100*both/na)} juga berisi cangkir {second}. Coba tawarkan warna {second} sebagai pelengkap.')
  st.markdown(f'**Support · {num(100*both/n,2)}%** — Kedua warna muncul bersama dalam {both} dari {num(n)} keranjang.')
  st.markdown(f'**Confidence · {num(100*both/na,2)}%** — Dari {na} keranjang berisi warna {first}, sebanyak {both} juga memuat warna {second}.')
  st.markdown(f'**Lift · {num(both*n/(na*nb),2)}×** — Warna {second} muncul {num(both*n/(na*nb),2)} kali lebih sering saat warna {first} ada dibandingkan rata-rata keseluruhan.')
  st.caption('Ganti warna awal untuk melihat mengapa confidence berubah. Jumlah keranjang berisi kedua warna tetap sama, tetapi jumlah keranjang yang menjadi pembanding berbeda.')
 with st.expander('Bagaimana 480 aturan dipilih?'):
  st.write('Dari 1.012 aturan awal dengan lift minimal 1, sebanyak 480 memenuhi tiga syarat berikut.')
  st.markdown('- Kombinasi muncul dalam minimal 1% keranjang.\n- Pelengkap hadir pada minimal 40% keranjang yang memuat produk awal.\n- Pelengkap lebih sering muncul saat produk awal ada dibandingkan rata-rata (lift > 1).')
  st.caption('Untuk analisis tiap segmen, batas support sebesar 2%, confidence 50%, dan lift di atas 1.')
 st.markdown('**Sumber data** · [Online Retail II di Kaggle](https://www.kaggle.com/datasets/tunguz/online-retail-ii). Data diolah oleh Kelompok 7.  \nKredit dataset asli · Daqing Chen (2019) · [DOI](https://doi.org/10.24432/C5CG6D) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)')
 save(steps,'pembersihan data')
 save(a,'semua aturan')
