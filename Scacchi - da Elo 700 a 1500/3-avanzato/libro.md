---
titolo: Scacchi, da Elo 700 a 1500
sottotitolo: Giocare con un piano (da 1200 a 1500)
livello: Livello avanzato
data: dicembre 2026
lingua: it
---

# Come usare questo libro

Questo libro si rivolge a chi gioca intorno a 1200, calcola combinazioni di due o tre mosse, conosce gli schemi di matto, ha un repertorio essenziale e sa trattare i finali di pedoni. A questo punto molte partite arrivano in equilibrio al mediogioco. Le vince chi capisce che cosa la posizione richiede e usa bene il tempo.

Al termine saprai:

1. valutare una posizione con criteri espliciti;
2. formulare un piano coerente con la struttura di pedoni;
3. calcolare varianti di 3-5 mosse includendo le risorse avversarie;
4. giustificare quando attaccare il re e quando giocare sull'altra ala;
5. applicare le posizioni di Lucena e di Philidor;
6. diagnosticare i tuoi errori ricorrenti e progettare l'allenamento;
7. usare bene il tempo in partita.

**Come si studia.** Davanti ai diagrammi scrivi la tua valutazione e il tuo piano prima di leggere. Nelle posizioni strategiche può esistere più di una buona risposta: conta la qualità delle ragioni. Il libro richiede 12-15 ore.

**Ripasso mirato.** Candidate prima del calcolo; scacchi, catture, minacce a ogni passo; in vantaggio si cambiano i pezzi; nei finali di pedoni contano case chiave e opposizione.

# 1. Valutare la posizione

In questo capitolo impari a dire chi sta meglio e perché.

## Perché ci interessa

Senza una valutazione non esiste un piano. Il materiale è il primo criterio, ma a materiale pari una posizione può essere facile per un giocatore e sgradevole per l'altro.

## I cinque criteri

| Criterio | Domande |
|---|---|
| Sicurezza del re | Quanti difensori ha? Ci sono linee aperte verso di lui? |
| Materiale | Chi ha di più? La coppia degli alfieri? |
| Attività dei pezzi | Quante case controllano? Qual è il pezzo peggiore? |
| Struttura di pedoni | Ci sono pedoni deboli o passati? |
| Case deboli e spazio | Esistono case che non si possono più difendere con un pedone? |

L'ordine non è casuale: un re esposto può rendere irrilevante tutto il resto.

## Il metodo

1. Percorri i cinque criteri, uno per volta, per entrambi.
2. Indica **lo squilibrio più importante**.
3. Riassumi in una frase: "Il Bianco sta un po' meglio perché ha più spazio e il pezzo nero in c8 è passivo".
4. Da quella frase ricava il piano.

## Esempio svolto

![Il Bianco ha un pedone isolato in d4.](diagrammi/b9b5259ad2.svg)

*Tocca al Bianco. Il Bianco ha un pedone isolato in d4.*

- **Re:** entrambi arroccati, senza punti deboli evidenti.
- **Materiale:** pari.
- **Attività:** il Bianco ha linee aperte per gli alfieri e la torre in e1; l'alfiere nero di c8 è ancora chiuso.
- **Pedoni:** d4 è isolato, quindi può diventare un bersaglio.
- **Case:** il Bianco controlla e5; il Nero ha d5 davanti al pedone isolato.

**Sintesi.** Il Bianco ha attività, il Nero ha un bersaglio a lungo termine. Il Bianco deve cercare il gioco sul re e la casa e5, evitando cambi inutili. Il Nero deve controllare d5, cambiare pezzi leggeri e andare verso il finale.

> **Attenzione.** La valutazione del motore non è un piano. Due posizioni con lo stesso numero possono richiedere mosse opposte.

## Riepilogo

- Cinque criteri: re, materiale, attività, pedoni, case.
- Cerca lo squilibrio più importante.
- Una frase di sintesi, poi il piano.

## Domande di autoverifica

1. Quale criterio si controlla per primo?
2. Nella posizione col pedone isolato, a chi convengono i cambi?
3. Perché il numero del motore non basta?

