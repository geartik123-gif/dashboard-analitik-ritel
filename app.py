from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from html import escape
st.set_page_config(page_title="Dashboard Analitik Ritel",layout="wide")
P=Path(__file__).parent/'data'
st.markdown("""<style>
.stApp{background:radial-gradient(ellipse at 90% 0%,#fff1bb,transparent 32%),radial-gradient(ellipse at 25% 20%,#d9ecff,transparent 55%),#f3f8ff;background-attachment:fixed}
header[data-testid=stHeader]{background:transparent}
.block-container{padding:3rem 4% 4rem;max-width:1500px}
[data-testid=stSidebar]{background:#ffffffdf;border-right:1px solid white}
[data-testid=stVerticalBlockBorderWrapper]{background:#ffffffbf;border:1px solid white!important;border-radius:21px;box-shadow:0 9px 30px #24487809;backdrop-filter:blur(16px)}
[data-testid=stSidebar] button{border:0;border-radius:12px;justify-content:flex-start;padding:12px 15px}
[data-testid=stSidebar] button[kind=secondary]{background:transparent}
[data-testid=stSidebar] button:hover{background:#daeaff;color:#123665}
.hero{background:linear-gradient(112deg,#092e67,#125dc2 71%,#358ad9);border-radius:24px;position:relative;overflow:hidden;padding:30px;color:white;box-shadow:0 14px 28px #145fc122}
.hero b{font-size:clamp(24px,2.4vw,38px);line-height:1.12;display:block;margin:10px 0;max-width:72%;letter-spacing:-.8px}
.hero span{display:block;max-width:69%;color:#e3efff;font-size:15px}
.hero small,.brand{font-weight:800;letter-spacing:1.8px;color:#ffda57}
.art{position:absolute;right:4%;top:12%;height:78%;width:23%}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;margin:4px 0}
.tile{border-radius:19px;background:#ffffffcc;padding:18px;border:1px solid white;box-shadow:0 6px 18px #21427008;font-size:14px;color:#45607f}
.tile:first-child{background:linear-gradient(130deg,#ffe891,#ffd047);color:#183955}
.tile strong{display:block;color:#0b305d;font-size:clamp(18px,1.85vw,30px);letter-spacing:-.7px;line-height:1.5}
.note{background:#e9f3ff;border-radius:12px;border-left:4px solid #ffc526;padding:14px 18px;color:#123c70;font-size:15px}
h2,h3{letter-spacing:-.6px}
@media(max-width:950px){.kpis{grid-template-columns:1fr 1fr}.art{display:none}.hero b,.hero span{max-width:100%}.tile{padding:12px}}
</style>""",unsafe_allow_html=True)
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
 g.update_layout(height=h,margin=dict(l=8,r=18,t=16,b=8),paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(color='#173b66',size=13),legend=dict(orientation='h',y=-.19),separators=',.')
 g.update_yaxes(gridcolor='#dfeafa')
 st.plotly_chart(g,use_container_width=True,theme=None,config={'displaylogo':False,'scrollZoom':False})
def save(x,name):st.download_button('Unduh '+name+' · CSV',x.to_csv(index=False).encode('utf-8-sig'),name+'.csv','text/csv',icon=':material/download:')
def panel():return st.container(border=True)
def change(i):st.session_state.page=i
page=st.session_state.setdefault('page',0)
menus=['Ringkasan','Eksplorasi transaksi','Segmen pelanggan','Pola pembelian','Rekomendasi','Data & metode']
with st.sidebar:
 st.markdown('<div style="color:#103e82;font-size:20px;font-weight:850;line-height:1.2;border-left:6px solid #ffcd37;padding-left:12px">DASHBOARD<br>ANALITIK RITEL</div>',unsafe_allow_html=True)
 st.caption('Online Retail II  /  2009–2011')
 st.divider()
 for i,ic in enumerate(['space_dashboard','monitoring','groups','shopping_basket','tips_and_updates','database']):
  st.button(menus[i],icon=f':material/{ic}:',type='primary' if i==page else 'secondary',on_click=change,args=(i,),use_container_width=True)
 st.divider()
 st.caption('Kelompok 7  ·  Statistika ITS  \nData Mining dan Visualisasi')
 st.caption('Nilai penjualan dalam pound sterling (£).')
