# Fiches ajoutées hors cours (rédigées avec l'IA, vérifiées avec des sources publiques).
# À lancer EN DERNIER : python3 ajouts.py data.json
# Partie N = « Petits mots faciles à confondre » ; numéros à partir de 111.
import json,sys,re

PART={'id':'CONF','letter':'≈','name':'Petits mots faciles à confondre','sub':'adverbes qui se ressemblent en français'}

M=lambda k:f'<mark class="sx">{k}</mark>'
H111=f'''
<p class="rule">또 et 다시 se traduisent tous les deux par « encore, de nouveau ». Mais l'idée n'est pas la même : <b>또</b> = ça se répète, une fois de plus · <b>다시</b> = on refait, on recommence.</p>
<div class="tbl"><table><tr><th></th><th>또</th><th>다시</th></tr>
<tr><td class="k">L'idée</td><td>Ça se <b>répète</b> : encore, une fois de plus</td><td>On <b>refait</b>, on <b>recommence</b> (le « re- » de refaire, relire, réessayer)</td></tr>
<tr><td class="k">Le ton</td><td>Souvent agacé ou surpris (« encore ! »). Aussi pour ce qui arrive tout seul : la pluie, un problème</td><td>Neutre, volontaire : on le fait exprès, pour corriger ou pour reprendre</td></tr>
<tr><td class="k">Autre sens</td><td>« en plus, d'autre » : 또 뭐가 필요해요?</td><td>« reprendre » ce qu'on avait arrêté, revenir comme avant</td></tr>
</table></div>
<h3>또 : encore, une fois de plus</h3>
<div class="ex"><div><span class="ko">{M("또")} 늦었어요!</span><span>Encore en retard !</span></div><div><span class="ko">비가 {M("또")} 와요.</span><span>Il pleut encore.</span></div><div><span class="ko">{M("또")} 만났네요!</span><span>Tiens, on se croise encore ! (par hasard)</span></div><div><span class="ko">{M("또")} 뭐가 필요해요?</span><span>De quoi d'autre as-tu besoin ?</span></div><div><span class="ko">{M("또")} 봐요!</span><span>À la prochaine ! (on se reverra)</span></div></div>
<h3>다시 : de nouveau, à nouveau, refaire, recommencer, corriger</h3>
<div class="ex"><div><span class="ko">{M("다시")} 말해 주세요.</span><span>Répétez, s'il vous plaît. (voir fiche 39)</span></div><div><span class="ko">{M("다시")} 해 보세요.</span><span>Refaites-le, essayez encore une fois.</span></div><div><span class="ko">{M("다시")} 써 주세요.</span><span>Réécrivez-le, s'il vous plaît. (pour corriger)</span></div><div><span class="ko">처음부터 {M("다시")} 시작해요.</span><span>On recommence depuis le début.</span></div><div><span class="ko">한국어를 {M("다시")} 배우고 싶어요.</span><span>Je veux reprendre le coréen. (après avoir arrêté)</span></div><div><span class="ko">{M("다시")} 만나요!</span><span>On se reverra ! / Au revoir, à une prochaine fois.</span></div></div>
<h3>La même phrase, deux nuances</h3>
<div class="tbl"><table><tr><th>Phrase</th><th>Ce qu'on entend</th></tr>
<tr><td class="k">그 책을 또 읽었어요</td><td>J'ai lu ce livre <b>encore une fois</b> (on insiste sur la répétition : une fois de plus)</td></tr>
<tr><td class="k">그 책을 다시 읽었어요</td><td>J'ai <b>relu</b> ce livre (je l'ai repris, neutre)</td></tr>
</table></div>
<h3>Formes à connaître</h3>
<div class="tbl"><table><tr><th>Forme</th><th>Sens</th><th>Exemple</th></tr>
<tr><td class="k">다시 한번</td><td>encore une fois, une fois de plus</td><td>다시 한번 말해 주세요 (redites-le encore une fois)</td></tr>
<tr><td class="k">다시는 + négation</td><td>plus jamais</td><td>다시는 안 늦을게요 (je ne serai plus jamais en retard)</td></tr>
<tr><td class="k">또다시</td><td>encore une fois (plus fort que 또 ou 다시 seuls)</td><td>또다시 실패했어요 (j'ai encore échoué, une fois de plus)</td></tr>
</table></div>
<p class="note">Astuce : en français, si tu peux dire « <b>encore !</b> » (ça recommence), pense <b>또</b>. Si tu peux mettre « <b>re-</b> » devant le verbe (refaire, réécrire, recommencer), pense <b>다시</b>.</p>
<p class="warn"><b>⚠ Ne pas confondre</b> 또 (mot seul, « encore ») avec 도 (collé au mot, « aussi » : 저도 = moi aussi, fiche 11) et avec 또는 (« ou », à l'écrit, fiche 21).</p>
<p class="note">📝 Fiche ajoutée avec l'IA, hors cours. Sources consultées : réponses de locuteurs natifs sur italki (différence 또 / 다시). À faire relire par un professeur.</p>
'''
# 27/12 : la fiche 111 « 또 · 다시 » a rejoint la grammaire (fiche 37, thème C) : la partie CONF n'a plus de fiche.
CARDS=[]
_ANCIENNE_111=[{'id':'tto-dasi','n':111,'ko':'또 · 다시','fr':'encore, de nouveau : répéter ou refaire ?','nat':['Adverbe'],'lv':['N1','N2'],'st':3,'part':'CONF','html':H111}]

d=json.load(open(sys.argv[1]))
if CARDS and not any(p['id']=='CONF' for p in d['parts']):
    i=next((k for k,p in enumerate(d['parts']) if p['letter']=='+'),len(d['parts']))
    d['parts'].insert(i,PART)
for c in CARDS:
    c['text']=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',c['html'])).strip()
    d['cards']=[x for x in d['cards'] if x['n']!=c['n']]+[c]
if not CARDS: d['parts']=[p for p in d['parts'] if p['id']!='CONF']; d['cards']=[x for x in d['cards'] if x['n']!=111]
json.dump(d,open(sys.argv[1],'w'),ensure_ascii=False)
print('ajouts :',[c['n'] for c in CARDS])
