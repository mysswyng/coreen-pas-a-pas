# Corrections validées avec Gaëtane (journal des révisions).
# À lancer APRÈS extract.py et highlight.py : python3 corrections.py data.json
# Chaque correction remplace un texte exact ; si le texte a changé dans la fiche source, elle est signalée.
import json,re,sys
# Numéros = nouvelle numérotation du 08/12/2026 (ordre d'apprentissage)
FIX={8: [("Batchim → 을 · sans batchim → 를. Ce que l'on mange, voit, achète…", "Batchim → 을 · sans batchim → 를. Elle marque ce que l'on lit, boit, étudie, regarde… (le « quoi ? » de l'action), ainsi que le trajet ou le lieu parcouru / quitté avec certains verbes de mouvement."), ('<p class="warn"><b>⚠ Particularité</b> Jamais avec 있다 / 없다 / 이다 (ni 아니다)', '<p class="note">Exemple 4 : 보는 것 (« le fait de regarder ») est un verbe transformé en nom. Il se comporte comme un nom, donc il prend aussi 을 : 보는 것을 좋아해요. Voir fiche 65.</p>\n<h3>Avec un verbe de mouvement : le trajet ou le lieu quitté</h3>\n<div class="ex"><div><span class="ko">공원<mark class="sx">을</mark> 걸어요.</span><span>Je marche dans le parc. (lieu parcouru)</span></div><div><span class="ko">길<mark class="sx">을</mark> 건너요.</span><span>Je traverse la rue. (lieu traversé)</span></div><div><span class="ko">집<mark class="sx">을</mark> 나서요.</span><span>Je sors de la maison. (point de départ quitté)</span></div></div>\n<p class="warn"><b>⚠ Particularité</b> Jamais avec 있다 / 없다 / 이다 (ni 아니다)')], 6: [('<p class="rule">Batchim → 이 · sans batchim → 가. Désigne qui fait l\'action ou ce qui existe.</p>', '<p class="rule">Batchim → 이 · sans batchim → 가. Désigne qui fait l\'action ou ce qui existe.</p>\n<div class="tbl"><table><tr><th>Quand l\'utiliser</th><th>Exemple</th></tr><tr><td class="k">Qui fait l\'action</td><td>비가 와요 (il pleut)</td></tr><tr><td class="k">Une information nouvelle</td><td>창문이 열려 있어요 (tiens, la fenêtre est ouverte)</td></tr><tr><td class="k">Mise en avant : « c\'est … qui »</td><td>제가 했어요 (c\'est moi qui l\'ai fait)</td></tr><tr><td class="k">Avec un adjectif (verbe d\'état)</td><td>친구가 재미있어요 (mon ami est drôle)</td></tr></table></div>'), ("<span>Qui l'a fait ? — C'est Jisu.</span></div></div>", '<span>Qui l\'a fait ? — C\'est Jisu.</span></div><div><span class="ko">누<mark class="sx">가</mark> 했어요? — 제<mark class="sx">가</mark> 했어요.</span><span>Qui l\'a fait ? — C\'est moi qui l\'ai fait.</span></div></div>'), (' 누구 + 가 → 누가. 저 + 가 → 제가, 나 + 가 → 내가.</p>', '</p>\n<div class="tbl"><table><tr><th>Contraction</th><th>Quand</th></tr><tr><td class="k">누구 + 가 → 누가</td><td>qui ? (sujet)</td></tr><tr><td class="k">저 + 가 → 제가</td><td>je, moi (poli, humble)</td></tr><tr><td class="k">나 + 가 → 내가</td><td>je, moi (familier, entre amis)</td></tr></table></div>\n<p class="note">Petite nuance : avec 좋다, 싫다, 되다, 아니다, on met 이/가 là où le français mettrait parfois un COD. 한국어가 좋아요 = le coréen me plaît (j\'aime le coréen) · 학생이 아니에요 = je ne suis pas étudiante · 선생님이 되고 싶어요 = je veux devenir professeur.</p>')], 9: [('<tr><td class="k">Destination (가다, 오다)</td><td>파리에 가요</td><td>Je vais à Paris</td></tr><tr><td class="k">Présence (있다, 없다)</td><td>카페에 있어요</td><td>Je suis au café</td></tr>', '<tr><td class="k">Destination (가다, 오다, 도착하다, 타다)</td><td>파리에 가요 · 공항에 도착했어요 · 버스에 타요</td><td>Je vais à Paris · Je suis arrivée à l\'aéroport · Je monte dans le bus</td></tr><tr><td class="k">Lieu statique · existence (있다, 없다, 살다, 앉다, 서다)</td><td>카페에 있어요 · 서울에 살아요 · 의자에 앉아요</td><td>Je suis au café · J\'habite à Séoul · Je m\'assois sur la chaise</td></tr>'), ('<tr><td class="k">Prix / unité</td><td>한 개에 천 원</td><td>1 000 wons pièce</td></tr></table></div>', '<tr><td class="k">Prix / unité</td><td>한 개에 천 원</td><td>1 000 wons pièce</td></tr><tr><td class="k">But · cause</td><td>건강에 좋아요 · 소리에 깼어요</td><td>C\'est bon pour la santé · Le bruit m\'a réveillée</td></tr></table></div>\n<p class="note">Pour poser la question : <b>어디에</b> (où ?) · <b>몇 시에</b> (à quelle heure ?) · <b>언제</b> (quand ?), sans 에, comme 오늘 et 어제.</p>')], 10: [('<tr><td class="k">Point de départ (de… à)</td><td>집에서 회사까지</td><td>De la maison au bureau</td></tr></table></div>', '<tr><td class="k">Point de départ (de… à)</td><td>집에서 회사까지</td><td>De la maison au bureau</td></tr><tr><td class="k">Avec certains verbes (내리다, 출발하다)</td><td>버스에서 내려요 · 서울에서 출발해요</td><td>Je descends du bus · Je pars de Séoul</td></tr></table></div>\n<p class="note">Pour poser la question : <b>어디에서</b> (où ? d\'où ?) · 어디에서 왔어요? (d\'où viens-tu ?) · 어디에서 만나요? (on se voit où ?)</p>')], 11: [('<p class="rule">도 = « aussi, également ». Il se colle au mot qu\'il inclut.</p>', '<p class="rule">도 = « aussi, également ». Il se colle au mot qu\'il inclut.</p>\n<div class="tbl"><table><tr><th>Sens</th><th>Exemple</th></tr><tr><td class="k">aussi, également</td><td>저도 가요 (moi aussi, j\'y vais)</td></tr><tr><td class="k">non plus (avec une négation)</td><td>저도 안 가요 (moi non plus, je n\'y vais pas)</td></tr><tr><td class="k">même</td><td>한 번도 안 가 봤어요 (je n\'y suis même pas allée une fois)</td></tr><tr><td class="k">à la fois, les deux : A도 B도</td><td>커피도 차도 좋아해요 (j\'aime le café et le thé, les deux)</td></tr></table></div>'), ("<td>시간이 있어요 → 돈<b>도</b> 있어요 <i>(j'ai aussi de l'argent)</i></td>", "<td>돈<b>이</b> → 돈<b>도</b> : 시간이 있어요. 돈<b>도</b> 있어요. <i>(J'ai du temps. J'ai aussi de l'argent.)</i></td>"), ("<td>저는 → 저<b>도</b> 가요 <i>(moi aussi, j'y vais)</i></td>", "<td>저<b>는</b> → 저<b>도</b> : 저<b>도</b> 가요. <i>(Moi aussi, j'y vais.)</i></td>"), ('<td>커피를 마셔요 → 차<b>도</b> 마셔요 <i>(je bois aussi du thé)</i></td>', '<td>차<b>를</b> → 차<b>도</b> : 커피를 마셔요. 차<b>도</b> 마셔요. <i>(Je bois du café. Je bois aussi du thé.)</i></td>'), ('<td>프랑스<b>에도</b> 있어요 <i>(il y en a aussi en France)</i></td>', '<td>프랑스<b>에</b> → 프랑스<b>에도</b> : 프랑스<b>에도</b> 있어요. <i>(Il y en a aussi en France.)</i></td>'), ('\n<p class="note">Avec une négation, 도 = « non plus » : 저도 안 가요 = moi non plus, je n\'y vais pas.</p>', '')], 15: [("<span>J'ai vécu en Corée de 2010 à 2012, trois ans.</span></div></div>", '<span>J\'ai vécu en Corée de 2010 à 2012, trois ans.</span></div><div><span class="ko">서울<mark class="sx">에서</mark> 부산<mark class="sx">까지</mark> 세 시간 걸려요.</span><span>De Séoul à Busan, ça prend trois heures. (début dans l\'espace → 에서)</span></div></div>')], 16: [('<tr><td class="k">Matériau</td><td>나무로 만들었어요</td><td>fait en bois</td></tr><tr><td class="k">Choix (commande)</td><td>따뜻한 걸로 주세요</td><td>je prendrai du chaud, s\'il vous plaît</td></tr></table></div>', '<tr><td class="k">Matériau</td><td>나무로 만들었어요</td><td>fait en bois</td></tr><tr><td class="k">Cause, raison</td><td>감기로 학교에 못 갔어요</td><td>je n\'ai pas pu aller à l\'école à cause d\'un rhume</td></tr><tr><td class="k">Transformation (en)</td><td>이 건물이 카페로 바뀌었어요</td><td>ce bâtiment est devenu un café</td></tr><tr><td class="k">Choix, sélection</td><td>따뜻한 걸로 주세요 · 큰 걸로 바꿔 주세요</td><td>je prendrai du chaud · échangez-le contre un grand, s\'il vous plaît</td></tr></table></div>\n<p class="note">Verbes souvent utilisés avec (으)로 : <b>만들다</b> (fabriquer en…) · <b>바꾸다</b> (changer contre…) · <b>바뀌다</b> (se changer en…) · <b>가다 / 오다</b> (aller / venir vers…).</p>')], 17: [('<div class="tbl"><table><tr><th>Forme</th><th>Verbe</th><th>Exemple</th></tr><tr><td class="k">N만</td><td>positif</td><td>만 원만 빌려 주세요 <i>(prête-moi juste 10 000 wons)</i></td></tr>', '<div class="cols2" style="margin-top:4px"><div class="use"><h3>만 = « juste, seulement »</h3><p class="ex2">Avec n\'importe quel verbe. Neutre : on limite, sans se plaindre.</p><table><tr><td>만 원<b>만</b> 빌려 주세요</td><td>Prête-moi <b>juste</b> 10 000 wons. / Prête-moi <b>seulement</b> 10 000 wons.</td></tr><tr><td>두 걸음<b>만</b> 걸으세요</td><td>Fais juste deux pas.</td></tr></table></div>\n<div class="use alt"><h3>밖에 = « ne… que »</h3><p class="ex2">Toujours avec une négation. On insiste : c\'est peu, pas assez.</p><table><tr><td>만 원<b>밖에</b> 없어요</td><td>Je <b>n\'ai que</b> 10 000 wons (c\'est peu).</td></tr><tr><td>10분<b>밖에</b> 안 걸려요</td><td>Ça <b>ne</b> prend <b>que</b> 10 minutes.</td></tr></table></div></div>\n<p class="note">Même somme, nuance différente : 만 원<b>만</b> 빌려 주세요 (je demande peu, poliment) · 만 원<b>밖에</b> 없어요 (je n\'ai pas plus, je le regrette).</p>\n<h3>Les formes avec 밖에</h3>\n<div class="tbl"><table><tr><th>Forme</th><th>Verbe</th><th>Exemple</th></tr>')], 3: [('<div class="tbl"><table><tr><th>Sens</th><th>Forme</th><th>Exemple</th></tr><tr><td class="k">être</td>', '<p class="rule" style="font-size:1.15em">⭐ 이다 se conjugue comme un verbe. Il se colle au nom et prend toutes les terminaisons : 이에요 · 이었어요 · 인데 · 이라서 · 이고 · 이지만 · 이면…</p>\n<div class="tbl"><table><tr><th>Sens</th><th>Forme</th><th>Exemple</th></tr><tr><td class="k">être</td>')], 20: [('<div class="tbl"><table><tr><th>Élément</th><th>Normal → respect</th></tr><tr><td class="k">Verbe + (으)시</td>', '<p class="rule">Quand on parle d\'une personne à respecter (parent, professeur, personne âgée), 3 choses changent : ① on ajoute <b>시</b> au verbe · ② certains verbes changent <b>complètement</b> · ③ quelques noms et particules changent.</p>\n<h3>② Les verbes qui changent complètement (à apprendre par cœur)</h3>\n<div class="tbl"><table><tr><th>Normal</th><th>Respect</th><th>Sens</th></tr><tr><td class="k">먹다 · 마시다</td><td class="k">드시다</td><td>manger · boire</td></tr><tr><td class="k">자다</td><td class="k">주무시다</td><td>dormir</td></tr><tr><td class="k">있다</td><td class="k">계시다</td><td>être là (une personne)</td></tr><tr><td class="k">말하다</td><td class="k">말씀하시다</td><td>parler</td></tr><tr><td class="k">아프다</td><td class="k">편찮으시다</td><td>être malade</td></tr><tr><td class="k">주다</td><td class="k">드리다</td><td>donner (à une personne respectée)</td></tr></table></div>\n<h3>Tout le détail</h3>\n<div class="tbl"><table><tr><th>Élément</th><th>Normal → respect</th></tr><tr><td class="k">① Verbe + (으)시</td>'), ('<tr><td class="k">Verbes spéciaux</td><td>자다 → 주무시다 (dormir) · 먹다 → 드시다 (manger) · 있다 → 계시다 (être là) · 말하다 → 말씀하시다 (parler) · 아프다 → 편찮으시다 (être malade)</td></tr>', ''), ('<tr><td class="k">Donner / à qqn</td>', '<tr><td class="k">③ Donner / à qqn</td>'), ('<tr><td class="k">Sujet</td>', '<tr><td class="k">③ Sujet</td>'), ('<tr><td class="k">Noms</td>', '<tr><td class="k">③ Noms</td>')], 21: [('<tr><td class="k">하지만</td><td>mais</td>', '<tr><td class="k">하지만</td><td>mais, cependant (vraie opposition)</td>'), ('<th>Forme collée au verbe</th>', '<th>Forme collée au verbe (contraction)</th>'), ('<span>Je me suis levée tard. Mais je ne suis quand même pas en retard.</span></div></div>', '<span>Je me suis levée tard. Mais je ne suis quand même pas en retard.</span></div><div><span class="ko">한국어는 어려워요. <mark class="sx">하지만</mark> 재미있어요.</span><span>Le coréen est difficile. Mais c\'est intéressant.</span></div><div><span class="ko">비가 와요. <mark class="sx">그러니까</mark> 우산을 가져가세요.</span><span>Il pleut. Alors prends un parapluie. (= 비가 오니까 우산을 가져가세요)</span></div></div>'), ('<tr><td class="k">그러면 / 그럼</td>', '<tr><td class="k">그러니까</td><td>puisque, comme, alors (raison → conseil)</td><td>그렇다 + -(으)니까</td><td>-(으)니까</td><td>-았/었으니까 : 비가 왔으니까 (comme il a plu)</td></tr><tr><td class="k">그러면 / 그럼</td>')]}
FIXFR={14: ('particule de possession (de)', "particule de possession et d'appartenance (de)")}
# Lexique : corrections validées (ko : (ancien fr, nouveau fr))
LEXFIX={'양념':("assaisonnement, marinade, sauce","assaisonnement préparé, marinade, sauce (양념 치킨)"),'조미료':("condiments","condiments, exhausteur de goût (화학 조미료)")}
d=json.load(open(sys.argv[1]))
for w in d.get('words',[]):
    if w['ko'] in LEXFIX:
        if w['fr']==LEXFIX[w['ko']][0]: w['fr']=LEXFIX[w['ko']][1]
        elif w['fr']!=LEXFIX[w['ko']][1]: print('lexique non corrigé :',w['ko'],w['fr'])
