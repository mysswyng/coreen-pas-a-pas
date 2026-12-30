import re, json, sys
from bs4 import BeautifulSoup
G=open(sys.argv[1]).read(); L=open(sys.argv[2]).read()
# 27/12 : la grammaire marque en rouge ce qui n'est pas encore recopié : on retire ces marques pour l'appli
G=re.sub(r'\s*<span class="nwb">[^<]*</span>','',G)
G=re.sub(r'<span id="nwleg">.*?</span>','',G,flags=re.S)
G=re.sub(r'<style id="nwstyle">.*?</style>','',G,flags=re.S)
G=re.sub(r'class="([^"]*)"',lambda m:'class="'+' '.join(x for x in m.group(1).split() if x not in ('nw','nwcard'))+'"',G)
G=G.replace(' class=""','')
def clean_html(h):
    h=re.sub(r'<span class="lv lv\w+">[^<]*</span>','',h)
    for a,b in [('Remarque de DD선생님 (07/11) · ','Remarque du professeur · '),(' · DD선생님 (07/11) · ',' · '),(' (DD선생님, 07/11)',''),(' · DD선생님 07/11',''),('DD선생님, 07/11',''),(' (Note 4 )','')]:
        h=h.replace(a,b)
    h=re.sub(r' ?\((?:Notes? \d[^)]*|Leçon[^)]*|숙제 \d|Note 5)\)','',h)
    h=re.sub(r' ?(?:\(|· )?숙제 4\)?','',h)
    h=re.sub(r'\s*<span class="?add"?>ajout</span>[^<]*','',h)
    h=re.sub(r' ?\(ajout[^)]*\)','',h)
    h=re.sub(r' ?\(Notes? [^)]*\)','',h)
    h=re.sub(r' ?\((?:NOTE|Note) \d[^)]*\)','',h)
    h=re.sub(r'Notes? \d[ ,et\d]*: ?','',h)
    h=re.sub(r' ?· ?DD선생님 ?\(?[\d/]*\)?','',h)
    h=re.sub(r' — 숙제 \d','',h)
    h=h.replace(' et la fiche « Memo - neunde »','').replace(' — ajout','')
    # 30/12 : nouvelles mentions personnelles (calepin, Niveau 3, dates de vérification, notes de travail)
    h=h.replace("Dans l'ordre de ton calepin : ","Dans l'ordre : ").replace(' (les verbes de ton calepin)','').replace('Les verbes viennent de ton calepin. ','')
    h=h.replace('Pas vu en cours : à connaître pour le reconnaître.','À connaître pour le reconnaître.')
    h=h.replace('Sources : Leçon 5 · Note 95 (Niveau 3) · vérifié aussi sur','Vérifié sur').replace('Sources : Note 95 (Niveau 3) · ','Sources : ')
    h=re.sub(r'Vérifié le \d+/\d+ ','Vérifié ',h)
    h=re.sub(r'La note 9 donne la <b>structure</b>.*?Vocabulaire de la note : ','Vocabulaire : ',h,flags=re.S)
    h=h.replace('la remarque de DD선생님 (fiche','la remarque du professeur (fiche')
    h=re.sub(r'<p[^>]*>\s*Retirées le \d+/\d+ .*?</p>','',h,flags=re.S)
    h=h.replace('tes cours','les cours').replace('ton calepin','un carnet')
    # 22/12 : mentions personnelles (cahier, cours daté, devoir, prénom du prof)
    h=re.sub(r' ?\(cahier(?: : « [^»]*»)?\)','',h)
    h=re.sub(r' ?\((?:devoir|Devoir) \d+\)','',h)
    h=h.replace('<h3>Leçon 4 et devoir 9</h3>','<h3>Autres exemples</h3>').replace('<h3>Cours du 18/12</h3>','<h3>Exemples du cours</h3>')
    h=re.sub(r'📌 Cours du \d+/\d+ · ','📌 À retenir · ',h)
    h=re.sub(r'Cours du \d+/\d+ · ','',h)
    h=h.replace('de DD선생님 (fiche 32)','du professeur (fiche 32)').replace(', dans ta note 9','').replace('DD a dit','Minjun a dit')
    h=h.replace('⚠ À vérifier avec ton professeur : ','⚠ ')
    h=h.replace('📌 Ton cahier · ','📌 À retenir · ').replace(', et ce que retient ton cahier','')
    h=h.replace('Exemples (devoir 9)','Exemples').replace(', Leçon 4)',')').replace(', Note 8)',')')
    # 27/12 : nouvelles mentions personnelles (cahier, leçon, dates de cours, questions)
    for a,b in [(' · ta fiche mémo « 걸로 (choisir, commander) »',''),(' (ta question du 26/12)',''),('Ta leçon 5 bis écrit 거로 : ','On écrit aussi 거로 : '),
                (' (cours du 21/12)',''),("(c'est la forme que DD utilise)","(c'est la forme du cours)"),(', et celle de ton cours',''),
                ("<b>La leçon 4 l'associe aussi à</b>","<b>On l'associe aussi à</b>"),(" (la leçon 4 le cite avec -(으)니까). Tu l'as déjà vu fiche"," (on le trouve aussi avec -(으)니까). Déjà vu fiche"),
                ('<b>Vérifié le 25/12 sur des sites coréens</b>','<b>Vérifié sur des sites coréens</b>'),(' (ton cahier)',''),('🔗 Lien : Leçons 6 et 7 du Niveau 1 · ','🔗 Lien : '),
                (' (cahier, corrigé : 어렸을 때)',''),('📌 Ton cahier note « (고 없어요) ». ⚠ <b>Vérifié</b> : ','⚠ '),('Le schéma du cours (18/12)','Le schéma du cours'),
                (' · Devoir 7)',')'),(', Leçon 3)',')'),(' et mémo 는 것)',')'),
                ('La note 9 donne la <b>structure</b> sans écrire les verbes : ceux du tableau sont ceux de cette fiche. Vérifie-les avec ton cours. Vocabulaire de la note : ','Vocabulaire : ')]:
        h=h.replace(a,b)
    return h
