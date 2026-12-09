import json
# Par niveau : 3 groupes de vocabulaire (noms, verbes, adjectifs/expressions) "français=réponse/synonyme",
# puis des phrases à trou "phrase (aide)|bonne|faux|faux|faux"
D = {}

D["anglais","deb"] = ["chien=dog; maison=house/home; livre=book; eau=water; pomme=apple; école=school; ami=friend; fenêtre=window",
"manger=to eat; boire=to drink; dormir=to sleep; courir=to run; lire=to read; écrire=to write",
"grand=big/large/tall; petit=small/little; chaud=hot/warm; froid=cold; heureux=happy/glad; rouge=red", """
I ___ a student. (verbe « être »)|am|is|are|be
She ___ to school every day. (go)|goes|go|going|gone
They ___ in London. (live, présent)|live|lives|living|to lives
___ you like coffee? (auxiliaire)|Do|Does|Are|Is
There ___ two cats in the garden. (il y a)|are|is|be|has
He has ___ apple. (un)|an|a|some|any
My birthday is ___ May. (en)|in|on|at|to
The meeting is ___ Monday. (jour)|on|in|at|by
This is my sister. ___ name is Emma. (son, à elle)|Her|His|Its|Their
I ___ TV right now. (watch, en ce moment)|am watching/'m watching|watch|watches|watched
One child, two ___. (pluriel)|children|childs|childrens|childes
Yesterday I ___ at home. (verbe « être » au passé)|was|were|am|been""".strip()]

D["anglais","int"] = ["réunion=meeting; salaire=salary/wage/wages; voisin=neighbour/neighbor; billet de train=train ticket; entreprise=company/firm/business; météo=weather forecast/weather; facture=bill/invoice; rendez-vous (médecin)=appointment",
"emprunter=to borrow; prêter=to lend; réussir=to succeed; échouer=to fail; améliorer=to improve; se plaindre=to complain",
"fatigué=tired; bruyant=noisy/loud; utile=useful; dangereux=dangerous/hazardous; bon marché=cheap/inexpensive; actuellement=currently/at present", """
I have ___ in Brussels since 2019. (live, participe passé)|lived|live|living|lives
If it rains, we ___ at home. (stay, futur)|will stay/'ll stay|stayed|would stay|had stayed
She is ___ than her brother. (tall, comparatif)|taller|more tall|tallest|the taller
I ___ my keys yesterday. (lose, prétérit)|lost|have lost|losed|loose
We have been waiting ___ two hours. (depuis, durée)|for|since|during|from
You ___ smoke here, it is forbidden. (interdiction)|mustn't/must not/can't/cannot|don't have to|needn't|might
I enjoy ___ in the sea. (swim)|swimming|to swim|swim|swam
The book ___ by Orwell. (write, passif passé)|was written|wrote|has wrote|is writing
How ___ money do you need? (combien, indénombrable)|much|many|lot|few
He asked me where I ___. (live, discours indirect)|lived|do live|am live|living
I'm looking forward to ___ you. (see)|seeing|see|saw|seen
She ___ when the phone rang. (cook, passé continu)|was cooking|cooked|has cooked|is cooking""".strip()]

D["anglais","exp"] = ["témoin=witness; échéance=deadline; seuil=threshold; pénurie=shortage/scarcity; atout=asset; aperçu=overview/insight/glimpse; gaspillage=waste/wastage; maquette (à l'échelle)=scale model/mock-up",
"reporter (à plus tard)=to postpone/to put off/to delay/to defer; entraver=to hinder/to hamper/to impede; atténuer=to mitigate/to alleviate; approuver (officiellement)=to endorse/to approve; renoncer à (un droit)=to waive/to relinquish; enquêter sur=to investigate/to look into",
"minutieux=thorough/meticulous; réticent=reluctant/unwilling; omniprésent=ubiquitous/omnipresent; fiable=reliable/dependable; désuet=obsolete/outdated; néanmoins=nevertheless/nonetheless", """
Had I known, I ___ differently. (act, conditionnel passé)|would have acted/would've acted|would act|had acted|will have acted
Hardly ___ arrived when it started to snow. (nous : auxiliaire + sujet)|had we|we had|have we|did we
I'd rather you ___ here. (not smoke)|didn't smoke/did not smoke|don't smoke|won't smoke|not smoking
She insisted that he ___ present. (be, subjonctif)|be|is|was being|will be
By next June, they ___ the bridge. (finish, futur antérieur)|will have finished/'ll have finished|will finish|are finishing|have finished
Not only ___ late, but he also forgot the files. (be, il)|was he|he was|did he be|he did
It's high time we ___. (leave)|left|leave|will leave|have leave
He denied ___ the money. (take)|taking|to take|take|to have take
___ the rain, the match went ahead. (malgré)|Despite|Although|However|Whereas
You ___ have told me! I'd have helped. (reproche)|should|must|would|can
No sooner had he sat down ___ the bell rang. (comparatif)|than|when|that|then
The report needs ___ before Friday. (check)|checking|check|to checking|checked""".strip()]

