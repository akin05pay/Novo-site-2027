"""Build bilingual public articles. Only files in editorial/posts are published."""
from pathlib import Path
from html import escape as e
from datetime import date
import re,json,os
os.chdir(Path(__file__).resolve().parents[1])
base='https://www.akin.fund'
posts=[]
for f in Path('editorial/posts').glob('*.txt'):
    header,pt,en=re.split(r'^\[(?:pt|en)\]$',f.read_text(),flags=re.M)
    meta,*refs=header.strip().splitlines()
    day,kind,order=meta.split('|')
    date.fromisoformat(day)
    post=dict(day=day,kind=kind,order=int(order),refs=[r.split('|',1) for r in refs])
    assert refs and all(u.startswith('https://') for u,n in post['refs'])
    for lang,part in [('pt',pt),('en',en)]:
        slug,title,desc,*body=part.strip().splitlines()
        assert re.fullmatch('[a-z0-9-]+',slug) and body and title and desc
        post[lang]=dict(slug=slug,title=title,desc=desc,body=body)
    posts.append(post)
posts.sort(key=lambda p:(p['day'],p['order']),reverse=True)
urls=[]
def path(lang,p=None):
    if lang=="x-default":lang="en"
    return '/blog/'+('pt/' if lang=='pt' else '')+(p[lang]['slug']+'.html' if p else '')
