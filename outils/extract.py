import re, json, sys
from bs4 import BeautifulSoup
G=open(sys.argv[1]).read(); L=open(sys.argv[2]).read()
def clean_html(h):
    h=re.sub(r'<span class="lv lv\w+">[^<]*</span>','',h)
    for a,b in [('Remarque de DD선생님 (07/11) · ','Remarque · '),(' · DD선생님 (07/11) · ',' · '),(' (DD선생님, 07/11)',''),(' · DD선생님 07/11',''),('DD선생님, 07/11',''),(' (Note 4 )','')]:
        h=h.replace(a,b)
    h=re.sub(r' ?\((?:Notes? \d[^)]*|Leçon[^)]*|숙제 \d|Note 5)\)','',h)
    h=re.sub(r' ?(?:\(|· )?숙제 4\)?','',h)
    h=re.sub(r'\s*<span class="?add"?>ajout</span>[^<]*','',h)
    h=re.sub(r' ?\(ajout[^)]*\)','',h)
    h=re.sub(r' ?\(Notes? [^)]*\)','',h)
    h=re.sub(r'Notes? \d[ ,et\d]*: ?','',h)
    h=re.sub(r' ?· ?DD선생님 ?\(?[\d/]*\)?','',h)
    h=re.sub(r' — 숙제 \d','',h)
    h=h.replace(' et la fiche « Memo - neunde »','').replace(' — ajout','')
    h=h.replace('tes cours','les cours').replace('ton calepin','un carnet')
    return h
gs=BeautifulSoup(G,'html.parser')
parts=[]; cur=None; cards=[]
wrap=gs.find('div',class_='wrap')
for el in wrap.find_all(recursive=False):
    if el.name=='div' and 'part' in el.get('class',[]):
        sp=el.find_all('span',recursive=False)
        name=sp[1].contents[0].strip(); sub=sp[1].small.get_text() if sp[1].small else ''
        cur={'id':el['id'],'letter':sp[0].get_text(),'name':name,'sub':sub}; parts.append(cur)
    elif el.name=='section' and cur and el.get('id','').startswith('g'):
        head=el.find('div',class_='head')
        num=head.find(class_='num').get_text()
        ko=head.find(class_='ko').get_text(); fr=head.find(class_='fr').get_text()
        meta=head.find(class_='meta')
        nat=[x.get_text() for x in meta.find_all(class_='nat')]
        lv=[x.get_text() for x in meta.find_all(class_='lv')]
        st=meta.find(class_='st').get_text().count('★')
        head.decompose()
        body=clean_html(el.decode_contents())
        txt=BeautifulSoup(body,'html.parser').get_text(' ',strip=True)
        # traps for quiz
        traps=[li.get_text(' ',strip=True) for t in el.find_all(class_='trap') for li in t.find_all('li')]
        cards.append({'id':el['id'],'n':int(num),'ko':ko,'fr':fr,'nat':nat,'lv':lv,'st':st,'part':cur['letter'],'html':body,'text':txt[:4000]})
conj=wrap.find('div',id='conj').find_next_sibling('section')
conj_html=clean_html(conj.decode_contents())
nature=clean_html(gs.find('section',id='nature').decode_contents())
nature=re.sub(r'<p class="note">Chaque fiche.*?</p>','',nature,flags=re.S)
ls=BeautifulSoup(L,'html.parser')
words=[]
def rows(sec,cat,theme=None):
    sub=None
    for el in sec.find_all(['h4','tr']):
        if el.name=='h4': sub=el.contents[0].strip(); continue
        if 'ini' in el.get('class',[]): continue
        fr=el.find('td',class_='fr'); k=el.find('td',class_='k')
        if not fr or not k: continue
        for s in fr.find_all('span',class_='star'): s.decompose()
        lv=[x.get_text() for x in el.find_all(class_='lv') if x.get_text() in ('N1','N2','N3')]
        words.append({'ko':k.get_text(' ',strip=True),'fr':fr.get_text(' ',strip=True),'cat':cat,'th':theme or cat,'sub':sub or '','lv':lv})
rows(ls.find('section',class_='verbs'),'Verbe')
rows(ls.find('section',class_='adjs'),'Adjectif')
for sec in ls.find_all('section',class_='theme'):
    t=sec.h3.contents[0].strip()
    rows(sec,'Adverbe' if sec['id']=='t-adv' else 'Vocabulaire',t)