D["italien","deb"] = ["chien=il cane; maison=la casa; livre=il libro; eau=l'acqua; pain=il pane; école=la scuola; ami=l'amico; fenêtre=la finestra",
"manger=mangiare; boire=bere; dormir=dormire; parler=parlare; lire=leggere; écrire=scrivere",
"grand=grande; petit=piccolo; chaud=caldo; froid=freddo; merci=grazie; rouge=rosso", """
Io ___ Marco. (essere)|sono|sei|è|siamo
Tu ___ vent'anni. (avere)|hai|ha|ho|hanno
Noi ___ italiano. (parlare)|parliamo|parlate|parlano|parlo
___ ragazzo è simpatico. (article « le »)|Il|Lo|La|I
___ studente studia molto. (article « le »)|Lo|Il|La|Gli
Loro ___ a Roma. (abitare)|abitano|abitiamo|abita|abitate
Come ti ___? (chiamare)|chiami|chiama|chiamo|chiamate
La ragazza è ___. (italien, accord)|italiana|italiano|italiani|italiane
Un libro, due ___. (pluriel)|libri|libre|libros|libra
Lei ___ una pizza. (mangiare)|mangia|mangi|mangio|mangiano
Vado ___ Parigi. (à)|a|in|da|di
Abito ___ Italia. (en)|in|a|al|da""".strip()]

D["italien","int"] = ["petit-déjeuner=la colazione; gare=la stazione; travail=il lavoro; voisin=il vicino; entreprise=l'azienda/la ditta/l'impresa; facture=la bolletta/la fattura; voyage=il viaggio; météo (le temps)=il tempo",
"se réveiller=svegliarsi; choisir=scegliere; oublier=dimenticare/scordare; louer=affittare/noleggiare; essayer=provare/tentare; se souvenir=ricordarsi/ricordare",
"fatigué=stanco; bruyant=rumoroso; utile=utile; dangereux=pericoloso; cher (prix)=caro/costoso; peut-être=forse", """
Ieri ___ andato al cinema. (io, auxiliaire)|sono|ho|è|sto
Abbiamo ___ una lettera. (scrivere, participe passé)|scritto|scrivuto|scrivato|scritta
Da bambino ___ sempre al parco. (io, giocare, imparfait)|giocavo|ho giocato|giocherò|giocai
Domani ___ presto. (io, partire, futur)|partirò|partito|partivo|partirei
Mi ___ il cioccolato. (piacere, singulier)|piace|piaccio|piacciono|piaci
Mi ___ i gatti. (piacere, pluriel)|piacciono|piace|piacciamo|piacete
Vado ___ dottore. (chez le)|dal|al|nel|del
Hai il libro? Sì, ___ ho. (pronom « le »)|l'|gli|le|ne
Quante mele vuoi? ___ voglio tre. (en)|Ne|Ci|Le|Li
Mi sono ___ alle sette. (io = Luca, alzare)|alzato|alzata|alzati|alzare
Vorrei un bicchiere ___ acqua. (de, élidé)|d'|da|al|nel
Stiamo ___ la cena. (preparare, gérondif)|preparando|preparare|preparato|preparendo""".strip()]