def publish(url,data):
    file=Path(url[1:]+('index.html' if url.endswith('/') else ''))
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(data)
for lang,other in [('en','pt'),('pt','en')]:
    def t(a,b):return a if lang=='en' else b
    kinds=dict(guide=t('Guide','Guia'),analysis=t('Analysis','Análise'),news=t('News','Notícia'))
    home='/'+lang+'.html'
    origin=Path(t('index.html','pt.html'))
    s=origin.read_text()
    blog=path(lang)
    feed=blog+'feed.xml'
    def stamp(p):
        return f'<small>{kinds[p["kind"]]} · <time datetime="{p["day"]}">{t(p["day"],date.fromisoformat(p["day"]).strftime("%d/%m/%Y"))}</time></small>'
    def card(p):
        a=p[lang]
        return f'<a class="story" data-kind="{p["kind"]}" href="{path(lang,p)}">{stamp(p)}<h3>{e(a["title"])}</h3><p>{e(a["desc"])}</p><b>{t("Read article","Ler artigo")} →</b></a>'
    landing=f"""<!--journal--><section id="insights"><div class="row"><h2>AKIN Insights</h2><a class="btn" href="{blog}">{t('Visit the blog','Ver o blog')} →</a></div><div class="stories">{''.join(map(card,posts[:3]))}</div></section><!--/journal-->"""
    if '<!--journal-->' in s:
        s=s[:s.index('<!--journal-->')]+landing+s[s.index('<!--/journal-->')+len('<!--/journal-->'):]
    else:
        s=s.replace('<section id="imprensa">',landing+'\n<section id="imprensa">')
        s=s.replace('<a href="#imprensa">','<a href="'+blog+'">Blog</a><a href="#imprensa">',1)
        s=s.replace('</title>',f'</title><link rel="alternate" type="application/rss+xml" href="{feed}" title="AKIN Insights"><link rel="stylesheet" href="/journal.css">',1)
    origin.write_text(s)
    consent=re.search('<aside hidden id="consent".*?</aside>',s).group().replace('href="#privacy"',f'href="{home}#privacy"')
    script=s[s.index('const pref='):s.index('let seed=')]
    script=re.sub(r"^.*(?:#lang|#privacy).*$",'',script,flags=re.M)
    for p in [None]+posts:
        url=path(lang,p)
        assert url not in urls
        urls.append(url)
        title=p[lang]['title'] if p else t('Agricultural markets, data and news','Mercados agrícolas, dados e notícias')
        desc=p[lang]['desc'] if p else t('Guides, analysis and company news from AKIN on physical commodity markets, prices and risk.','Guias, análises e notícias da AKIN sobre o mercado físico de commodities, preços e risco.')
        org={'@type':'Organization','name':'AKIN','url':base}
        schema={'@context':'https://schema.org','@type':'CollectionPage','name':title,'description':desc,'url':base+url,'publisher':org,'inLanguage':lang}
        if p:
            schema.update({'@type':'NewsArticle' if p['kind']=='news' else 'BlogPosting','headline':title,'datePublished':p['day'],'author':org,'mainEntityOfPage':base+url,'image':base+'/campo.jpg'})
            body=''
            for line in p[lang]['body']:
                if line.startswith('## '):body+='<h2>'+e(line[3:])+'</h2>'
                elif line.startswith('> '):body+='<figure>'+e(line[2:]).replace(' | ','<br>')+'</figure>'
                elif line:body+='<p>'+e(line)+'</p>'
            links=''
            for u,n in p['refs']:
                if lang=='en' and u.startswith(base):
                    u=u.replace('pt.html','en.html')
                    n='AKIN · '+('Methodology' if '#dados' in u else 'Governance')
                links+=f'<a href="{e(u)}">{e(n)} ↗</a> '
            content=f"""<article><a href="{blog}">← AKIN Insights</a><div class="byline">{stamp(p)} · {t('By','Por')} AKIN</div><h1>{e(title)}</h1><p class="lead">{e(desc)}</p>{body}<aside><h2>{t('Sources and further reading','Fontes e leitura complementar')}</h2>{links}</aside><a href="{home}#contact">{t('Discuss this topic with AKIN','Converse com a AKIN sobre o tema')} →</a></article>
            <h2>{t('Keep reading','Continue lendo')}</h2><div class="stories">{''.join(card(q) for q in [z for z in posts if z!=p][:3])}</div>"""
        else:
            opts=''.join(f'<option value="{k}">{v}</option>' for k,v in kinds.items())
            content=f"""<div class="cover"><small>{t('Editorial desk','Publicações')}</small><h1>AKIN Insights</h1><p>{desc}</p></div>
            <div class="filters"><input type="search" aria-label="{t('Search','Buscar')}" placeholder="{t('Search publications','Buscar publicações')}"><select aria-label="{t('Category','Categoria')}"><option value="">{t('All categories','Todas as categorias')}</option>{opts}</select><a href="{feed}">RSS</a></div>
            <div class="stories">{''.join(map(card,posts))}</div><p id="empty" role="status" hidden>{t('No results. Try a different term or category.','Nenhum resultado. Tente outro termo ou categoria.')}</p>"""
        alts=''.join(f'<link rel="alternate" hreflang="{l}" href="{base+path(l,p)}">' for l in ['en','pt','x-default'])
        publish(url,f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | AKIN Insights</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{base+url}">{alts}
<meta property="og:title" content="{e(title)}"><meta property="og:type" content="{'article' if p else 'website'}"><meta property="og:url" content="{base+url}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{base}/campo.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" href="{feed}" title="AKIN Insights"><link rel="stylesheet" href="/journal.css"><link rel="icon" href="/akin.jpg">
<script type="application/ld+json">{json.dumps(schema).replace('<',r'\u003c')}</script></head><body class="journal">
<nav><a href="{home}"><img src="/akin.jpg" alt="AKIN"></a><a href="{blog}">Insights</a><a href="{home}#akin">{t('Index','Índice')}</a><a href="{home}#contact">{t('Contact','Contato')}</a><a hreflang="{other}" href="{path(other,p)}">{other.upper()}</a></nav>
<main>{content}</main><footer>AKIN S.A.　<a href="{home}#privacy">{t('Privacy','Privacidade')}</a>　<button data-settings>Cookies</button></footer>{consent}
<script>const $=s=>document.querySelector(s)
{script}
</script><script src="/journal.js"></script></body></html>""")
    items=''.join(f'<item><title>{e(p[lang]["title"])}</title><description>{e(p[lang]["desc"])}</description><link>{base+path(lang,p)}</link><guid>{base+path(lang,p)}</guid></item>' for p in posts)
    publish(feed,f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>AKIN Insights</title><link>{base+blog}</link><language>{lang}</language><description>{e(desc if not posts else "AKIN Insights")}</description>{items}</channel></rss>')
publish('/sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+u+'</loc></url>' for u in ['/en.html','/pt.html']+urls)+'</urlset>')
publish('/robots.txt','User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