# 2. Le strutture di pedoni

In questo capitolo impari a leggere lo scheletro della posizione.

## Perché ci interessa

I pedoni non tornano indietro. La loro struttura dura a lungo e indica dove stanno le case forti, le linee aperte e i bersagli.

## Il pedone isolato

Un **pedone isolato** non ha pedoni del proprio colore sulle colonne vicine. La casa davanti a lui è ideale per un pezzo avversario.

![Il pedone d4 è isolato; d5 è la casa di blocco.](diagrammi/46259cd954.svg)

*Tocca al Bianco. Il pedone d4 è isolato; d5 è la casa di blocco.*

Chi lo possiede cerca attività e attacco; chi lo affronta blocca in d5, cambia pezzi e attacca il pedone.

## Il pedone arretrato e la casa debole

Un pedone **arretrato** non può essere sostenuto dai compagni e avanza con difficoltà. La casa davanti è una **casa debole**.

![Il pedone d6 è arretrato: la casa d5 non è difendibile da pedoni.](diagrammi/1b3b38cb52.svg)

*Tocca al Bianco. Il pedone d6 è arretrato: la casa d5 non è difendibile da pedoni.*

Un cavallo bianco in d5 non può essere scacciato con un pedone.

## Doppiati e passati

I pedoni **doppiati**, due sulla stessa colonna, si difendono male e si muovono peggio, ma aprono una colonna e a volte controllano case importanti. Il pedone **passato** va sostenuto e spinto quando l'avversario non lo può bloccare; chi lo affronta cerca di bloccarlo, meglio con un cavallo.

## Tabella dei piani

| Struttura | Piano di chi la sfrutta | Piano di chi la possiede |
|---|---|---|
| Isolato | bloccare, cambiare, assediare | attaccare, occupare e5, spingere d5 |
| Arretrato | occupare la casa davanti, raddoppiare le torri | preparare la spinta liberatrice |
| Doppiati | portare il finale | usare la colonna aperta e il centro |
| Passato | bloccare, poi attaccare il blocco | sostenere con la torre da dietro |

## Riepilogo

- La struttura indica piani e bersagli.
- La casa davanti al pedone debole conta più del pedone stesso.
- Ogni debolezza ha anche una compensazione da cercare.

## Domande di autoverifica

1. Quale casa si usa per bloccare un isolato in d4?
2. Che cosa rende debole una casa?
3. Quale pezzo è il miglior bloccatore di un pedone passato?

# 3. Fare un piano

In questo capitolo trasformi la valutazione in mosse.

## Perché ci interessa

Un **piano** è un obiettivo di poche mosse, legato a una caratteristica della posizione. Senza piano si muovono pezzi a caso e si aspetta l'errore altrui.

## Come si costruisce

1. Scegli un bersaglio o una casa.
2. Chiediti quali pezzi devono arrivarci.
3. Controlla che cosa può fare l'avversario per impedirlo.
4. Rivedi il piano dopo ogni cambio di struttura.

Se non trovi bersagli, **migliora il pezzo peggiore**.

## Colonne aperte

Una **colonna aperta** non ha pedoni: è la strada delle torri. Raddoppiarle serve a entrare in settima traversa, dove attaccano i pedoni e chiudono il re.

## L'avamposto

Un **avamposto** è una casa nel campo avversario, protetta da un tuo pedone, che nessun pedone avversario può più controllare.

![Il cavallo in d5 è su un avamposto.](diagrammi/48213d93ad.svg)

*Tocca al Bianco. Il cavallo in d5 è su un avamposto.*

Il cavallo, sostenuto da e4, domina c7, e7, f6 e b6. Il Bianco può aumentare la pressione sulla colonna c.

## L'attacco di minoranza

Nella struttura del Gambetto di donna con scambio in d5, il Bianco ha meno pedoni del Nero sull'ala di donna.

![Struttura dopo lo scambio in d5.](diagrammi/8902a93685.svg)

*Tocca al Bianco. Struttura dopo lo scambio in d5.*