D["italien","exp"] = ["échéance=la scadenza; enjeu=la posta in gioco; atout=il punto di forza/la risorsa; pénurie=la carenza/la scarsità; témoin=il testimone; gaspillage=lo spreco; défi=la sfida; grève=lo sciopero",
"reporter (à plus tard)=rinviare/rimandare/posticipare; entraver=ostacolare/intralciare; atténuer=attenuare/mitigare; embaucher=assumere; licencier=licenziare; atteindre (un but)=raggiungere",
"néanmoins=tuttavia/nondimeno/ciononostante; à condition que=a patto che/a condizione che/purché; minutieux=meticoloso/minuzioso; réticent=riluttante/restio; désuet=obsoleto/antiquato; dorénavant=d'ora in poi/d'ora in avanti", """
Penso che lui ___ ragione. (avere, subjonctif présent)|abbia|ha|avrà|avesse
Se ___ ricco, viaggerei. (io, essere, subjonctif imparfait)|fossi|sarei|ero|sia
Se avessi studiato, ___ superato l'esame. (tu, avere, conditionnel)|avresti|avessi|avrai|avevi
Benché ___ tardi, restiamo. (essere, subjonctif présent)|sia|è|sarà|fosse stato
Il ponte fu ___ nel 1900. (costruire, participe passé)|costruito|costrutto|costruendo|costruire
Te lo ___ detto mille volte! (io, avere)|ho|sono|ha|abbia
Non credevo che tu ___ venire. (potere, subjonctif imparfait)|potessi|potevi|possa|potresti
La città ___ cui sono nato è bella. (préposition)|in|che|di|a
Prima che tu ___, salutami. (partire, subjonctif)|parta|parti|partirai|partisti
Magari domani ___ libero! (io, essere, subjonctif imparfait)|fossi|sarò|sono|sarei
Dante ___ nel 1265. (nascere, passé simple)|nacque|nascette|nascé|nascì
Se ne ___ andati senza dire nulla. (loro, essere)|sono|hanno|è|avevano""".strip()]

D["espagnol","deb"] = ["chien=el perro; maison=la casa; livre=el libro; eau=el agua; pain=el pan; école=la escuela/el colegio; ami=el amigo; fenêtre=la ventana",
"manger=comer; boire=beber; dormir=dormir; parler=hablar; lire=leer; écrire=escribir",
"grand=grande; petit=pequeño; chaud=caliente/cálido; froid=frío; merci=gracias; rouge=rojo", """
Yo ___ estudiante. (ser)|soy|eres|es|estoy
Tú ___ veinte años. (tener)|tienes|tiene|tengo|tenéis
Nosotros ___ español. (hablar)|hablamos|habláis|hablan|hablo
Madrid ___ en España. (estar)|está|es|esta|hay
En la mesa ___ un libro. (il y a)|hay|está|es|ahí
Ellos ___ en Sevilla. (vivir)|viven|vivimos|vive|vivís
___ llamo Ana. (pronom, je)|Me|Te|Se|Mi
La chica es ___. (alto, accord)|alta|alto|altos|altas
Un papel, dos ___. (pluriel)|papeles|papels|papelos|papelas
Ella ___ una manzana. (comer)|come|comes|como|comen
Voy ___ cine. (à le)|al|a el|en|del
___ gusta el chocolate. (à moi)|Me|Mi|Yo|Mí""".strip()]

D["espagnol","int"] = ["petit-déjeuner=el desayuno; gare=la estación; travail=el trabajo; voisin=el vecino; entreprise=la empresa; facture=la factura; voyage=el viaje; chaussures=los zapatos",
"se réveiller=despertarse; choisir=elegir/escoger; oublier=olvidar; louer=alquilar/arrendar; essayer=intentar/probar/tratar; se souvenir=acordarse/recordar",
"fatigué=cansado; bruyant=ruidoso; utile=útil; dangereux=peligroso; cher (prix)=caro; peut-être=quizás/quizá/tal vez", """
Ayer ___ al cine. (yo, ir, passé simple)|fui|iba|voy|fue
Hoy he ___ una carta. (escribir, participe passé)|escrito|escribido|escriba|escrita
De niño ___ siempre en el parque. (yo, jugar, imparfait)|jugaba|jugando|juego|jugaré
Mañana ___ temprano. (yo, salir, futur)|saldré|salir|salí|saliré
Me ___ los gatos. (gustar)|gustan|gusta|gusto|gustas
Este regalo es ___ ti. (pour)|para|por|a|de
Gracias ___ tu ayuda. (pour, cause)|por|para|de|con
La sopa ___ fría. (estar)|está|es|hay|tiene
¿Tienes el libro? Sí, ___ tengo. (pronom « le »)|lo|le|la|les
Estoy ___ la cena. (preparar, gérondif)|preparando|preparado|preparar|preparandose
Quiero que ___ conmigo. (tú, venir, subjonctif)|vengas|vienes|vendrás|venir
___ que estudiar. (il faut)|Hay|Es|Está|Debe""".strip()]

