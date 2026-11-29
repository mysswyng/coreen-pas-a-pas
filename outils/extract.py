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
FIX={5: [("Consonne → 을 · voyelle → 를. Ce que l'on mange, voit, achète…", "Consonne → 을 · voyelle → 를. Elle marque ce que l'on lit, boit, étudie, regarde… (le « quoi ? » de l'action)."), ('<p class="warn"><b>⚠ Particularité</b> Jamais avec 있다 / 없다 / 이다 : 시간을 없어요 ✗. À l\'oral, on l\'omet souvent : 밥 먹었어요? (tu as mangé ?)</p>', '<p class="note">Dernier exemple : 보는 것 (« le fait de regarder ») est un verbe transformé en nom. Il se comporte comme un nom, donc il prend aussi 을 : 보는 것을 좋아해요. Voir fiche 68.</p>\n<p class="warn"><b>⚠ Particularité</b> Jamais 을 / 를 avec 있다 / 없다 / 이다 : 시간을 없어요 ✗ → 시간이 없어요 ou 시간은 없어요 ✓. À l\'oral, on omet souvent la particule : 밥 먹었어요? (tu as mangé ?). Version complète, à l\'écrit : 밥을 먹었어요?</p>'), ("Elle marque ce que l'on lit, boit, étudie, regarde… (le « quoi ? » de l'action).", "Elle marque ce que l'on lit, boit, étudie, regarde… (le « quoi ? » de l'action), ainsi que le trajet ou le lieu parcouru / quitté avec certains verbes de mouvement."), ('<p class="note">Dernier exemple : 보는 것', '<p class="note">Exemple 4 : 보는 것'), ('<p class="warn"><b>⚠ Particularité</b> Jamais 을 / 를', '<h3>Avec un verbe de mouvement : le trajet ou le lieu quitté</h3>\n<div class="ex"><div><span class="ko">공원<mark class="sx">을</mark> 걸어요.</span><span>Je marche dans le parc. (lieu parcouru)</span></div><div><span class="ko">길<mark class="sx">을</mark> 건너요.</span><span>Je traverse la rue. (lieu traversé)</span></div><div><span class="ko">집<mark class="sx">을</mark> 나서요.</span><span>Je sors de la maison. (point de départ quitté)</span></div></div>\n<p class="warn"><b>⚠ Particularité</b> Jamais 을 / 를')], 3: [('<p class="rule">Consonne → 이 · voyelle → 가. Désigne qui fait l\'action ou ce qui existe.</p>', '<p class="rule">Consonne → 이 · voyelle → 가. Désigne qui fait l\'action ou ce qui existe.</p>\n<div class="tbl"><table><tr><th>Quand l\'utiliser</th><th>Exemple</th></tr><tr><td class="k">Qui fait l\'action</td><td>비가 와요 (il pleut)</td></tr><tr><td class="k">Une information nouvelle</td><td>창문이 열려 있어요 (tiens, la fenêtre est ouverte)</td></tr><tr><td class="k">Mise en avant : « c\'est … qui »</td><td>제가 했어요 (c\'est moi qui l\'ai fait)</td></tr><tr><td class="k">Avec un adjectif (verbe d\'état)</td><td>친구가 재미있어요 (mon ami est drôle)</td></tr></table></div>'), ("<span>Qui l'a fait ? — C'est Jisu.</span></div></div>", '<span>Qui l\'a fait ? — C\'est Jisu.</span></div><div><span class="ko">누<mark class="sx">가</mark> 했어요? — 제<mark class="sx">가</mark> 했어요.</span><span>Qui l\'a fait ? — C\'est moi qui l\'ai fait.</span></div></div>'), (' 누구 + 가 → 누가. 저 + 가 → 제가, 나 + 가 → 내가.</p>', '</p>\n<div class="tbl"><table><tr><th>Contraction</th><th>Quand</th></tr><tr><td class="k">누구 + 가 → 누가</td><td>qui ? (sujet)</td></tr><tr><td class="k">저 + 가 → 제가</td><td>je, moi (poli, humble)</td></tr><tr><td class="k">나 + 가 → 내가</td><td>je, moi (familier, entre amis)</td></tr></table></div>\n<p class="note">Petite nuance : avec 좋다, 싫다, 되다, 아니다, on met 이/가 là où le français mettrait parfois un COD. 한국어가 좋아요 = le coréen me plaît (j\'aime le coréen) · 학생이 아니에요 = je ne suis pas étudiante · 선생님이 되고 싶어요 = je veux devenir professeur.</p>')], 6: [('<tr><td class="k">Destination (가다, 오다)</td><td>파리에 가요</td><td>Je vais à Paris</td></tr><tr><td class="k">Présence (있다, 없다)</td><td>카페에 있어요</td><td>Je suis au café</td></tr>', '<tr><td class="k">Destination (가다, 오다, 도착하다, 타다)</td><td>파리에 가요 · 공항에 도착했어요 · 버스에 타요</td><td>Je vais à Paris · Je suis arrivée à l\'aéroport · Je monte dans le bus</td></tr><tr><td class="k">Lieu statique · existence (있다, 없다, 살다, 앉다, 서다)</td><td>카페에 있어요 · 서울에 살아요 · 의자에 앉아요</td><td>Je suis au café · J\'habite à Séoul · Je m\'assois sur la chaise</td></tr>'), ('<tr><td class="k">Prix / unité</td><td>한 개에 천 원</td><td>1 000 wons pièce</td></tr></table></div>', '<tr><td class="k">Prix / unité</td><td>한 개에 천 원</td><td>1 000 wons pièce</td></tr><tr><td class="k">But · cause</td><td>건강에 좋아요 · 소리에 깼어요</td><td>C\'est bon pour la santé · Le bruit m\'a réveillée</td></tr></table></div>\n<p class="note">Pour poser la question : <b>어디에</b> (où ?) · <b>몇 시에</b> (à quelle heure ?) · <b>언제</b> (quand ?), sans 에, comme 오늘 et 어제.</p>')], 7: [('<tr><td class="k">Point de départ (de… à)</td><td>집에서 회사까지</td><td>De la maison au bureau</td></tr></table></div>', '<tr><td class="k">Point de départ (de… à)</td><td>집에서 회사까지</td><td>De la maison au bureau</td></tr><tr><td class="k">Avec certains verbes (내리다, 출발하다)</td><td>버스에서 내려요 · 서울에서 출발해요</td><td>Je descends du bus · Je pars de Séoul</td></tr></table></div>\n<p class="note">Pour poser la question : <b>어디에서</b> (où ? d\'où ?) · 어디에서 왔어요? (d\'où viens-tu ?) · 어디에서 만나요? (on se voit où ?)</p>')], 8: [('<p class="rule">도 = « aussi, également ». Il se colle au mot qu\'il inclut.</p>', '<p class="rule">도 = « aussi, également ». Il se colle au mot qu\'il inclut.</p>\n<div class="tbl"><table><tr><th>Sens</th><th>Exemple</th></tr><tr><td class="k">aussi, également</td><td>저도 가요 (moi aussi, j\'y vais)</td></tr><tr><td class="k">non plus (avec une négation)</td><td>저도 안 가요 (moi non plus, je n\'y vais pas)</td></tr><tr><td class="k">même</td><td>한 번도 안 가 봤어요 (je n\'y suis même pas allée une fois)</td></tr><tr><td class="k">à la fois, les deux : A도 B도</td><td>커피도 차도 좋아해요 (j\'aime le café et le thé, les deux)</td></tr></table></div>'), ("<td>시간이 있어요 → 돈<b>도</b> 있어요 <i>(j'ai aussi de l'argent)</i></td>", "<td>돈<b>이</b> → 돈<b>도</b> : 시간이 있어요. 돈<b>도</b> 있어요. <i>(J'ai du temps. J'ai aussi de l'argent.)</i></td>"), ("<td>저는 → 저<b>도</b> 가요 <i>(moi aussi, j'y vais)</i></td>", "<td>저<b>는</b> → 저<b>도</b> : 저<b>도</b> 가요. <i>(Moi aussi, j'y vais.)</i></td>"), ('<td>커피를 마셔요 → 차<b>도</b> 마셔요 <i>(je bois aussi du thé)</i></td>', '<td>차<b>를</b> → 차<b>도</b> : 커피를 마셔요. 차<b>도</b> 마셔요. <i>(Je bois du café. Je bois aussi du thé.)</i></td>'), ('<td>프랑스<b>에도</b> 있어요 <i>(il y en a aussi en France)</i></td>', '<td>프랑스<b>에</b> → 프랑스<b>에도</b> : 프랑스<b>에도</b> 있어요. <i>(Il y en a aussi en France.)</i></td>'), ('\n<p class="note">Avec une négation, 도 = « non plus » : 저도 안 가요 = moi non plus, je n\'y vais pas.</p>', '')], 11: [("<span>J'ai vécu en Corée de 2010 à 2012, trois ans.</span></div></div>", '<span>J\'ai vécu en Corée de 2010 à 2012, trois ans.</span></div><div><span class="ko">서울<mark class="sx">에서</mark> 부산<mark class="sx">까지</mark> 세 시간 걸려요.</span><span>De Séoul à Busan, ça prend trois heures. (début dans l\'espace → 에서)</span></div></div>')], 12: [('<tr><td class="k">Matériau</td><td>나무로 만들었어요</td><td>fait en bois</td></tr><tr><td class="k">Choix (commande)</td><td>따뜻한 걸로 주세요</td><td>je prendrai du chaud, s\'il vous plaît</td></tr></table></div>', '<tr><td class="k">Matériau</td><td>나무로 만들었어요</td><td>fait en bois</td></tr><tr><td class="k">Cause, raison</td><td>감기로 학교에 못 갔어요</td><td>je n\'ai pas pu aller à l\'école à cause d\'un rhume</td></tr><tr><td class="k">Transformation (en)</td><td>이 건물이 카페로 바뀌었어요</td><td>ce bâtiment est devenu un café</td></tr><tr><td class="k">Choix, sélection</td><td>따뜻한 걸로 주세요 · 큰 걸로 바꿔 주세요</td><td>je prendrai du chaud · échangez-le contre un grand, s\'il vous plaît</td></tr></table></div>\n<p class="note">Verbes souvent utilisés avec (으)로 : <b>만들다</b> (fabriquer en…) · <b>바꾸다</b> (changer contre…) · <b>바뀌다</b> (se changer en…) · <b>가다 / 오다</b> (aller / venir vers…).</p>')], 14: [('<div class="tbl"><table><tr><th>Forme</th><th>Verbe</th><th>Exemple</th></tr><tr><td class="k">N만</td><td>positif</td><td>만 원만 빌려 주세요 <i>(prête-moi juste 10 000 wons)</i></td></tr>', '<div class="cols2" style="margin-top:4px"><div class="use"><h3>만 = « juste, seulement »</h3><p class="ex2">Avec n\'importe quel verbe. Neutre : on limite, sans se plaindre.</p><table><tr><td>만 원<b>만</b> 빌려 주세요</td><td>Prête-moi <b>juste</b> 10 000 wons. / Prête-moi <b>seulement</b> 10 000 wons.</td></tr><tr><td>두 걸음<b>만</b> 걸으세요</td><td>Fais juste deux pas.</td></tr></table></div>\n<div class="use alt"><h3>밖에 = « ne… que »</h3><p class="ex2">Toujours avec une négation. On insiste : c\'est peu, pas assez.</p><table><tr><td>만 원<b>밖에</b> 없어요</td><td>Je <b>n\'ai que</b> 10 000 wons (c\'est peu).</td></tr><tr><td>10분<b>밖에</b> 안 걸려요</td><td>Ça <b>ne</b> prend <b>que</b> 10 minutes.</td></tr></table></div></div>\n<p class="note">Même somme, nuance différente : 만 원<b>만</b> 빌려 주세요 (je demande peu, poliment) · 만 원<b>밖에</b> 없어요 (je n\'ai pas plus, je le regrette).</p>\n<h3>Les formes avec 밖에</h3>\n<div class="tbl"><table><tr><th>Forme</th><th>Verbe</th><th>Exemple</th></tr>')], 15: [('<div class="ex"><div><span class="ko">한국 음식이 프랑스 음식<mark class="sx">보다</mark> 매워요.', '<div class="tbl"><table><tr><th></th><th>보다 = « que »</th><th>처럼 = « comme »</th></tr><tr><td class="k">Sert à</td><td>comparer : montrer une <b>différence</b> (plus… que, moins… que)</td><td>dire que c\'est <b>pareil</b>, de la même façon</td></tr><tr><td class="k">Exemple</td><td>프랑스 음식<b>보다</b> 매워요 (plus épicé que la cuisine française)</td><td>한국 사람<b>처럼</b> 살고 싶어요 (vivre comme une Coréenne)</td></tr><tr><td class="k">Avec 더 (plus)</td><td>souvent : 저 가방보다 <b>더</b> 예뻐요</td><td>jamais</td></tr></table></div>\n<div class="ex"><div><span class="ko">한국 음식이 프랑스 음식<mark class="sx">보다</mark> 매워요.')], 16: [('<div class="tbl"><table><tr><th>Sens</th><th>Forme</th><th>Exemple</th></tr><tr><td class="k">être</td>', '<p class="rule" style="font-size:1.15em">⭐ 이다 se conjugue comme un verbe. Il se colle au nom et prend toutes les terminaisons : 이에요 · 이었어요 · 인데 · 이라서 · 이고 · 이지만 · 이면…</p>\n<div class="tbl"><table><tr><th>Sens</th><th>Forme</th><th>Exemple</th></tr><tr><td class="k">être</td>')], 20: [('<div class="tbl"><table><tr><th>Élément</th><th>Normal → respect</th></tr><tr><td class="k">Verbe + (으)시</td>', '<p class="rule">Quand on parle d\'une personne à respecter (parent, professeur, personne âgée), 3 choses changent : ① on ajoute <b>시</b> au verbe · ② certains verbes changent <b>complètement</b> · ③ quelques noms et particules changent.</p>\n<h3>② Les verbes qui changent complètement (à apprendre par cœur)</h3>\n<div class="tbl"><table><tr><th>Normal</th><th>Respect</th><th>Sens</th></tr><tr><td class="k">먹다 · 마시다</td><td class="k">드시다</td><td>manger · boire</td></tr><tr><td class="k">자다</td><td class="k">주무시다</td><td>dormir</td></tr><tr><td class="k">있다</td><td class="k">계시다</td><td>être là (une personne)</td></tr><tr><td class="k">말하다</td><td class="k">말씀하시다</td><td>parler</td></tr><tr><td class="k">아프다</td><td class="k">편찮으시다</td><td>être malade</td></tr><tr><td class="k">주다</td><td class="k">드리다</td><td>donner (à une personne respectée)</td></tr></table></div>\n<h3>Tout le détail</h3>\n<div class="tbl"><table><tr><th>Élément</th><th>Normal → respect</th></tr><tr><td class="k">① Verbe + (으)시</td>'), ('<tr><td class="k">Verbes spéciaux</td><td>자다 → 주무시다 (dormir) · 먹다 → 드시다 (manger) · 있다 → 계시다 (être là) · 말하다 → 말씀하시다 (parler) · 아프다 → 편찮으시다 (être malade)</td></tr>', ''), ('<tr><td class="k">Donner / à qqn</td>', '<tr><td class="k">③ Donner / à qqn</td>'), ('<tr><td class="k">Sujet</td>', '<tr><td class="k">③ Sujet</td>'), ('<tr><td class="k">Noms</td>', '<tr><td class="k">③ Noms</td>')], 36: [('<tr><td class="k">그래서</td><td>donc, c\'est pourquoi</td>', '<tr><td class="k">그래서</td><td>donc, c\'est pourquoi (cause → conséquence)</td>'), ('<tr><td class="k">하지만</td><td>mais</td>', '<tr><td class="k">하지만</td><td>mais, cependant (vraie opposition)</td>'), ('<tr><td class="k">그런데</td><td>mais, or, au fait</td>', '<tr><td class="k">그런데</td><td>mais, or, au fait, cependant</td>'), ('<tr><td class="k">왜냐하면</td><td>parce que</td><td>-기 때문이에요</td></tr>', '<tr><td class="k">왜냐하면</td><td>parce que, car (la phrase finit par -기 때문이에요)</td><td>-기 때문이에요</td></tr><tr><td class="k">그러니까</td><td>puisque, comme, alors (raison → conseil)</td><td>-(으)니까</td></tr>'), ('<tr><td class="k">그러면 / 그럼</td><td>alors, dans ce cas</td>', '<tr><td class="k">그러면 / 그럼</td><td>alors, dans ce cas, si c\'est comme ça</td>'), ('<tr><td class="k">아니면</td><td>ou alors</td>', '<tr><td class="k">아니면</td><td>ou bien, ou alors (alternative)</td>'), ('<th>Forme collée au verbe</th>', '<th>Forme collée au verbe (contraction)</th>'), ('<span>Je me suis levée tard. Mais je ne suis quand même pas en retard.</span></div></div>', '<span>Je me suis levée tard. Mais je ne suis quand même pas en retard.</span></div><div><span class="ko">한국어는 어려워요. <mark class="sx">하지만</mark> 재미있어요.</span><span>Le coréen est difficile. Mais c\'est intéressant.</span></div><div><span class="ko">비가 와요. <mark class="sx">그러니까</mark> 우산을 가져가세요.</span><span>Il pleut. Alors prends un parapluie. (= 비가 오니까 우산을 가져가세요)</span></div></div>')]}
FIXFR={9: ('particule de possession (de)', "particule de possession et d'appartenance (de)")}
for c in cards:
    for a,b in FIX.get(c['n'],[]):
        c['html']=c['html'].replace(a,b)
    if c['n'] in FIXFR and c['fr']==FIXFR[c['n']][0]: c['fr']=FIXFR[c['n']][1]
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