ko=[]
for c in d['cards']:
    for a,b in FIX.get(c['n'],[]):
        if not b:  # suppression : on retire l'élément, même s'il a un petit ajout à la fin
            m=re.search(re.escape(a[:-len(a.rsplit('<',1)[1])-1])+r'.*?'+re.escape('<'+a.rsplit('<',1)[1]),c['html'],re.S) if a in c['html'] or True else None
            if a in c['html']: c['html']=c['html'].replace(a,'',1)
            elif m and len(m.group(0))<len(a)+200: c['html']=c['html'].replace(m.group(0),'',1)
        elif b in c['html']: pass
        elif a in c['html']: c['html']=c['html'].replace(a,b,1)
        else: ko.append((c['n'],a[:60]))
    if c['n'] in FIXFR and c['fr']==FIXFR[c['n']][0]: c['fr']=FIXFR[c['n']][1]
# Lexique : chaque sens écrit en entier (demande du 07/12) + formes de recherche
SKIP={'suffire','beaucoup','peu'}
KEEP=re.compile(r"^(être|avoir|faire|ne |n'|se |s'|il |c'est|aller|venir|rester|devenir|sembler)")
def _split(t):
    out,dep,cur=[],0,''
    for ch in t:
        if ch in '([':dep+=1
        if ch in ')]':dep-=1
        if dep==0 and ch==',': out.append(cur);cur=''
        else: cur+=ch
    out.append(cur);return out