xf=ls.find('section',class_='xform')
for n in xf.find_all('span',class_='lv'): n.decompose()
xform=xf.decode_contents()
xform=re.sub(r'<p class="note">Sources :.*?</p>','',xform,flags=re.S).replace(' · détails dans ta grammaire','').replace('viennent de tes fiches de grammaire','viennent des fiches de grammaire')
FIX={5: [("Consonne → 을 · voyelle → 를. Ce que l'on mange, voit, achète…", "Consonne → 을 · voyelle → 를. Elle marque ce que l'on lit, boit, étudie, regarde… (le « quoi ? » de l'action)."), ('<p class="warn"><b>⚠ Particularité</b> Jamais avec 있다 / 없다 / 이다 : 시간을 없어요 ✗. À l\'oral, on l\'omet souvent : 밥 먹었어요? (tu as mangé ?)</p>', '<p class="note">Dernier exemple : 보는 것 (« le fait de regarder ») est un verbe transformé en nom. Il se comporte comme un nom, donc il prend aussi 을 : 보는 것을 좋아해요. Voir fiche 68.</p>\n<p class="warn"><b>⚠ Particularité</b> Jamais 을 / 를 avec 있다 / 없다 / 이다 : 시간을 없어요 ✗ → 시간이 없어요 ou 시간은 없어요 ✓. À l\'oral, on omet souvent la particule : 밥 먹었어요? (tu as mangé ?). Version complète, à l\'écrit : 밥을 먹었어요?</p>')]}
for c in cards:
    for a,b in FIX.get(c['n'],[]):
        c['html']=c['html'].replace(a,b)
out={'parts':parts,'cards':cards,'conj':conj_html,'nature':nature,'xform':xform,'words':words}
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
from collections import Counter
print(len(parts),len(cards),len(words),Counter(w['cat'] for w in words),Counter(w['th'] for w in words))

# ---- Partie M : mécanique des mots (fiches 77-80) ----
import copy
xs=BeautifulSoup(xform,'html.parser')
chunks={}; key='intro'; buf=[]
for el in xs.contents:
    if getattr(el,'name',None)=='h3':
        chunks[key]=''.join(str(x) for x in buf); key=el.get_text(' ',strip=True); buf=[]
    else: buf.append(el)
chunks[key]=''.join(str(x) for x in buf)
def k(s): return next(v for kk,v in chunks.items() if kk.startswith(s))
def fichelinks(h): return re.sub(r'<td class="n">([\d ·]+)</td>',lambda m:'<td class="n">'+' · '.join('fiche '+n for n in re.findall(r'\d+',m.group(1)))+'</td>',h)
intro=chunks['intro'].replace('class="rl"','class="rule"')
nat_body=re.sub(r'<div class="head">.*?</div>','',nature,count=1,flags=re.S)
newpart={'id':'M','letter':'M','name':'Mécanique des mots','sub':'reconnaître et transformer'}
parts.insert(len(parts)-1,newpart)  # avant la conjugaison (+)
mk=lambda n,i,ko,fr,nat,lv,st,h:{'id':i,'n':n,'ko':ko,'fr':fr,'nat':nat,'lv':lv,'st':st,'part':'M','html':h,'text':BeautifulSoup(h,'html.parser').get_text(' ',strip=True)[:4000]}
new=[
 mk(77,'gnature','Particule · terminaison · construction','comment reconnaître une syntaxe',['Règle'],['N1','N2'],3,nat_body),
 mk(78,'gxform','Transformer un verbe ou un adjectif','décrire un nom · en faire un nom · poser le contexte',['Règle'],['N1','N2'],3,
    intro+'<h3>Le grand tableau</h3>'+fichelinks(k('Le grand tableau'))+'<h3>Le moyen de s\'en souvenir</h3>'+k('Le moyen')),
 mk(79,'gginoun','Les noms en -기','le verbe devient un nom d\'activité (lire → la lecture)',['Terminaison'],['N2'],2,k('Les noms en -기')+'<p class="note">Voir aussi la fiche 69 (-기 + adjectif, -기 시작하다), la fiche 49 (-기 전에) et la fiche 42 (-기 때문이에요).</p>'),
 mk(80,'gxexc','Transformer : les exceptions','있다 / 없다, radical en ㄹ, irréguliers ㅂ et ㅎ, 싶다',['Règle'],['N1','N2'],3,k('Les exceptions')+'<p class="note">Détail des irréguliers : onglet Conjugaison. Adjectif + 은/ㄴ : fiche 65.</p>'),
]
cards.extend(new)
out={'parts':parts,'cards':cards,'conj':conj_html,'words':words}
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
print('cards',len(cards),[ (c['n'],c['ko']) for c in new], list(chunks))
