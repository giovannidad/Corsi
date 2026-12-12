---
titolo: Scacchi, da Elo 700 a 1500
sottotitolo: Smettere di regalare (da 700 a 900)
livello: Livello base
data: dicembre 2026
lingua: it
---

# Come usare questo libro

Questo libro si rivolge a chi conosce le regole degli scacchi e gioca con un punteggio rapid intorno a 700 su Chess.com. A questo livello la maggior parte delle partite non si decide per un piano raffinato: si decide perché qualcuno lascia un pezzo in presa, non vede una minaccia o non riesce a dare matto in una posizione vinta. L'obiettivo è smettere di regalare.

Al termine saprai:

1. individuare i pezzi in presa, tuoi e dell'avversario;
2. controllare scacchi, catture e minacce prima di ogni mossa;
3. valutare un cambio con il valore dei pezzi;
4. riconoscere e usare forchetta, inchiodatura, infilata e matto del corridoio;
5. dare matto con la donna e con la torre contro il re solo;
6. applicare i principi di apertura;
7. registrare una partita e trovare il tuo errore più grave.

**Come si studia.** Leggi con una scacchiera davanti, vera o digitale. Davanti a ogni diagramma fermati e cerca la mossa prima di leggere la risposta. Guardare una soluzione senza averla cercata insegna poco. Nei diagrammi il Bianco gioca sempre dal basso; sotto ogni figura trovi chi deve muovere.

**Che cosa aspettarsi.** Il libro richiede 8-10 ore di studio. Per far salire il punteggio servono poi partite ed esercizi per diverse settimane: il piano è nel capitolo 6. La soglia di 900 è una tappa indicativa, non una garanzia.

# 0. Gli strumenti: notazione e regole

In questo capitolo impari a leggere e scrivere le mosse e ripassi le regole che, a questo livello, creano più errori.

## La scacchiera e le case

Le **colonne** sono le file verticali, indicate con le lettere da a ad h partendo dalla sinistra del Bianco. Le **traverse** sono le file orizzontali, numerate da 1 a 8 partendo dal lato del Bianco. Ogni casa ha quindi un nome: e4, f7, a1. La casa in basso a destra di ogni giocatore è chiara.

## La notazione algebrica

La **notazione algebrica** scrive ogni mossa con la sigla del pezzo e la casa di arrivo. In questo corso usiamo le sigle italiane. Le piattaforme online mostrano di solito quelle inglesi.

| Pezzo | Sigla italiana | Sigla inglese |
|---|---|---|
| Re | R | K |
| Donna | D | Q |
| Torre | T | R |
| Alfiere | A | B |
| Cavallo | C | N |
| Pedone | nessuna | nessuna |

> **Attenzione.** La lettera R indica il Re in italiano e la torre (rook) in inglese. Controlla quale notazione stai leggendo.

Gli altri simboli sono pochi: **x** indica una cattura (Cxe5), **+** uno scacco, **#** lo scacco matto, **O-O** l'arrocco corto, **O-O-O** l'arrocco lungo, **=D** la promozione a donna (e8=D). Per il pedone che cattura si scrive la colonna di partenza: exd5. Il punto esclamativo (!) segnala una mossa buona, quello interrogativo (?) un errore. Quando la mossa è del Nero e la si scrive da sola, è preceduta da tre puntini: 3...g6.

## Arrocco

![Entrambi i giocatori possono arroccare da tutti e due i lati.](diagrammi/d6c497a8e1.svg)

*Tocca al Bianco. Entrambi i giocatori possono arroccare da tutti e due i lati.*

Con l'**arrocco** il re si sposta di due case verso una torre e la torre lo scavalca. È permesso solo se valgono tutte queste condizioni:

1. il re e quella torre non si sono ancora mossi;
2. tra di loro non ci sono pezzi;
3. il re non è sotto scacco;
4. il re non attraversa e non raggiunge una casa attaccata.