Il piano tipico è spingere b4-b5 per scambiare in c6 e lasciare al Nero un pedone debole. Il Nero risponde cercando gioco sul re, spesso con un cavallo in e4.

> **Approfondimento.** Sembra strano attaccare con meno pedoni. L'obiettivo non è passare, ma creare una debolezza da assediare.

## Riepilogo

- Un piano ha un bersaglio, dei pezzi e un controllo delle contromisure.
- Senza bersagli, migliora il pezzo peggiore.
- Torri sulle colonne aperte, cavalli sugli avamposti.

## Domande di autoverifica

1. Che cos'è un avamposto?
2. Qual è lo scopo dell'attacco di minoranza?
3. Che cosa fai se non vedi un piano?

# 4. Attacco e difesa

In questo capitolo impari quando l'attacco è giustificato e come ci si difende.

## Perché ci interessa

Un attacco senza basi regala materiale. Un attacco giusto non giocato lascia all'avversario il tempo di consolidarsi.

## Le condizioni dell'attacco

Attacca il re quando valgono almeno tre di queste:

- hai più pezzi vicino al re di quanti ne abbia il difensore;
- il centro è chiuso o controllato da te;
- ci sono linee o diagonali aperte verso il re;
- l'arrocco ha un punto debole;
- l'avversario è indietro nello sviluppo.

Se non valgono, gioca sull'ala dove hai più spazio o contro una debolezza.

## Il sacrificio di alfiere in h7

![Alfiere in d3, cavallo in f3, donna pronta: tocca al Bianco.](diagrammi/40cc479c59.svg)

*Tocca al Bianco. Alfiere in d3, cavallo in f3, donna pronta: tocca al Bianco.*

Le condizioni ci sono: il pedone e5 toglie f6 ai difensori, il centro è chiuso e al re mancano pezzi vicini.

1.Axh7+ Rxh7 2.Cg5+ Rg8 3.Dh5. La minaccia è Dh7#. Se 3...Dxg5 4.Axg5, il Bianco ha donna e pedone contro due pezzi leggeri. Se 3...Te8 segue 4.Dxf7+ Rh8 5.Dh5+ Rg8 6.Dh7+ Rf8 7.Dh8+ Re7 8.Dxg7#.

La mossa 2...Rg6 richiede calcolo a parte: di solito si continua con 3.Dg4 e la minaccia di uno scacco di scoperta.

> **Attenzione.** Il sacrificio non funziona "per abitudine". Basta un cavallo nero in f6, o un alfiere che controlli g5, perché diventi un errore. Si calcola ogni volta.

## La difesa

1. Identifica la minaccia concreta.
2. Cambia l'attaccante più pericoloso.
3. Restituisci materiale se serve a chiudere l'attacco.
4. Cerca il controgioco al centro.

La **profilassi** è la mossa che previene l'idea avversaria prima che diventi minaccia. La domanda è: "Se toccasse a lui, che cosa farebbe?".

## Riepilogo

- L'attacco ha condizioni verificabili.
- Centro chiuso e più pezzi favoriscono l'attaccante.
- Chi difende cambia, restituisce, contrattacca.
- La profilassi costa un tempo e ne risparmia molti.

## Domande di autoverifica

1. Quali condizioni favoriscono il sacrificio in h7?
2. Che cos'è la profilassi?
3. Perché a volte conviene restituire materiale?

# 5. Calcolo e tempo

In questo capitolo alleni le varianti lunghe e la gestione dell'orologio.

## Perché ci interessa

Un buon piano fallisce per una svista alla quarta mossa, o perché restano trenta secondi nella posizione decisiva.

## Calcolare 3-5 mosse

- Segui per prime le varianti **forzate**: poche risposte, calcolo affidabile.
- A ogni mossa aggiorna la scacchiera mentale: quali case si sono liberate, quali linee si sono aperte?
- Cerca per l'avversario la risorsa più fastidiosa: mossa intermedia, scacco, contrattacco.
- Alla fine **valuta**, non fermarti al "vinco un pezzo".

## La partita dell'Opera