D["espagnol","exp"] = ["échéance=el plazo/el vencimiento; enjeu=lo que está en juego/el reto; atout=la baza/la ventaja; pénurie=la escasez; témoin=el testigo; gaspillage=el despilfarro/el derroche; défi=el desafío/el reto; grève=la huelga",
"reporter (à plus tard)=aplazar/posponer/postergar; entraver=obstaculizar/entorpecer; atténuer=atenuar/mitigar/paliar; embaucher=contratar; licencier=despedir; atteindre (un but)=alcanzar/lograr",
"néanmoins=sin embargo/no obstante; à condition que=siempre que/a condición de que/con tal de que; minutieux=minucioso/meticuloso; réticent=reacio/reticente; désuet=obsoleto/anticuado; dorénavant=de ahora en adelante/en adelante", """
Si ___ rico, viajaría. (yo, ser, subjonctif imparfait)|fuera|sería|era|sea
Si hubiera estudiado, ___ aprobado. (yo, haber, conditionnel)|habría|he|habré|había de
Dudo que él ___ razón. (tener, subjonctif)|tenga|tiene|tendrá|tendría
Cuando ___ a casa, llámame. (tú, llegar)|llegues|llegas|llegarás|llegarías
Aunque ___ tarde, nos quedamos. (ser, indicatif présent, c'est un fait)|es|sea|fuera|será
El puente ___ construido en 1900. (ser, passé simple)|fue|siendo|estuvo|ha
No creía que tú ___ venir. (poder, subjonctif imparfait)|pudieras|podías|puedas|podrías
La ciudad ___ que nací es bonita. (préposition)|en|a|de|por
Ojalá ___ mañana. (llover, subjonctif présent)|llueva|llueve|lloverá|llovería
Me pidió que le ___. (yo, ayudar, subjonctif imparfait)|ayudara|ayude|ayudaba|ayudaría
Lleva dos horas ___. (esperar, gérondif)|esperando|esperado|a esperar|espera
Se ___ pisos. (vender)|venden|vendemos|vendéis|vendiendo""".strip()]

D["allemand","deb"] = ["chien=der Hund; maison=das Haus; livre=das Buch; eau=das Wasser; pain=das Brot; école=die Schule; ami=der Freund; fenêtre=das Fenster",
"manger=essen; boire=trinken; dormir=schlafen; parler=sprechen/reden; lire=lesen; écrire=schreiben",
"grand=groß; petit=klein; chaud=heiß/warm; froid=kalt; merci=danke; rouge=rot", """
Ich ___ Student. (sein)|bin|bist|ist|sind
Du ___ zwanzig Jahre alt. (sein)|bist|bin|ist|seid
Wir ___ Deutsch. (lernen)|lernen|lernt|lerne|lernst
Er ___ einen Hund. (haben)|hat|habt|habe|haben
___ Frau ist nett. (article « la »)|Die|Der|Das|Den
___ Kind spielt. (article « le », neutre)|Das|Der|Die|Dem
Wie ___ du? (heißen)|heißt|heiße|heißen|heißet
Sie (elle) ___ in Berlin. (wohnen)|wohnt|wohne|wohnst|wohnen
Ich komme ___ Belgien. (de)|aus|von|in|zu
Ein Buch, zwei ___. (pluriel)|Bücher|Buchs|Buchen|Büche
Ich habe ___ Auto. (pas de)|kein|nicht|keine|nein
___ kommst du? (d'où)|Woher|Wohin|Wo|Wer""".strip()]