prof=r.groupby('Segment').agg(Pelanggan=('CustomerID','size'),Penjualan=('Monetary','sum')).loc[S]
prof['Porsi pelanggan']=prof.Pelanggan/len(r)*100
prof['Porsi penjualan']=prof.Penjualan/prof.Penjualan.sum()*100
def trend(x):
 metric=st.radio('Tampilkan',['Penjualan (£)','Transaksi','Pelanggan aktif'],horizontal=True)
 z=x.resample('MS',on='InvoiceDate').agg({'TotalPrice':'sum','Invoice':'nunique','CustomerID':'nunique'})
 z.columns=['Penjualan (£)','Transaksi','Pelanggan aktif']
 chart(go.Figure(go.Scatter(x=z.index,y=z[metric],mode='lines+markers',line=dict(color='#1266cf',width=3),fill='tozeroy',fillcolor='rgba(22,127,255,0.09)',hovertemplate='%{x|%m/%Y} · %{y:,.0f}<extra></extra>')),265)
 st.caption('Bulan pertama atau terakhir bisa tidak lengkap. Data berakhir pada 9 Desember 2011.')
if page:st.header(menus[page])
if page==0:
 st.markdown("""<div class="hero"><small>DASHBOARD ANALITIK RITEL</small><b>Segmentasi Pelanggan dan Pola Pembelian</b><span>Memahami karakteristik pelanggan dan keterkaitan produk untuk mendukung strategi pemasaran yang tepat sasaran.</span>
 <svg class="art" viewBox="0 0 210 154"><circle cx="115" cy="78" r="73" fill="#ffffff12"/><g transform="rotate(9 120 80)"><rect x="76" y="18" width="117" height="116" rx="21" fill="#ffffff22" stroke="#ffffff66"/><path d="M88 96L120 72 142 81 177 41" stroke="#fff" stroke-width="6" fill="none"/></g><g transform="rotate(-9 80 90)"><rect x="14" y="57" width="123" height="89" fill="#ffcf39" rx="16"/><path d="M51 76V54a24 24 0 0 1 48 0V76" fill="none" stroke="#ffeb99" stroke-width="10" stroke-linecap="round"/><path d="M51 123v-12m24 12V99m24 24V87" stroke="#163f82" stroke-width="12" stroke-linecap="round"/></g></svg></div>""",unsafe_allow_html=True)
 kpi(('Total penjualan','£'+num(d.TotalPrice.sum()/1e6,2)+' juta'),('Pelanggan',num(len(r))),('Transaksi',num(d.Invoice.nunique())),('Kode produk',num(d.StockCode.nunique())))
 left,right=st.columns([1.55,1])
 with left, panel():
  st.subheader('Siapa penyumbang penjualan terbesar?')
  g=go.Figure()
  for key,color in zip(prof.columns[-2:],['#2975dc','#ffca38']):
   g.add_bar(name=key,y=short,x=prof[key],orientation='h',marker_color=color,text=[num(v,1)+'%' for v in prof[key]],textposition='outside')
  g.update_xaxes(range=[0,90],visible=False)
  g.update_yaxes(autorange='reversed')
  chart(g,310)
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
  chart(px.imshow(h,color_continuous_scale=['#eff6ff','#7ebcf8','#09479f'],aspect='auto',labels=dict(x='Jam transaksi',y='',color='Transaksi')).update_layout(coloraxis_showscale=False),280)
  note(f'{day} pukul {hour:02}.00 mencatat {num(h.loc[day,hour])} transaksi sepanjang periode pilihan. Gunakan jam ramai ini sebagai titik awal untuk menguji waktu promosi.')
 with panel():
  size=st.radio('Jumlah peringkat',[5,10,20],horizontal=True,index=1)
  by=st.selectbox('Urutkan berdasarkan',['Penjualan (£)','Unit terjual','Jumlah transaksi'])
  for col,title in [('Description','Produk'),('Country','Negara')]:
   z=x.groupby(col,observed=True).agg({'TotalPrice':'sum','Quantity':'sum','Invoice':'nunique'})
   z.columns=['Penjualan (£)','Unit terjual','Jumlah transaksi']
   z=z.nlargest(size,by).iloc[::-1]
   st.subheader(title+' teratas')
   chart(px.bar(z,x=by,y=z.index.astype(str),orientation='h',color_discrete_sequence=['#216cd4']).update_yaxes(title=''),100+32*len(z))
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
 seg=st.selectbox('Profil segmen',S,index=S.index(v.Segment) if cid and len(u) else 0)
 x=r[r.Segment==seg]
 kpi(('Pelanggan',num(len(x))),('Jeda rata-rata',num(x.Recency.mean(),1)+' hari'),('Rerata transaksi',num(x.Frequency.mean(),1)),('Rerata belanja','£'+num(x.Monetary.mean(),2)))
 note(strategies[S.index(seg)])
 with panel():
  st.subheader('Bagaimana sebaran perilaku belanja?')
  field=st.radio('Indikator',['Recency','Frequency','Monetary'],horizontal=True)
  st.caption('Recency menunjukkan hari sejak transaksi terakhir. Frequency menghitung transaksi unik. Monetary menjumlahkan belanja dalam £. Garis tengah kotak menunjukkan median.')
  chart(px.box(r,x=field,y='Segment',color='Segment',category_orders={'Segment':S},color_discrete_map=dict(zip(S,colors)),log_x=field!='Recency',points=False).update_layout(showlegend=False).update_yaxes(title=''))
  st.caption('Skala logaritmik untuk frekuensi dan nilai belanja. Titik ekstrem disembunyikan agar kotak mudah dibaca.')
 with panel():
  st.subheader('Peta kemiripan pelanggan')
  chart(px.scatter(r,x='PC1',y='PC2',color='Segment',color_discrete_map=dict(zip(S,colors)),hover_data=['CustomerID','Recency','Frequency','Monetary'],opacity=.55),440)
  st.caption('Setiap titik mewakili satu pelanggan. Titik yang berdekatan menunjukkan profil yang mirip. Dua sumbu PCA merangkum 95,1% variasi data RFM yang telah diolah.')
  z=np.log1p(r[['Recency','Frequency','Monetary']])
  chart(px.imshow(((z-z.mean())/z.std(ddof=0)).groupby(r.Segment).mean().loc[S],text_auto='.2f',color_continuous_scale=['#ffcc44','white','#185cb5'],color_continuous_midpoint=0,aspect='auto'),245)
  st.caption('Biru menunjukkan nilai di atas rata-rata setelah transformasi, kuning di bawahnya. Recency rendah berarti pelanggan baru saja berbelanja.')
 save(x,'profil pelanggan')