Morphy giocò a Parigi nel 1858 contro il duca di Brunswick e il conte Isouard: 1.e4 e5 2.Cf3 d6 3.d4 Ag4 4.dxe5 Axf3 5.Dxf3 dxe5 6.Ac4 Cf6 7.Db3 De7 8.Cc3 c6 9.Ag5 b5 10.Cxb5 cxb5 11.Axb5+ Cbd7 12.O-O-O Td8.

![Posizione dopo 12...Td8. Calcola fino al matto.](diagrammi/50d33fd830.svg)

*Tocca al Bianco. Posizione dopo 12...Td8. Calcola fino al matto.*

13.Txd7 Txd7 14.Td1 De6 15.Axd7+ Cxd7 16.Db8+!! Cxb8 17.Td8#. Ogni mossa del Bianco aggiunge un pezzo o mantiene un'inchiodatura. Il Nero ha l'alfiere di f8 e la torre di h8 ancora fermi.

**Che cosa imparare.** Sviluppo, inchiodature e linee aperte producono combinazioni: la tattica nasce dalla posizione.

## Gestire il tempo

Per una cadenza 15+10, come riferimento:

| Fase | Tempo indicativo | Attenzione |
|---|---|---|
| Aperture note (mosse 1-8) | 1-2 minuti | non automatismi ciechi |
| Momenti critici | 2-4 minuti | cambi di struttura, sacrifici |
| Mosse ovvie | pochi secondi | sempre il controllo di sicurezza |
| Riserva finale | almeno 3 minuti | finali e tattica |

Un momento è **critico** quando la decisione non si può più annullare: una spinta di pedone, un cambio importante, l'inizio di un attacco.

## Riepilogo

- Prima le varianti forzate.
- Cerca la migliore risorsa avversaria.
- Il tempo si spende nei momenti critici.
- Tieni una riserva.

## Domande di autoverifica

1. Perché le varianti forzate si calcolano meglio?
2. Che cos'è un momento critico?
3. Nella partita dell'Opera, quale sacrificio prepara il matto?

# 6. I finali di torre

In questo capitolo impari le idee che decidono i finali più frequenti.

## Perché ci interessa

Le torri sono spesso gli ultimi pezzi a sparire. Due posizioni di riferimento e due regole coprono moltissimi casi.

## Due regole

- **La torre va attiva.** Una torre passiva che difende un pedone perde più facilmente di una torre che attacca con un pedone in meno.
- **La torre dietro il pedone passato**, proprio o avversario (regola attribuita a Tarrasch): la sua azione cresce quando il pedone avanza.

![La torre bianca è dietro il pedone, quella nera davanti.](diagrammi/ed70eb3b9f.svg)

*Tocca al Bianco. La torre bianca è dietro il pedone, quella nera davanti.*

## La posizione di Lucena: come vincere

Il tuo re è davanti al pedone sulla settima traversa e il re avversario è tagliato fuori. Si "costruisce il ponte".

![Il Bianco vince con il metodo del ponte.](diagrammi/cc2e883178.svg)

*Tocca al Bianco. Il Bianco vince con il metodo del ponte.*

1.Td1+ Re7 2.Td4! La torre si porta in quarta traversa. 2...Ta1 3.Rc7 Tc1+ 4.Rb6 Tb1+ 5.Rc6 Tc1+ 6.Rb5 Tb1+ 7.Tb4! La torre fa da scudo e il pedone promuove.

## La posizione di Philidor: come pareggiare

Il difensore ha il re davanti al pedone e la torre sulla propria terza traversa, che nel diagramma è la sesta della scacchiera.

![Il Nero tiene la sesta traversa.](diagrammi/ba7e868af6.svg)

*Tocca al Nero. Il Nero tiene la sesta traversa.*

1. La torre resta sulla sesta e impedisce al re bianco di avanzare: 1...Th6.
2. Quando il pedone va in e6, la torre scende in fondo: 2.e6 Th1!
3. Da lì dà scacchi da dietro: il re bianco non ha più riparo davanti al pedone.