D["allemand","int"] = ["petit-déjeuner=das Frühstück; gare=der Bahnhof; travail=die Arbeit; voisin=der Nachbar; entreprise=die Firma/das Unternehmen; facture=die Rechnung; voyage=die Reise; temps (météo)=das Wetter",
"se réveiller=aufwachen; choisir=wählen/auswählen; oublier=vergessen; louer=mieten/vermieten; essayer=versuchen/probieren; se souvenir=sich erinnern",
"fatigué=müde; bruyant=laut; utile=nützlich; dangereux=gefährlich; cher (prix)=teuer; peut-être=vielleicht", """
Gestern ___ ich ins Kino gegangen. (auxiliaire)|bin|habe|war|werde
Ich habe einen Brief ___. (schreiben, participe passé)|geschrieben|geschreibt|schrieben|geschrieb
Ich sehe ___ Mann. (article, accusatif)|den|der|dem|des
Ich helfe ___ Frau. (article, datif)|der|die|den|das
Das Buch liegt auf ___ Tisch. (article, datif)|dem|den|der|das
Ich bleibe zu Hause, weil ich krank ___. (sein)|bin|ist|sein|bist
Morgen ___ ich früh aufstehen. (obligation, müssen)|muss|musst|müsst|müssen
Er ist größer ___ ich. (que)|als|wie|dann|denn
Ich interessiere ___ für Musik. (pronom réfléchi)|mich|mir|sich|dich
Als Kind ___ ich oft im Park. (spielen, prétérit)|spielte|spiele|gespielt|spieltet
Ich fahre ___ dem Bus. (avec)|mit|bei|von|an
Der Zug ___ um acht Uhr an. (kommen)|kommt|kommst|kommen|komme""".strip()]

D["allemand","exp"] = ["échéance=die Frist; enjeu=das, was auf dem Spiel steht/der Einsatz; atout=der Trumpf/der Vorteil; pénurie=der Mangel/die Knappheit; témoin=der Zeuge; gaspillage=die Verschwendung; défi=die Herausforderung; grève=der Streik",
"reporter (à plus tard)=verschieben/vertagen/aufschieben; entraver=behindern; atténuer=lindern/mildern/abschwächen; embaucher=einstellen; licencier=entlassen/kündigen; atteindre (un but)=erreichen",
"néanmoins=dennoch/trotzdem/nichtsdestotrotz; à condition que=vorausgesetzt, dass/unter der Bedingung, dass; minutieux=gründlich/akribisch/sorgfältig; réticent=zögerlich/widerwillig; désuet=veraltet; dorénavant=von nun an/künftig/fortan", """
Wenn ich reich ___, würde ich reisen. (sein, subjonctif II)|wäre|war|sei|würde
Hätte ich gelernt, ___ ich bestanden. (haben, subjonctif II)|hätte|habe|hatte|würde
Er sagte, er ___ krank. (sein, discours indirect, subjonctif I)|sei|ist gewesen|bist|seie
Die Brücke ___ 1900 gebaut. (passif, prétérit)|wurde|war worden|würde|wird sein
___ des Regens gingen wir spazieren. (malgré)|Trotz|Wegen|Während|Obwohl
Der Mann, ___ Auto rot ist, wohnt hier. (relatif, génitif)|dessen|deren|dem|den
Je mehr ich lese, ___ mehr weiß ich. (corrélation)|desto/umso|als|so wie|dann
Ich warte ___ den Bus. (préposition)|auf|für|an|über
Er tat so, als ob er nichts ___. (wissen, subjonctif II)|wüsste|wisse nicht|weiß|gewusst
Das Problem muss sofort gelöst ___. (passif, infinitif)|werden|worden|sein worden|wird
Nachdem er gegessen ___, ging er. (auxiliaire)|hatte|hat|war|ist
Es kommt ___ an, was du willst. (en … de cela)|darauf|daran|davon|dafür""".strip()]

out = {}
for (lang, lvl), (n, v, a, gaps) in D.items():
    qs = []
    for kind, group in (("Nom", n), ("Verbe", v), ("Adjectif ou expression", a)):
        pairs = [x.strip().split("=") for x in group.split(";")]
        for fr, ans in pairs:
            al = ans.split("/")
            others = [p[1].split("/")[0] for p in pairs if p[0] != fr]
            qs.append(dict(t="Vocabulaire · " + kind.lower(), q=fr, a=al, d=others))
    for line in gaps.split("\n"):
        s, good, *bad = line.split("|")
        assert len(bad) == 3 and "___" in s and "(" in s and good.split("/")[0] not in bad, line
        qs.append(dict(t="Grammaire", q=s, a=good.split("/"), d=bad, g=1))
    assert 30 <= len(qs) <= 50
    for x in qs: assert len(set(x["d"]) - {x["a"][0]}) >= 3, x
    out.setdefault(lang, {})[lvl] = qs
json.dump(out, open("src/langs.json", "w"), ensure_ascii=False)
print({l: {k: len(v) for k, v in d.items()} for l, d in out.items()}, "total", sum(len(v) for d in out.values() for v in d.values()))
