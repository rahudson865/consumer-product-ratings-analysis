"""Reproducible descriptive and exploratory product review analysis."""
import argparse,json
from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent

def load(path):
    d=pd.read_csv(path)
    if set(d.columns)!=set(['Brand','Variety','Style','Country','Stars']): raise ValueError('Unexpected schema')
    audit={'rows':len(d),'missing':d.isna().sum().to_dict(),'duplicates':int(d.duplicated().sum())}
    d['Stars']=pd.to_numeric(d.Stars,errors='raise')
    if not d.Stars.between(0,5).all(): raise ValueError('Invalid rating')
    if d[['Brand','Variety','Country']].isna().any().any(): raise ValueError('Missing required category')
    d['duplicate']=d.duplicated()
    for c in ['Brand','Variety','Style','Country']: d[c]=d[c].str.strip()
    d.Style=d.Style.fillna('Unknown')
    return d,audit

def benchmark(d,col,minimum=20):
    g=d.groupby(col).Stars.agg(['count','mean','std'])
    g=g[g['count']>=minimum].copy()
    g['margin']=stats.t.ppf(.975,g['count']-1)*g['std']/np.sqrt(g['count'])
    return g.sort_values('mean',ascending=False)

def test_groups(d,col,minimum):
    groups=[g.Stars.values for _,g in d.groupby(col) if len(g)>=minimum]
    h,p=stats.kruskal(*groups); n=sum(map(len,groups)); k=len(groups)
    return {'H':float(h),'p':float(p),'groups':k,'n':n,'epsilon_squared':float(max(0,(h-k+1)/(n-k)))}

def run(path,minimum=20):
    d,audit=load(path); out=ROOT/'output'; out.mkdir(exist_ok=True); vis=ROOT/'visualizations'; vis.mkdir(exist_ok=True)
    b=benchmark(d,'Brand',minimum); c=benchmark(d,'Country',minimum); s=benchmark(d,'Style',minimum)
    assortment=d.groupby('Brand').Variety.nunique().sort_values(ascending=False)
    result={'audit':audit,'brands':int(d.Brand.nunique()),'countries':int(d.Country.nunique()),'mean':float(d.Stars.mean()),'median':float(d.Stars.median()),'deduplicated_mean':float(d.loc[~d.duplicate,'Stars'].mean()),'minimum':minimum,'tests':{k:test_groups(d,k,minimum) for k in ['Brand','Country','Style']},'top_brand':b.index[0],'top_brand_mean':float(b.iloc[0]['mean']),'top_country':c.index[0],'top_country_mean':float(c.iloc[0]['mean']),'distinct_brand_variety':int(d[['Brand','Variety']].drop_duplicates().shape[0])}
    # Exploratory adjusted associations, reference levels determined by formula encoding.
    import statsmodels.formula.api as smf
    m=d.copy()
    for k in ['Brand','Country','Style']:
        counts=m[k].value_counts(); m[k]=m[k].where(m[k].map(counts)>=minimum,'Other')
    fit=smf.ols('Stars ~ C(Brand) + C(Country) + C(Style)',data=m).fit(cov_type='HC3')
    result['model']={'r_squared':float(fit.rsquared),'adjusted_r_squared':float(fit.rsquared_adj),'design_rank':int(fit.model.rank),'columns':int(fit.model.exog.shape[1])}
    fit.params.rename('coefficient').to_csv(out/'model_coefficients.csv')
    for name,g in [('brands',b),('countries',c),('styles',s),('assortment',assortment)]: g.to_csv(out/f'{name}.csv')
    d.to_csv(out/'validated_reviews.csv',index=False)
    def save(name,title,xlabel='',ylabel=''):
        plt.title(title,loc='left',fontweight='bold'); plt.xlabel(xlabel); plt.ylabel(ylabel); plt.tight_layout(); plt.savefig(vis/f'{name}.png',dpi=160); plt.close()
    plt.figure(figsize=(8,4)); plt.hist(d.Stars,bins=20); save('rating_distribution','Distribution of review ratings','Stars','Reviews')
    for name,g in [('brand_benchmarks',b),('country_benchmarks',c)]:
        g=g.head(15).iloc[::-1]; plt.figure(figsize=(9,6)); plt.errorbar(g['mean'],range(len(g)),xerr=g.margin,fmt='o'); plt.yticks(range(len(g)),[f'{i} (n={n})' for i,n in zip(g.index,g['count'])]); save(name,'Rating benchmarks • 95% t intervals','Mean stars')
    plt.figure(figsize=(8,5)); assortment.head(15).sort_values().plot.barh(); save('assortment','Distinct varieties by brand','Distinct variety names')
    plt.figure(figsize=(8,4)); d.Style.value_counts().sort_values().plot.barh(); save('packaging','Packaging representation','Reviews')
    top=d.Country.value_counts().head(10).index; pd.crosstab(d.Country,d.Style,normalize='index').loc[top].plot.bar(stacked=True,figsize=(10,5)); plt.legend(bbox_to_anchor=(1,1)); save('composition','Packaging composition by country','Country','Share of reviews')
    p=d.pivot_table(index='Country',columns='Style',values='Stars',aggfunc='mean').loc[top]; n=d.pivot_table(index='Country',columns='Style',values='Stars',aggfunc='count').reindex_like(p); p=p.where(n>=5); plt.figure(figsize=(9,6)); plt.imshow(p,vmin=0,vmax=5,aspect='auto'); plt.colorbar(label='Mean stars'); plt.xticks(range(len(p.columns)),p.columns,rotation=45); plt.yticks(range(len(p)),p.index); save('heatmap','Country × packaging ratings (n ≥ 5)')
    plt.figure(figsize=(8,5)); plt.scatter(assortment.loc[b.index],b['mean']); save('assortment_rating','Assortment and rating among eligible brands','Distinct varieties','Mean stars')
    plt.figure(figsize=(8,5)); d[d.Style.isin(s.index)].boxplot(column='Stars',by='Style'); plt.suptitle(''); save('style_variability','Rating variability by packaging','Packaging','Stars')
    (out/'results.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2)); return result

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--data',type=Path,default=ROOT/'data/ramen-ratings.csv'); p.add_argument('--minimum',type=int,default=20); a=p.parse_args(); run(a.data,a.minimum)