> **In pratica.** Per difendere: re sulla colonna di promozione, torre sulla sesta, poi scacchi da dietro. Per attaccare: re sotto il pedone, taglia il re avversario, ponte.

## Riepilogo

- Attività prima di materiale.
- Torre dietro il passato.
- Lucena: ponte in quarta.
- Philidor: terza traversa difensiva, poi scacchi da dietro.

## Domande di autoverifica

1. Dove va la torre rispetto a un pedone passato?
2. In quale traversa si costruisce il ponte nel diagramma di Lucena?
3. Che cosa fa il difensore quando il pedone avanza in e6?

# 7. Il repertorio cresce e la diagnosi personale

In questo capitolo completi il repertorio e costruisci il tuo programma.

## Contro le altre difese a 1.e4

![Francese, variante di spinta.](diagrammi/58e97a1d2a.svg)

*Tocca al Nero. Francese, variante di spinta.*

**Francese** (1.e4 e6 2.d4 d5 3.e5 c5 4.c3 Cc6 5.Cf3): il Bianco tiene la catena d4-e5 e gioca sul re; il Nero preme su d4.

![Caro-Kann, variante di spinta.](diagrammi/6d41dddeec.svg)

*Tocca al Nero. Caro-Kann, variante di spinta.*

**Caro-Kann** (1.e4 c6 2.d4 d5 3.e5 Af5 4.Cf3 e6 5.Ae2): sviluppo calmo, arrocco, poi c4 al momento giusto.

![Siciliana con 2.Cf3 d6 3.c3.](diagrammi/671530f524.svg)

*Tocca al Bianco. Siciliana con 2.Cf3 d6 3.c3.*

**Siciliana** (1.e4 c5 2.Cf3 d6 3.c3 Cf6): il Bianco difende e4 (per esempio con Ae2) e prepara d4 per costruire il centro. Se il Nero gioca 2...Cc6 o 2...e6, continua con 3.c3 e poi d4.

Contro 1...d5 (Scandinava): 2.exd5 Dxd5 3.Cc3, guadagnando un tempo sulla donna.

## Con il Nero contro 1.c4 e 1.Cf3

Usa lo schema già noto: ...d5, ...e6, ...Cf6, ...Ae7 e arrocco.

## La diagnosi

Prendi le ultime venti partite e classifica ogni sconfitta secondo la causa principale.

| Causa | Segnale | Allenamento |
|---|---|---|
| Svista tattica | pezzi persi in una mossa | esercizi facili e veloci, controllo di sicurezza |
| Calcolo | variante giusta abbandonata o errata alla terza mossa | esercizi difficili, scritti |
| Piano | posizione pari che peggiora lentamente | partite commentate, strutture |
| Finale | vittorie sfumate | Lucena, Philidor, pedoni contro il computer |
| Tempo | errori sotto i due minuti | budget di tempo, cadenza più lunga |
| Apertura | svantaggio entro la mossa 12 | ripasso delle idee |

## La settimana tipo (6-7 ore)

| Attività | Quanto |
|---|---|
| Tattica, con varianti scritte | 3 ore in tutto |
| 2-3 partite 15+10 o più lunghe | 1,5 ore |
| Analisi | 1 ora |
| La causa principale | 1 ora |
| Finali | 30 minuti |

Ogni quattro settimane rifai la diagnosi e cambia la priorità.

## Riepilogo

- Contro ogni difesa serve un'idea, non venti mosse a memoria.
- La diagnosi si fa su molte partite.
- Si allena la causa più frequente.

## Domande di autoverifica

1. Che cosa prepara 3.c3 nella Siciliana?
2. Errori sotto i due minuti: qual è la diagnosi?
3. Ogni quanto si rivede il programma?

# Esercizi di riepilogo

Scrivi per intero la variante o il piano, poi confronta con le soluzioni.

**Esercizio 1.** Il Bianco muove. C'è un sacrificio corretto?

