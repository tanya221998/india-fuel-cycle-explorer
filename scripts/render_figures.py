"""Rebuild curated CSVs, embedded browser data, and original Matplotlib figures.
No scraping, estimation of fuel flows, or external data dependencies.
"""
from pathlib import Path
import csv, json, hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
R = Path(__file__).resolve().parents[1]
(R/'assets').mkdir(exist_ok=True)
DATA = json.loads((R/'data/evidence.json').read_text())
INK, TEAL, CORAL, PAPER = '#172d35', '#12645f', '#a44d38', '#f7f5ef'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,'svg.fonttype':'none','figure.facecolor':PAPER,'axes.facecolor':PAPER})

def csv_write(name, rows):
    with (R/'data'/name).open('w', newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader();w.writerows(rows)
csv_write('generation.csv', DATA['generation'])
csv_write('waste.csv', DATA['waste'])
csv_write('paper_claims.csv', DATA['paper_claims'])
# A JS literal supports direct file:// opening as well as GitHub Pages hosting.
(R/'assets/evidence.js').write_text('window.EVIDENCE = '+json.dumps(DATA,ensure_ascii=False,indent=2)+';\n')
ys=[x['million_kwh']/1000 for x in DATA['generation']]
labels=[x['fy'].replace('20','',1) for x in DATA['generation']]
fig,axes=plt.subplots(1,2,figsize=(13,5.1),gridspec_kw={'width_ratios':[1.15,1]})
fig.subplots_adjust(left=.06,right=.97,top=.74,bottom=.25,wspace=.30)
fig.text(.06,.94,'INDIA / NUCLEAR FUEL CYCLE',fontsize=10,color=TEAL,weight='bold')
fig.text(.06,.84,'Recycling is a strategy. What can the data tell us?',fontsize=19,weight='bold')
ax=axes[0]; xs=list(range(5));ax.plot(xs,ys,color=TEAL,lw=2.5,marker='o',ms=7)
ax.fill_between(xs,ys,0,color=TEAL,alpha=.07);ax.set_ylim(0,65);ax.set_xticks(xs,labels);ax.set_ylabel('Electricity generated (TWh)');ax.set_title('Energy context, not recycling throughput',loc='left',fontsize=11,pad=18)
ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
for x,y in zip(xs,ys):ax.annotate(f'{y:.2f}',(x,y),xytext=(0,9),textcoords='offset points',ha='center',fontsize=9)
ax=axes[1];values=[r['annual_m3_approx'] for r in DATA['waste']]; ax.scatter(values,[0,1],color=[TEAL,CORAL],s=90,zorder=3);ax.set_yticks([0,1],['Low-level','Intermediate-level']);ax.set_ylim(1.5,-.5);ax.set_xscale('log');ax.set_xlim(10,1e6);ax.set_xticks([10,100,1000,10000,100000]);ax.xaxis.set_major_formatter(FuncFormatter(lambda v,p:f'{v:,.0f}'));ax.set_xlabel('Reported annual waste volume (m³), logarithmic scale');ax.set_title('Different waste classes, different volumes',loc='left',fontsize=11,pad=18);ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
for i,v in enumerate(values):ax.text(v*1.18,i,f'≈{v:,.0f} m³',va='center',fontsize=10)
fig.text(.06,.13,'Electricity: FY 2020–21 to 2024–25 · DAE/PIB, 11 February 2026 (S1).',fontsize=9)
fig.text(.06,.085,'Waste: approximate annual figures reported over the preceding ten years · DAE/PIB, 23 July 2025 (S2).',fontsize=9)
fig.text(.06,.04,'Waste volume is not radioactivity. These series cannot establish how much fuel India recycled. Original visualization: Tanya Singh.',fontsize=9,color=CORAL)
for ext in ['svg','png','pdf']:fig.savefig(R/f'assets/overview.{ext}',dpi=170)
plt.close(fig)
# A paper-derived figure preserves the strict lower-bound qualifier.
fig,ax=plt.subplots(figsize=(10,3.5));fig.subplots_adjust(left=.08,right=.94,top=.65,bottom=.32)
fig.text(.08,.91,'FROM THE LITERATURE',color=TEAL,fontsize=10,weight='bold');fig.text(.08,.79,'A small waste stream can carry substantial radioactivity.',fontsize=16,weight='bold')
ax.axvspan(98,100,color=CORAL,alpha=.4);ax.axvline(98,color=CORAL,lw=2,ls='--');ax.set_xlim(0,100);ax.set_ylim(0,1);ax.set_yticks([]);ax.set_xticks([0,25,50,75,100],['0','25','50','75','100']);ax.set_xlabel('Share of spent-fuel radioactivity in high-level liquid waste (%)');ax.spines['bottom'].set_color('#aab3af');ax.text(97,.52,'>98% →',ha='right',color=CORAL,weight='bold',fontsize=15)
fig.text(.08,.13,'S3 · Mehta et al., BARC Newsletter 380 (2022), p. 24. The paper states a lower bound, not an exact fraction.',fontsize=9)
fig.text(.08,.06,'Scope: the waste stream described in the paper. Not a current national measurement, mass share, or recycling efficiency.',fontsize=9)
for ext in ['svg','png','pdf']:fig.savefig(R/f'assets/paper-bound.{ext}',dpi=170)
plt.close(fig)
manifest={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/'data').glob('*')) if p.name!='manifest.json'}
(R/'data/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Built CSV exports, browser data, six Matplotlib exports, and data checksums.')