La torre, invece, può essere attaccata o passare su una casa attaccata (per esempio b1 nell'arrocco lungo).

## Presa al varco

![Il Nero ha appena giocato d7-d5: il Bianco può rispondere exd6.](diagrammi/6eb94c0ad2.svg)

*Tocca al Bianco. Il Nero ha appena giocato d7-d5: il Bianco può rispondere exd6.*

La **presa al varco** (en passant) vale quando un pedone avanza di due case e si affianca a un pedone avversario. Quest'ultimo può catturarlo come se fosse avanzato di una casa sola, ma soltanto alla mossa immediatamente successiva.

## Scacco, matto, stallo e patta

Lo **scacco** è un attacco al re: va parato subito, muovendo il re, catturando il pezzo che dà scacco o frapponendone un altro. Lo **scacco matto** è uno scacco che non si può parare. Lo **stallo** è la posizione in cui chi deve muovere non ha mosse legali ma non è sotto scacco: la partita è **patta**, cioè pari, anche se l'altro ha molto più materiale.

La partita è patta anche per accordo, per ripetizione della stessa posizione tre volte, per la regola delle 50 mosse senza catture né spinte di pedone e quando nessuno ha materiale sufficiente per dare matto. Nei regolamenti ufficiali alcune di queste patte vanno richieste, mentre le piattaforme online in genere le applicano in automatico.

## Riepilogo

- Ogni casa ha un nome formato da lettera e numero.
- R, D, T, A, C sono le sigle italiane; il pedone non ha sigla.
- L'arrocco ha quattro condizioni.
- La presa al varco si può fare solo subito.
- Lo stallo è patta: con un grande vantaggio va evitato.

## Domande di autoverifica

1. Come si scrive la cattura di un pezzo in f7 con l'alfiere, con scacco?
2. Il re bianco è in e1 sotto scacco: può arroccare per sfuggire?
3. Che differenza c'è tra scacco matto e stallo?

# 1. Pezzi al sicuro

In questo capitolo impari a riconoscere i pezzi in presa e a contare se una cattura conviene.

## Perché ci interessa

Puoi avere giocato venti mosse ottime e perdere la partita con una sola distrazione: un alfiere lasciato su una casa attaccata. A questo livello, chi controlla i pezzi prima di muovere vince moltissime partite senza fare nulla di speciale.

## Il valore dei pezzi

| Pezzo | Valore indicativo |
|---|---|
| Pedone | 1 |
| Cavallo | 3 |
| Alfiere | 3 |
| Torre | 5 |
| Donna | 9 |
| Re | non si cambia: la sua perdita chiude la partita |

Questi numeri sono una guida convenzionale, non una legge. Dicono che scambiare un cavallo (3) per una torre (5) conviene, e che dare una torre (5) per un alfiere (3) di solito no. Il vantaggio di torre contro cavallo o alfiere si chiama **qualità**.

## Il pezzo in presa

Un pezzo è **in presa** quando può essere catturato con guadagno per l'avversario: o perché nessuno lo difende, o perché chi lo attacca vale di meno.

![Il cavallo in d5 non è difeso.](diagrammi/e43e9030b6.svg)

*Tocca al Bianco. Il cavallo in d5 non è difeso.*

Qui basta vedere: 1.Txd5 e il Bianco ha un pezzo in più. La difficoltà in partita non è capire questa mossa, è ricordarsi di cercarla.

![Ora il cavallo è difeso dal pedone c6.](diagrammi/d8bd29c938.svg)

*Tocca al Bianco. Ora il cavallo è difeso dal pedone c6.*

Adesso 1.Txd5 cxd5 costa una torre (5) per un cavallo (3): il Bianco perde la qualità. La cattura è legale ma cattiva.

## Contare attaccanti e difensori

Quando più pezzi puntano la stessa casa, conta. Un **attaccante** è un tuo pezzo che può catturare su quella casa; un **difensore** è un pezzo avversario che può riprendere.

![Il pedone d5 ha due attaccanti e un difensore.](diagrammi/4d0b2d45df.svg)

*Tocca al Bianco. Il pedone d5 ha due attaccanti e un difensore.*

Il procedimento è questo:

1. **Conta.** Attaccano d5 il cavallo e la torre bianca: due. Difende la torre nera: uno.
2. **Metti in ordine.** Cattura per primo il pezzo che vale meno: qui il cavallo.
3. **Gioca la sequenza in testa.** 1.Cxd5 Txd5 2.Txd5: il Bianco ha preso un pedone e una torre (6) dando un cavallo (3). Al Nero conviene non riprendere, e il Bianco ha comunque un pedone in più.

> **Attenzione.** Il numero non basta: conta anche il valore. Se il primo a catturare è la donna e il difensore è un pedone, avere più attaccanti non serve a nulla.

## Tre domande sul tuo pezzo

Prima di lasciare un pezzo su una casa, chiediti:

1. quali pezzi avversari attaccano quella casa?
2. quali miei pezzi la difendono?
3. se tutti catturano, chi ci guadagna?

> **In pratica.** Ricorda anche ciò che il pezzo **abbandona**. Un cavallo che si sposta può lasciare senza difesa un alfiere o una casa importante vicino al re.

## Riepilogo

- Pedone 1, cavallo e alfiere 3, torre 5, donna 9.
- Un pezzo è in presa se può essere catturato con guadagno.
- Conta attaccanti e difensori, poi i valori.
- Si cattura per primo con il pezzo che vale meno.
- Guarda anche che cosa lascia il pezzo che muovi.

## Domande di autoverifica

1. Conviene dare un alfiere per tre pedoni?
2. Un cavallo è attaccato da un pedone ma difeso due volte. È al sicuro?
3. Trova la mossa nel diagramma.

![Il Bianco è sotto scacco. Qual è la risposta migliore?](diagrammi/29834b971f.svg)

*Tocca al Bianco. Il Bianco è sotto scacco. Qual è la risposta migliore?*

# 2. Prima di muovere: scacchi, catture, minacce

In questo capitolo impari un controllo di pochi secondi che previene la maggior parte degli errori.

## Perché ci interessa

Molte sconfitte hanno la stessa storia: avevi un'idea, l'hai giocata subito e non hai guardato che cosa stava preparando l'avversario. Il rimedio è una procedura da ripetere sempre, finché diventa automatica.

## La procedura

**Dopo la mossa avversaria**, chiediti: che cosa vuole? Quali case attacca ora il pezzo mosso? Quali linee ha aperto?

**Poi cerca**, in quest'ordine, per entrambi i colori:

1. **Scacchi**: tutte le mosse che danno scacco.
2. **Catture**: tutte le mosse che prendono qualcosa.
3. **Minacce**: tutte le mosse che creano un attacco da parare.

**Infine, prima di eseguire la tua mossa**, immaginala fatta e ripeti la domanda: ora quali scacchi, catture e minacce ha l'avversario?

Scacchi, catture e minacce si chiamano **mosse forzanti**, perché limitano le risposte. Si guardano per prime non perché siano sempre le migliori, ma perché sono le più pericolose da trascurare.

## Esempio: la minaccia in f7

![Dopo 1.e4 e5 2.Ac4 Cc6 3.Dh5. Che cosa minaccia il Bianco?](diagrammi/b843613a3e.svg)

*Tocca al Nero. Dopo 1.e4 e5 2.Ac4 Cc6 3.Dh5. Che cosa minaccia il Bianco?*

Applica la procedura. La donna è andata in h5: attacca il pedone e5 e soprattutto f7, dove punta anche l'alfiere c4. Il pedone f7 è difeso solo dal re. La minaccia è **4.Dxf7#**.

- 3...Cf6?? attacca la donna ma non ferma la minaccia: 4.Dxf7#.
- 3...g6! para il matto e scaccia la donna. Dopo 4.Df3 (di nuovo su f7) si gioca 4...Cf6 e il Nero sta bene.

La mossa 3...Cf6 sembra ottima: sviluppa un pezzo e attacca la donna. È sbagliata perché risponde a "che cosa voglio fare io?" senza chiedersi "che cosa vuole il Bianco?".

## La debolezza dell'ultima traversa

![La torre nera guarda la casa d1.](diagrammi/3010f4bfa7.svg)

*Tocca al Bianco. La torre nera guarda la casa d1.*

Il re bianco è chiuso dai suoi pedoni. Per ora non c'è pericolo immediato: se il Nero gioca ...Td1+, la torre a1 riprende in d1. Ma la torre è diventata la guardiana della prima traversa: se la porti via senza pensarci, ...Td1 è matto. Una mossa come 1.h3 crea una casa di fuga per il re (si dice "dare aria al re") e libera la torre da quel compito.

## Riepilogo

- Prima domanda: che cosa vuole l'ultima mossa avversaria?
- Cerca scacchi, catture, minacce, per entrambi.
- Controlla la mossa scelta prima di giocarla.
- Sviluppare un pezzo non basta se resta una minaccia da parare.
- Un re senza case di fuga è un bersaglio.

## Domande di autoverifica

1. In quale ordine si cercano le mosse forzanti?
2. Perché 3...Cf6 perde nella posizione del diagramma con la donna in h5?
3. Che cosa significa "dare aria al re"?

# 3. I primi colpi tattici

In questo capitolo impari quattro motivi con cui si guadagna materiale o si dà matto: forchetta, inchiodatura, infilata e matto del corridoio.

## Perché ci interessa

La **tattica** è l'insieme delle mosse forzanti che portano a un guadagno concreto. Quasi ogni tattica sfrutta lo stesso principio: un solo avversario non può rispondere a due problemi con una mossa.

## La forchetta

La **forchetta** è l'attacco contemporaneo a due o più bersagli con un solo pezzo.

![Il Bianco trova una forchetta di cavallo.](diagrammi/fe28b23e4a.svg)

*Tocca al Bianco. Il Bianco trova una forchetta di cavallo.*

Dopo 1.Cc7+ il cavallo attacca il re in e8 e la torre in a8. Il re deve muoversi e la torre è persa. Il cavallo è il maestro delle forchette perché nessun pezzo, tranne un altro cavallo, ne ricambia l'attacco allo stesso modo.

![Anche un pedone fa forchetta.](diagrammi/961906151b.svg)

*Tocca al Bianco. Anche un pedone fa forchetta.*

Con 1.d5 il pedone attacca cavallo e alfiere, ed è difeso dal pedone e4. Il Nero può salvare uno solo dei due.

## L'inchiodatura

Un pezzo è **inchiodato** quando, muovendosi, scoprirebbe un pezzo più importante dietro di sé. Se dietro c'è il re, l'inchiodatura è **assoluta**: muovere è vietato. Se c'è un altro pezzo, è **relativa**: muovere è legale ma costa.

![Il cavallo nero è inchiodato dalla torre e1.](diagrammi/b4638349d4.svg)

*Tocca al Bianco. Il cavallo nero è inchiodato dalla torre e1.*

Il cavallo in e6 non può muoversi, ed è difeso dal pedone f7: prenderlo con la torre costerebbe la qualità. La regola d'oro è: **attacca il pezzo inchiodato con un pezzo che vale poco**. Qui 1.d5 lo conquista.

> **Attenzione.** Un pezzo inchiodato in modo assoluto difende male: se sembra proteggere una casa ma non può muoversi, quella protezione non esiste.

## L'infilata

L'**infilata** è l'inchiodatura al rovescio: si attacca il pezzo di maggior valore, che deve spostarsi e lascia catturare quello dietro.

![Re e donna neri sono sulla stessa diagonale.](diagrammi/006d41a385.svg)

*Tocca al Bianco. Re e donna neri sono sulla stessa diagonale.*

Con 1.Ab3+ il re deve uscire dalla diagonale e il Bianco prende la donna in g8.

## Il matto del corridoio

Il **matto del corridoio** è il matto dato sull'ultima traversa a un re murato dai propri pedoni.

![Il Bianco dà matto in una mossa.](diagrammi/882cdf6697.svg)

*Tocca al Bianco. Il Bianco dà matto in una mossa.*

Dopo 1.Td8# il re nero non ha case: f7, g7 e h7 sono occupate, f8 e h8 sono controllate dalla torre.

## Come cercare la tattica

Quattro indizi annunciano un colpo:

- un pezzo avversario non difeso;
- re e donna, o re e torre, sulla stessa linea o raggiungibili dalla stessa casa di cavallo;
- un re senza case di fuga;
- un difensore che ha troppi compiti.

Quando ne vedi uno, torna alle mosse forzanti: prima gli scacchi.

## Riepilogo

- Forchetta: un pezzo, due bersagli.
- Inchiodatura: chi è davanti non può o non deve muovere.
- Infilata: chi è davanti deve muovere e scopre il bersaglio.
- Corridoio: attento all'ultima traversa, tua e altrui.
- I pezzi non difesi sono il primo indizio.

## Domande di autoverifica

1. Qual è la differenza tra inchiodatura e infilata?
2. Con quale pezzo conviene attaccare un pezzo inchiodato?
3. Trova uno scacco di donna che guadagna la torre.

![Il Bianco guadagna materiale.](diagrammi/3c0d9f8322.svg)

*Tocca al Bianco. Il Bianco guadagna materiale.*

# 4. Dare matto

In questo capitolo impari a concludere le partite vinte: donna e re contro re, torre e re contro re.

## Perché ci interessa

Guadagnare la donna e poi pareggiare per stallo, o girare 50 mosse senza dare matto, sono esperienze comuni. I due matti di questo capitolo si imparano in un'ora e valgono per sempre.

## Due idee comuni

Il re solo si può mattare **solo sul bordo** della scacchiera. Il metodo è sempre: restringere lo spazio del re avversario, portare il proprio re in aiuto, dare matto.

## Re e donna contro re

**Passo 1: la distanza del cavallo.** Metti la donna a un "salto di cavallo" dal re nero. Poi ricopia le sue mosse: ogni volta che il re si sposta, sposta la donna nella stessa direzione. Il re viene spinto verso il bordo.

![La donna in d3 è a un salto di cavallo dal re.](diagrammi/b7d525fe16.svg)

*Tocca al Nero. La donna in d3 è a un salto di cavallo dal re.*

**Passo 2: fermati.** Quando il re nero è confinato sul bordo e ha ancora due case, smetti di stringere. Se la donna si avvicina troppo rischi lo stallo.

**Passo 3: porta il re.** Avvicina il tuo re e poi dai matto con la donna protetta dal re o da lontano.

![Il re bianco è vicino: matto in una.](diagrammi/42372d8f4f.svg)

*Tocca al Bianco. Il re bianco è vicino: matto in una.*

> **Attenzione.** Questo è lo stallo da evitare: il re nero non è sotto scacco e non può muoversi.

![Stallo: la partita è patta.](diagrammi/e02e1b3d24.svg)

*Tocca al Nero. Stallo: la partita è patta.*

Prima di ogni mossa, quando il re avversario è all'angolo, chiediti: **dopo la mia mossa, ha almeno una casa o è sotto scacco matto?**

## Re e torre contro re

La torre da sola taglia il re su una traversa o una colonna, come un muro. Il re del più forte spinge il muro in avanti.

1. **Taglia** il re avversario con la torre.
2. **Avvicina** il tuo re.
3. Quando i due re sono uno di fronte all'altro, con una casa in mezzo (**opposizione**), **dai scacco** con la torre: il re avversario deve arretrare di una fila.
4. Se il re avversario attacca la torre, portala lontano sulla stessa linea.
5. Ripeti fino al bordo.

![Re in opposizione sul bordo: matto.](diagrammi/43d507cb4b.svg)

*Tocca al Bianco. Re in opposizione sul bordo: matto.*

## La mossa d'attesa

A volte i re non sono in opposizione e toccherebbe a te muovere. Si gioca allora una **mossa d'attesa**: una mossa di torre che non cambia il controllo e passa il turno.

![Il Bianco aspetta con la torre.](diagrammi/58e33db32e.svg)

*Tocca al Bianco. Il Bianco aspetta con la torre.*

Dopo 1.Tg7, se 1...Rc8 segue 2.Tg8#. Se 1...Ra8 segue 2.Rb6 Rb8 3.Tg8#.

## Riepilogo

- Il matto si dà sul bordo.
- Con la donna: salto di cavallo, poi il re.
- Con la torre: taglia, avvicina il re, scacco in opposizione.
- Controlla sempre lo stallo.
- La mossa d'attesa risolve il problema del turno.

## Domande di autoverifica

1. Perché con la sola donna, senza il re, non si dà matto?
2. Che cos'è l'opposizione?
3. Trova il matto in una mossa.

![Matto in una.](diagrammi/288263bdff.svg)

*Tocca al Bianco. Matto in una.*

# 5. Uscire bene dall'apertura

In questo capitolo impari i principi che guidano le prime dieci mosse.

## Perché ci interessa

Non serve imparare varianti a memoria. L'avversario uscirà presto dalle mosse che conosci, e restano solo i principi.

## I tre obiettivi

1. **Occupare o controllare il centro**, cioè le case d4, e4, d5, e5.
2. **Sviluppare i pezzi**: portare cavalli e alfieri fuori dalla prima traversa, su case attive.
3. **Mettere al sicuro il re**, di norma con l'arrocco.

Poi si **collegano le torri**: quando tra le due non resta nessun pezzo, lo sviluppo è finito.

## Buone abitudini e cattive abitudini

| Fai | Evita |
|---|---|
| Un pedone centrale alla prima mossa | Molte mosse di pedoni laterali |
| Cavalli prima, poi alfieri | Muovere due volte lo stesso pezzo senza motivo |
| Arrocco entro le prime dieci mosse | Lasciare il re al centro con linee aperte |
| Un pezzo nuovo a ogni mossa | La donna fuori troppo presto |
| Controllare le minacce | Prendere pedoni lontani perdendo tempo |

La donna esce tardi perché ogni attacco contro di lei costringe a spostarla, e l'avversario sviluppa intanto un pezzo gratis: si dice che **guadagna un tempo**.

## Un esempio completo

La **Partita Italiana** comincia con 1.e4 e5 2.Cf3 Cc6 3.Ac4.

![Posizione dopo 3.Ac4.](diagrammi/2860ff84b3.svg)

*Tocca al Nero. Posizione dopo 3.Ac4.*

Osserva il perché di ogni mossa:

- **1.e4** occupa il centro e apre le linee a donna e alfiere.
- **2.Cf3** sviluppa e attacca il pedone e5.
- **2...Cc6** difende e5 sviluppando.
- **3.Ac4** sviluppa, punta f7 e prepara l'arrocco.

Una buona continuazione è 3...Ac5 4.c3 Cf6 5.d3, seguita dall'arrocco per entrambi.

![Dopo 5.d3: centro solido, pezzi fuori, re pronto ad arroccare.](diagrammi/abd30a6275.svg)

*Tocca al Nero. Dopo 5.d3: centro solido, pezzi fuori, re pronto ad arroccare.*

## Il matto del barbiere

Il **matto del barbiere** è l'attacco rapido su f7 con donna e alfiere visto al capitolo 2. Per difendersi basta riconoscere la minaccia: 1.e4 e5 2.Ac4 Cc6 3.Dh5 g6 4.Df3 Cf6. Il Nero è già un passo avanti nello sviluppo.

> **In pratica.** Dopo ogni apertura fai un controllo: quanti pezzi ho sviluppato? Il mio re è al sicuro? Ho perso materiale? Tre risposte buone significano apertura riuscita.

## Riepilogo

- Centro, sviluppo, sicurezza del re.
- Un pezzo nuovo a ogni mossa, quando si può.
- La donna esce dopo i pezzi leggeri (cavalli e alfieri).
- f7 e f2 sono le case più deboli all'inizio.
- I principi cedono davanti a una minaccia concreta: prima si para.

## Domande di autoverifica

1. Quali sono le quattro case centrali?
2. Perché non conviene far uscire presto la donna?
3. Dopo 1.e4 e5 2.Cf3, quale mossa difende e5 sviluppando un pezzo?

# 6. Il piano di allenamento

In questo capitolo organizzi la pratica e impari a imparare dalle tue partite.

## Perché ci interessa

Il punteggio sale quando le idee diventano abitudini. Cento partite lampo giocate senza riflettere insegnano meno di dieci partite lente riviste con cura.

## La settimana tipo (4-5 ore)

| Attività | Quanto | Come |
|---|---|---|
| Esercizi di tattica | 15 minuti, 5 giorni | Risolvi senza muovere i pezzi; poche posizioni, fatte bene |
| Partite | 3 alla settimana | Cadenza di almeno 10 minuti più incremento, per esempio 15+10 |
| Revisione | 15 minuti a partita | Vedi sotto |
| Matti elementari | 2 sessioni da 15 minuti | Donna e torre contro il computer |
| Rilettura | 30 minuti | Un capitolo di questo libro |

Per gli esercizi puoi usare quelli della tua piattaforma. Lichess pubblica anche un archivio di esercizi con licenza CC0, divisi per tema (forchetta, inchiodatura, matto del corridoio).

## Rivedere una partita

1. Rileggi la partita **senza computer**, subito dopo averla giocata.
2. Trova il momento in cui hai perso più materiale o hai mancato di più.
3. Scrivi la causa con una di queste etichette: pezzo in presa, minaccia non vista, tattica mancata, matto mancato, apertura, tempo.
4. Solo ora controlla con l'analisi automatica.
5. Annota una sola regola da applicare la prossima volta.

## Il registro degli errori

| Data | Avversario | Errore | Etichetta | Regola |
|---|---|---|---|---|
| 3/1 | (nome) | 14.Ad3 lascia e4 | Pezzo in presa | Contare i difensori |

Dopo dieci partite conta le etichette: la più frequente è il prossimo argomento da studiare.

> **Attenzione.** Dopo due sconfitte di fila, fermati. Le partite giocate per rivincita sono quasi sempre le peggiori.

## Sei pronto per il livello medio?

Sì, se nelle ultime dieci partite hai regalato pezzi al massimo due o tre volte, dai matto con donna e torre senza esitare e superi il test di questo livello.

## Riepilogo

- Poco e spesso vale più di molto e raramente.
- Partite abbastanza lente da poter pensare.
- Ogni partita persa va rivista.
- Un errore, una regola.

## Domande di autoverifica

1. Perché si rivede la partita prima senza computer?
2. Che cosa si fa con le etichette dopo dieci partite?
3. Quale cadenza minima è consigliata per le partite di studio?

# Glossario

| Termine | Significato |
|---|---|
| Arrocco | Mossa combinata di re e torre. |
| Cadenza | Tempo a disposizione; 15+10 significa 15 minuti più 10 secondi a mossa. |
| Colonna / traversa | Fila verticale / orizzontale. |
| Forchetta | Un pezzo attacca due o più bersagli. |
| Inchiodatura | Un pezzo non può o non deve muovere perché scoprirebbe un bersaglio. |
| Infilata | Si attacca il pezzo più importante per catturare quello dietro. |
| In presa | Catturabile con guadagno. |
| Matto del barbiere | Matto rapido in f7 (o f2) con donna e alfiere. |
| Matto del corridoio | Matto sull'ultima traversa a un re chiuso dai suoi pedoni. |
| Mossa d'attesa | Mossa che passa il turno senza cambiare la situazione. |
| Mosse forzanti | Scacchi, catture, minacce. |
| Opposizione | Re uno di fronte all'altro con una casa in mezzo. |
| Patta | Partita pari. |
| Qualità | Vantaggio di torre contro cavallo o alfiere. |
| Stallo | Nessuna mossa legale senza essere sotto scacco: patta. |
| Sviluppo | Portare i pezzi su case attive. |
| Tattica | Mosse forzanti che portano a un guadagno concreto. |
| Tempo | Una mossa utile guadagnata o persa. |

# Soluzioni delle domande di autoverifica

**Capitolo 0.** 1: Axf7+. 2: No, non si arrocca sotto scacco. 3: Nel matto il re è sotto scacco senza parate; nello stallo non è sotto scacco ma non ci sono mosse legali, ed è patta.

**Capitolo 1.** 1: In punti è pari (3 contro 3); dipende dalla posizione. 2: No: un pedone vale 1 e il cavallo 3, quindi il cambio perde materiale anche con molti difensori. 3: 1.Txb4+ cattura l'alfiere non difeso, para lo scacco e dà a sua volta scacco.

**Capitolo 2.** 1: Scacchi, catture, minacce. 2: Non para la minaccia 4.Dxf7#. 3: Spingere un pedone davanti al re per creargli una casa di fuga.

**Capitolo 3.** 1: Nell'inchiodatura il pezzo di valore è dietro; nell'infilata è davanti. 2: Con uno che vale poco, spesso un pedone. 3: 1.Dd5+ (oppure 1.Dd8+): scacco e attacco alla torre a5.

**Capitolo 4.** 1: La donna non può controllare insieme tutte le case di fuga e la casa del re senza aiuto; per mattare un re serve il proprio re vicino. 2: I re uno di fronte all'altro con una sola casa in mezzo; chi non ha la mossa "ha l'opposizione". 3: 1.Ta8#.

**Capitolo 5.** 1: d4, e4, d5, e5. 2: Viene attaccata e si perdono tempi. 3: 2...Cc6.

**Capitolo 6.** 1: Per allenare il proprio giudizio. 2: Si sceglie da studiare l'errore più frequente. 3: Almeno 10 minuti più incremento, per esempio 15+10.

# Per approfondire

- FIDE, *Laws of Chess*, in vigore dal 1° gennaio 2023 (fide.com, Handbook): il regolamento ufficiale, in inglese.
- Lichess, database aperto di partite ed esercizi (database.lichess.org), licenza CC0.
- J. R. Capablanca, *Chess Fundamentals*, 1921: un classico sui principi e sui finali.
- I. Chernev, *Logical Chess: Move by Move*: partite commentate mossa per mossa.