gs=BeautifulSoup(G,'html.parser')
parts=[]; cur=None; cards=[]
wrap=gs.find('div',class_='wrap')
for el in wrap.find_all(recursive=False):
    if el.name=='div' and 'part' in el.get('class',[]):
        sp=el.find_all('span',recursive=False)
        name=sp[1].contents[0].strip(); sub=sp[1].small.get_text() if sp[1].small else ''; sub=re.sub(r' ?\((?:Leçon|Note)[^)]*\)','',sub)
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
out={'parts':parts,'cards':cards,'conj':conj_html,'nature':nature,'xform':xform,'words':words}
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
from collections import Counter
print(len(parts),len(cards),len(words),Counter(w['cat'] for w in words),Counter(w['th'] for w in words))

# ---- Partie M : mécanique des mots (fiches 101-104, hors numérotation du cours) ----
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
# 28/12 : le tableau du lexique garde d'anciens numéros → numéros des fiches actuelles (décrire un nom 75 · 77, 는 것 78, -기 80, 는데 30)
XN={'65 · 66':'75 · 77','66':'77','68':'78','69':'80','39':'30'}
def fixn(h): return re.sub(r'<td class="n">([\d ·]+)</td>',lambda m:'<td class="n">'+XN.get(m.group(1).strip(),m.group(1))+'</td>',h)
intro=chunks['intro'].replace('class="rl"','class="rule"')
nat_body=re.sub(r'<div class="head">.*?</div>','',nature,count=1,flags=re.S)
newpart={'id':'MEC','letter':'⚙','name':'Mécanique des mots','sub':'reconnaître et transformer'}
parts.insert(len(parts)-1,newpart)  # avant la conjugaison (+)
mk=lambda n,i,ko,fr,nat,lv,st,h:{'id':i,'n':n,'ko':ko,'fr':fr,'nat':nat,'lv':lv,'st':st,'part':'MEC','html':h,'text':BeautifulSoup(h,'html.parser').get_text(' ',strip=True)[:4000]}
new=[
 mk(101,'gnature','Particule · terminaison · construction','comment reconnaître une syntaxe',['Règle'],['N1','N2'],3,nat_body),
 mk(102,'gxform','Transformer un verbe ou un adjectif','décrire un nom · en faire un nom · poser le contexte',['Règle'],['N1','N2'],3,
    intro+'<h3>Le grand tableau</h3>'+fichelinks(fixn(k('Le grand tableau')))+'<h3>Le moyen de s\'en souvenir</h3>'+k('Le moyen')),
 mk(103,'gginoun','Les noms en -기','le verbe devient un nom d\'activité (lire → la lecture)',['Terminaison'],['N2'],2,k('Les noms en -기')+'<p class="note">Voir aussi la fiche 80 (-기 + adjectif, -기 시작하다), la fiche 66 (-기 전에) et la fiche 31 (-기 때문이에요).</p>'),
 mk(104,'gxexc','Transformer : les exceptions','있다 / 없다, radical en ㄹ, irréguliers ㅂ et ㅎ, 싶다',['Règle'],['N1','N2'],3,k('Les exceptions')+'<p class="note">Détail des irréguliers : onglet Conjugaison. Adjectif + 은/ㄴ : fiche 75.</p>'),
]
cards.extend(new)
out={'parts':parts,'cards':cards,'conj':conj_html,'words':words}
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
print('cards',len(cards),[ (c['n'],c['ko']) for c in new], list(chunks))