elif page in (3,4):
 seg=st.selectbox('Kelompok pelanggan',['Semua']+S,index=int(page==4))
 x=a[a.Segmen==seg].copy()
 st.caption('Keranjang berisi minimal dua kode produk berbeda. '+('Seluruh pasar · support ≥ 1%, confidence ≥ 40%, lift > 1.' if seg=='Semua' else 'Per segmen · support ≥ 2%, confidence ≥ 50%, lift > 1.'))
 if page==3:
  st.subheader('Produk apa yang sering dibeli bersamaan?')
  st.write('Support menunjukkan persentase keranjang yang memuat kombinasi produk. Confidence melihat berapa persen keranjang berisi produk awal yang juga berisi produk pelengkap. Lift di atas 1 berarti keduanya muncul bersama lebih sering dari perkiraan jika pembelian saling bebas.')
  with panel():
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
    chart(px.scatter(y,x='Support (%)',y='Confidence (%)',color='lift',hover_data=['jika_beli','maka_beli'],color_continuous_scale=['#ffc836','#1159b9']))
    st.caption('Setiap titik adalah satu aturan. Semakin ke kanan, semakin umum kombinasinya. Semakin tinggi, semakin sering produk pelengkap ikut dibeli ketika produk awal ada.')
    st.dataframe(y[['jika_beli','maka_beli','Support (%)','Confidence (%)','lift']].sort_values('lift',ascending=False).round(2).rename(columns={'jika_beli':'Produk awal','maka_beli':'Produk pelengkap'}),hide_index=True,use_container_width=True)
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
    save(f,'kombinasi produk')
 else:
  if seg!='Semua':note(strategies[S.index(seg)])
  st.write('Pilih produk awal dari aturan yang tersedia. Tanda + berarti semua produk pada sisi tersebut harus hadir bersama.')
  x['Pilihan']=x.jika_beli+'  ·  '+x.kode_jika_beli
  prod=st.selectbox('Produk di keranjang',x.Pilihan.unique())
  order=st.radio('Prioritaskan',['Paling sering ikut dibeli','Keterkaitan terkuat'],horizontal=True)
  y=x[x.Pilihan==prod].sort_values('lift' if order.startswith('Keter') else 'confidence',ascending=False)
  for item in y.head(5).itertuples():
   with panel():
    st.caption('PRODUK PELENGKAP  /  '+item.kode_maka_beli)
    st.subheader(item.maka_beli)
    st.write(f'Dari 100 keranjang yang berisi produk awal, sekitar {round(item.confidence*100)} juga memuat produk pelengkap ini.')
    st.write(f'Confidence {num(item.confidence*100,2)}%  ·  Support {num(item.support*100,2)}%  ·  Lift {num(item.lift,2)}×')
  st.caption('Uji paket ini pada kelompok kecil dan bandingkan dengan pelanggan tanpa penawaran. Pola pembelian historis belum membuktikan dampak promo.')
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
  chart(px.line(e,x='k',y=field,markers=True).add_vline(x=4,line_color='#f2b800'),245)
  st.caption('Inertia dan Davies-Bouldin lebih rendah lebih baik. Silhouette dan Calinski-Harabasz lebih tinggi lebih baik. Evaluasi menggunakan 10 inisialisasi, model akhir 20 dengan seed 123.')
  st.write('VIF setelah transformasi log menunjukkan Recency 1,46, Frequency 3,94 dan Monetary 3,63.')
  chart(px.imshow(r[['Recency','Frequency','Monetary']].corr(method='spearman'),text_auto='.2f',aspect='auto',color_continuous_scale=['#ffd13c','white','#1256af'],zmin=-1,zmax=1),235)
  st.caption('Korelasi Spearman mendekati 1 berarti dua indikator cenderung naik bersama. Nilai negatif menunjukkan arah yang berlawanan.')
 with st.expander('Bagaimana Apriori menemukan pola?'):
  st.write('33.836 invoice memiliki minimal dua kode berbeda. Dari 4.614 kode, 619 muncul di setidaknya 1% keranjang. Apriori menguji hingga tiga produk. Dari 1.012 aturan awal dengan lift ≥ 1, sebanyak 480 memiliki confidence ≥ 40% dan lift > 1. Analisis per segmen menggunakan support ≥ 2% dan confidence ≥ 50% dengan lift > 1.')
 st.markdown('Daqing Chen · [Online Retail II, UCI](https://doi.org/10.24432/C5CG6D) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Data dibersihkan dan dianalisis oleh Kelompok 7.')
 save(steps,'pembersihan data')
 save(a,'semua aturan')