![Controlla le condizioni dell'attacco.](diagrammi/0d7ba2465d.svg)

*Tocca al Bianco. Controlla le condizioni dell'attacco.*

**Esercizio 2.** Il Bianco matta in due mosse.

![La fine della partita dell'Opera.](diagrammi/996b67f6c6.svg)

*Tocca al Bianco. La fine della partita dell'Opera.*

**Esercizio 3.** Tocca al Nero. Valuta la posizione e proponi un piano di tre mosse.

![Il pedone d4 è isolato.](diagrammi/edf442778d.svg)

*Tocca al Nero. Il pedone d4 è isolato.*

**Esercizio 4.** Il Bianco muove e vince. Qual è il primo passo del metodo?

![Una posizione di Lucena su un'altra colonna.](diagrammi/eb0bb0bd52.svg)

*Tocca al Bianco. Una posizione di Lucena su un'altra colonna.*

**Esercizio 5.** Elenca le condizioni per attaccare il re e di' se qui sono soddisfatte.

![La posizione calma dell'Italiana.](diagrammi/965574c254.svg)

*Tocca al Bianco. La posizione calma dell'Italiana.*

# Glossario

| Termine | Significato |
|---|---|
| Arretrato (pedone) | Non sostenibile dai compagni, avanza con difficoltà. |
| Attacco di minoranza | Spinta con meno pedoni per creare debolezze. |
| Avamposto | Casa avanzata protetta, non attaccabile da pedoni. |
| Casa debole | Casa che i pedoni non possono più difendere. |
| Colonna aperta | Colonna senza pedoni. |
| Isolato (pedone) | Senza pedoni amici sulle colonne vicine. |
| Lucena | Posizione vincente di torre col metodo del ponte. |
| Philidor | Difesa di torre sulla terza traversa. |
| Piano | Obiettivo di poche mosse legato alla posizione. |
| Profilassi | Prevenire l'idea avversaria. |

# Soluzioni delle domande di autoverifica

**Capitolo 1.** 1: La sicurezza del re. 2: A chi gioca contro l'isolato. 3: Non dice perché né che cosa fare.

**Capitolo 2.** 1: d5. 2: Nessun pedone può più difenderla. 3: Di solito il cavallo.

**Capitolo 3.** 1: Una casa nel campo avversario protetta da un pedone e non attaccabile da pedoni. 2: Creare una debolezza. 3: Miglioro il pezzo peggiore.

**Capitolo 4.** 1: Alfiere sulla diagonale verso h7, cavallo pronto in g5, donna che raggiunge h5, pochi difensori, centro chiuso. 2: Prevenire l'idea avversaria. 3: Per spegnere l'attacco e restare con una posizione sicura.

**Capitolo 5.** 1: Le risposte sono poche. 2: Una decisione difficile da annullare. 3: 16.Db8+ (preparato da 13.Txd7).

**Capitolo 6.** 1: Dietro. 2: La quarta. 3: Porta la torre in fondo e dà scacchi da dietro.

**Capitolo 7.** 1: La spinta d4. 2: Problema di gestione del tempo. 3: Ogni quattro settimane.

**Esercizi di riepilogo.** 1: Sì, 1.Axh7+ Rxh7 2.Cg5+ e 3.Dh5: centro chiuso, f6 negata dal pedone e5, pochi difensori. 2: 1.Db8+ Cxb8 2.Td8#. 3: Risposta possibile: controllare d5 (...Cb4 o ...Cf6-d5), sviluppare l'alfiere (...b6 e ...Ab7) e cambiare pezzi leggeri. 4: Spostare la torre in quarta traversa (1.Te4) per costruire il ponte, poi far uscire il re. 5: No: il centro non è chiuso a tuo favore, i difensori sono al loro posto e non ci sono linee aperte verso il re. Si migliorano i pezzi e si prepara d4.

# Per approfondire

- J. Silman, *Il libro completo dei finali: da principiante a maestro di scacchi*, Prisma, 2010.
- I. Chernev, *Logical Chess: Move by Move*.
- J. R. Capablanca, *Chess Fundamentals*, 1921.
- FIDE, *Laws of Chess*, in vigore dal 1° gennaio 2023 (fide.com, Handbook).
- Lichess, database aperto di partite ed esercizi (database.lichess.org), licenza CC0.