def lexnorm(fr):
    if not fr.startswith('être '): return fr
    i=fr.find(':');head,tail=(fr,'') if i<0 else (fr[:i],fr[i:])
    ps=_split(head)
    for k in range(1,len(ps)):
        sp=ps[k];lead=sp[:len(sp)-len(sp.lstrip())];trail=sp[len(sp.rstrip()):];core=sp.strip()
        if core and not KEEP.match(core) and not re.search(r"\((se|s')\)",core) and core.split()[0] not in SKIP: ps[k]=lead+'être '+core+trail
    return ','.join(ps)+tail
def alias(fr):
    al=[]
    for m in re.finditer(r"([a-zàâçéèêëîïôûùüÿœ]+) \((se|s')\)((?: [a-zàéè']+){0,2})",fr):
        v,pr,rest=m.groups();al.append(('se '+v if pr=='se' else "s'"+v)+rest)
    return ' · '.join(al)
LEXCHG=[]
for w in d.get('words',[]):
    nf=lexnorm(w['fr'])
    if nf!=w['fr']: LEXCHG.append((w['ko'],w['fr'],nf)); w['fr']=nf
    a=alias(w['fr'])
    if a: w['alt']=a
    elif 'alt' in w: del w['alt']
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False)
print('corrections non appliquées :',ko)
if '-v' in sys.argv:
    for x in LEXCHG: print('LEX',x[0],'|',x[1],'→',x[2])

# Prénom du professeur remplacé dans tous les exemples (demande du 08/12)
NOMS={'대영':'민준','Daeyoung':'Minjun','Dae-young':'Minjun'}
def _noms(t):
    for a,b in NOMS.items(): t=t.replace(a,b)
    return t
for c in d['cards']:
    for k in ('html','text','ko','fr'):
        if isinstance(c.get(k),str): c[k]=_noms(c[k])
for w in d.get('words',[]):
    for k in ('ko','fr','alt'):
        if isinstance(w.get(k),str): w[k]=_noms(w[k])
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False)
