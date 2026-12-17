"""Generate consistent static charts from the cleaned records."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

TEAL='#007E78'; NAVY='#142C42'; BLUE='#4979A6'; GREY='#DCE6E8'
def style():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,
                         'axes.labelcolor':NAVY,'text.color':NAVY,'xtick.color':NAVY,'ytick.color':NAVY,
                         'figure.facecolor':'white','axes.facecolor':'white','axes.titleweight':'bold'})
def money(x,pos): return f'{x/1000:,.0f}k'
def category_chart(cat):
    style(); fig,ax=plt.subplots(figsize=(8.8,4.2),layout='constrained')
    s=cat.sort_values('net_sales_ghs'); bars=ax.barh(s.index,s.net_sales_ghs,color=[TEAL if x=='Electronics' else BLUE for x in s.index])
    ax.bar_label(bars,labels=[f'GH₵{x/1000:.1f}k' for x in s.net_sales_ghs],padding=5,fontsize=11)
    ax.set(xlabel='Net sales (GHS)',xlim=(0,s.net_sales_ghs.max()*1.29),title='Net sales by product category | simulated 2025')
    ax.xaxis.set_major_formatter(FuncFormatter(money)); ax.grid(axis='x',alpha=.18); ax.set_axisbelow(True)
    return fig
def monthly_chart(monthly):
    style(); fig,ax=plt.subplots(figsize=(8.8,4.2),layout='constrained')
    x=np.arange(12); ax.plot(x,monthly.net_sales_ghs,marker='o',color=TEAL,lw=2.8)
    ax.set(xticks=x,xticklabels=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],ylabel='Net sales (GHS)',ylim=(0,monthly.net_sales_ghs.max()*1.18),title='Monthly net sales | simulated 2025')
    ax.yaxis.set_major_formatter(FuncFormatter(money)); ax.grid(axis='y',alpha=.2)
    j=monthly.net_sales_ghs.argmax(); ax.annotate(f'GH₵{monthly.net_sales_ghs.iloc[j]/1000:.1f}k',(j,monthly.net_sales_ghs.iloc[j]),xytext=(-8,15),textcoords='offset points',ha='right')
    return fig
def distribution_chart(df):
    style(); fig,ax=plt.subplots(figsize=(8.8,4.2),layout='constrained')
    ax.hist(df.net_sales_ghs,bins=35,color=BLUE,edgecolor='white')
    median=df.net_sales_ghs.median(); ax.axvline(median,color=TEAL,lw=2,label=f'Median GH₵{median:.2f}')
    ax.set(xlabel='Net order value (GHS)',ylabel='Transaction count',title='Distribution of order value | simulated 2025'); ax.legend(frameon=False); return fig
def channel_chart(channels):
    style(); fig,ax=plt.subplots(figsize=(8.8,4.2),layout='constrained')
    s=channels.sort_values('transactions'); bars=ax.barh(s.index,s.transactions,color=[GREY if x=='Unknown' else BLUE for x in s.index]); ax.bar_label(bars,fmt='%d',padding=5)
    ax.set(xlabel='Valid transactions',xlim=(0,s.transactions.max()*1.2),title='Transactions by shopping channel | simulated 2025'); ax.grid(axis='x',alpha=.18); ax.set_axisbelow(True); return fig
def discount_chart(disc):
    style(); fig,ax=plt.subplots(figsize=(8.8,4.2),layout='constrained')
    s=disc.avg_order_ghs; bars=ax.barh(s.index,s,color=[TEAL,BLUE]); ax.bar_label(bars,labels=[f'GH₵{v:.2f}' for v in s],padding=5)
    ax.set(xlabel='Average net order value (GHS)',xlim=(0,s.max()*1.25),title='Order value by discount status | simulated 2025'); ax.grid(axis='x',alpha=.18); ax.set_axisbelow(True); return fig
