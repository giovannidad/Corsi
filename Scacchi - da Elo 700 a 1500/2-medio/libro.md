---
titolo: Scacchi, da Elo 700 a 1500
sottotitolo: Vedere le combinazioni (da 900 a 1200)
livello: Livello medio
data: dicembre 2026
lingua: it
---

# Come usare questo libro

Questo libro continua il livello base. Si rivolge a chi gioca intorno a 900, controlla scacchi, catture e minacce, conosce forchetta, inchiodatura, infilata e matto del corridoio e sa dare matto con donna e torre. Adesso il passo è un altro: trovare le **combinazioni**, cioè sequenze di mosse forzanti che portano a un risultato, e avere un piano per le prime mosse e per i finali di pedoni.

Al termine saprai:

1. riconoscere attacco di scoperta, scacco doppio, deviazione, adescamento ed eliminazione del difensore;
2. calcolare combinazioni forzanti di 2-3 mosse partendo dalle mosse candidate;
3. riconoscere i principali schemi di matto;
4. giocare un repertorio essenziale con il Bianco e con il Nero, spiegandone le idee;
5. applicare regola del quadrato, opposizione e case chiave;
6. scegliere quando cambiare i pezzi;
7. analizzare una partita prima da solo e poi con il computer.

**Come si studia.** Davanti a ogni diagramma cerca la soluzione per almeno tre minuti senza muovere i pezzi. Scrivi la variante che hai calcolato, poi confrontala con il testo. Il libro richiede 10-12 ore.

**Ripasso in breve.** Prima di ogni mossa: che cosa vuole l'avversario; scacchi, catture, minacce; controllo della mossa scelta. Valori: pedone 1, cavallo e alfiere 3, torre 5, donna 9. Un pezzo è in presa se può essere catturato con guadagno.

# 1. Le mosse candidate

In questo capitolo trasformi il controllo del livello base in un metodo di calcolo.

## Perché ci interessa

Molti giocatori calcolano la prima mossa che viene in mente, la seguono per qualche passo e la giocano. Se esisteva una mossa migliore, non l'hanno nemmeno guardata. Il calcolo comincia prima: dalla lista.

## Il metodo

Una **mossa candidata** è una mossa che merita di essere calcolata. Il metodo è:

1. **Fai la lista** di due o quattro candidate, cominciando da scacchi, catture e minacce.
2. **Calcola ciascuna** per intero, una alla volta.
3. Per ogni mossa tua cerca **la risposta migliore** dell'avversario, non quella che speri.
4. **Fermati** quando la posizione è tranquilla, cioè non ci sono più scacchi e catture importanti, e valuta il materiale.
5. **Scegli** e ricontrolla.

## Esempio svolto

![Il Bianco ha donna e torre sulla colonna e.](diagrammi/cff5760042.svg)

*Tocca al Bianco. Il Bianco ha donna e torre sulla colonna e.*

**Candidate.** L'unico scacco è Dxe8+; l'altra cattura è la stessa mossa. Le minacce tranquille vengono dopo.

**Calcolo.** 1.Dxe8+ sembra assurdo: la donna (9) prende una torre (5) difesa. Ma dopo 1...Txe8, che è forzata, arriva 2.Txe8# perché il re nero è chiuso dai suoi pedoni.

**Lezione.** La mossa che "sembra perdere materiale" va calcolata comunque, se è uno scacco. La casa e8 era attaccata due volte (donna e torre) e difesa una volta sola.

> **Attenzione.** L'errore più comune nel calcolo è dimenticare le **mosse intermedie**: prima di riprendere, l'avversario può avere uno scacco o una minaccia più forte. A ogni passo chiediti di nuovo: scacchi, catture, minacce.

## Riepilogo

- Prima la lista, poi il calcolo.
- Si calcola contro la risposta migliore.
- Ci si ferma in una posizione tranquilla.
- Gli scacchi si guardano tutti, anche quelli assurdi.

## Domande di autoverifica

1. Che cos'è una mossa candidata?
2. Quando si interrompe il calcolo di una variante?
3. Che cos'è una mossa intermedia?

# 2. Tattica combinata

In questo capitolo impari cinque motivi che si trovano dietro la maggior parte delle combinazioni.

## Perché ci interessa

Oltre i 900 gli avversari lasciano meno pezzi in presa. Il materiale si guadagna creando le condizioni: aprendo una linea, spostando un difensore, attirando il re.

## Attacco di scoperta

Nell'**attacco di scoperta** un pezzo si sposta e apre la linea di un altro. Il pezzo che si muove è libero di fare una seconda minaccia.

![La torre d1 guarda la donna attraverso l'alfiere.](diagrammi/9260f35384.svg)

*Tocca al Bianco. La torre d1 guarda la donna attraverso l'alfiere.*

L'alfiere lascia la colonna d dando scacco da g6. Il Nero deve occuparsi del re, e la torre prende la donna. Anche l'interposizione della donna non salva: perde comunque materiale decisivo.

## Scacco doppio

Lo **scacco doppio** è lo scacco dato da due pezzi insieme, sempre tramite una scoperta. È la forma più violenta di attacco: non si possono catturare né parare entrambi, quindi **il re deve muovere**.

Ecco una miniatura celebre, Réti-Tartakower, Vienna 1910: 1.e4 c6 2.d4 d5 3.Cc3 dxe4 4.Cxe4 Cf6 5.Dd3 e5 6.dxe5 Da5+ 7.Ad2 Dxe5 8.O-O-O Cxe4.

![Posizione dopo 8...Cxe4.](diagrammi/9b6b70eabe.svg)

*Tocca al Bianco. Posizione dopo 8...Cxe4.*

9.Dd8+!! Rxd8 10.Ag5++. L'alfiere dà scacco e scopre la torre d1. Se 10...Rc7 11.Ad8#; se 10...Re8 11.Td8#. Il sacrificio di donna è un **adescamento**: ha portato il re dove lo scacco doppio lo aspettava.

## Deviazione ed eliminazione del difensore

La **deviazione** costringe un pezzo avversario a lasciare un compito. L'**eliminazione del difensore** lo cattura o lo cambia. In entrambi i casi la domanda è: **che cosa sta difendendo quel pezzo?**

Nell'esempio del capitolo 1, il Bianco ha eliminato la torre e8 e ha attirato l'altra nella stessa casa, dove è stata catturata con matto.

## Adescamento

L'**adescamento** obbliga un pezzo, spesso il re, ad andare su una casa dove subirà un colpo.

![Il cavallo vorrebbe arrivare in f7.](diagrammi/09a4b577be.svg)

*Tocca al Bianco. Il cavallo vorrebbe arrivare in f7.*

Il calcolo: 1.Th8+ è uno scacco; l'unica risposta è 1...Rxh8. Ora 2.Cf7+ fa forchetta su re e donna. Dopo 2...Rg8 3.Cxd8 il Bianco ha dato una torre e preso una donna.

## Come allenare l'occhio

| Se vedi… | Chiediti… |
|---|---|
| Due tuoi pezzi sulla stessa linea del bersaglio | C'è una scoperta? |
| Un pezzo che difende due cose | Posso deviarlo? |
| Un re con poche case | C'è uno scacco che lo attira? |
| Una donna o una torre senza difensori | C'è una forchetta o un'infilata? |

## Riepilogo

- Scoperta: si apre una linea e si fa una seconda minaccia.
- Scacco doppio: il re deve muovere.
- Deviazione ed eliminazione tolgono un difensore.
- L'adescamento porta il bersaglio nel punto giusto.

## Domande di autoverifica

1. Perché contro uno scacco doppio non si può interporre un pezzo?
2. Qual è la differenza tra deviazione ed eliminazione del difensore?
3. Trova come il Bianco guadagna la donna.

![La torre d1 guarda la donna attraverso l'alfiere.](diagrammi/7cac9f51fd.svg)

*Tocca al Bianco. La torre d1 guarda la donna attraverso l'alfiere.*

# 3. Gli schemi di matto

In questo capitolo impari a riconoscere figure di matto che ritornano di continuo.

## Perché ci interessa

Chi conosce la figura finale calcola a ritroso: sa dove devono stare i pezzi e cerca il modo di portarceli.

## Matto affogato

Nel **matto affogato** un cavallo matta un re soffocato dai propri pezzi. La combinazione classica che lo produce è nota come eredità di Philidor.

![Il Bianco matta in quattro mosse.](diagrammi/46bd5fe093.svg)

*Tocca al Bianco. Il Bianco matta in quattro mosse.*

1.Cf7+ Rg8 2.Ch6++ (scacco doppio di cavallo e donna) Rh8 3.Dg8+!! Txg8 4.Cf7#. La donna costringe la torre a chiudere l'ultima casa del re.

## Matto arabo

![Torre e cavallo contro il re nell'angolo.](diagrammi/c6c4c1a642.svg)

*Tocca al Bianco. Torre e cavallo contro il re nell'angolo.*

1.Th7#. Il cavallo in f6 protegge la torre e controlla g8.

## Matto di Anastasia

![Il cavallo e7 toglie g6 e g8.](diagrammi/4b9d19f1a5.svg)

*Tocca al Bianco. Il cavallo e7 toglie g6 e g8.*

1.Th3#. Il re è sulla colonna h, chiuso dal proprio pedone g7.

## Donna e alfiere sulla stessa diagonale

![La donna è sostenuta dall'alfiere.](diagrammi/c6f96ebe46.svg)

*Tocca al Bianco. La donna è sostenuta dall'alfiere.*

1.Dxh7#. La donna sta accanto al re ed è protetta dall'alfiere d3: il re non può catturarla.

## Riconoscere la figura

| Schema | Pezzi | Segnale |
|---|---|---|
| Corridoio | Torre o donna | Pedoni dell'arrocco intatti, ultima traversa sguarnita |
| Affogato | Cavallo (con donna) | Re circondato dai propri pezzi |
| Arabo | Torre e cavallo | Re nell'angolo |
| Anastasia | Torre e cavallo | Re sul bordo, cavallo in e7 |
| Donna e alfiere | Donna, alfiere | Diagonale verso h7 (o h2) aperta |

> **In pratica.** Quando il re avversario ha al massimo una casa di fuga, cerca tutti gli scacchi, anche quelli che sacrificano materiale.

## Riepilogo

- Uno schema di matto è una figura finale che si ripete.
- Si parte dalla figura e si calcola a ritroso.
- h7 e h2 sono bersagli tipici dopo l'arrocco corto.

## Domande di autoverifica

1. Quale pezzo dà il matto affogato?
2. Che cosa fa il cavallo nel matto arabo?
3. In quale schema il re è chiuso dal proprio pedone g7 e matto lungo la colonna h?

# 4. Un repertorio essenziale

In questo capitolo scegli che cosa giocare nelle prime mosse e impari le idee, non solo l'ordine.

## Perché ci interessa

Un **repertorio** è l'insieme delle aperture che giochi abitualmente. Ripetendo poche aperture arrivi a posizioni note, risparmi tempo e impari i piani.

## Con il Bianco: la Partita Italiana calma

1.e4 e5 2.Cf3 Cc6 3.Ac4 Ac5 4.c3 Cf6 5.d3 d6 6.O-O O-O

![La posizione dopo 6...O-O.](diagrammi/965574c254.svg)

*Tocca al Bianco. La posizione dopo 6...O-O.*

Le idee del Bianco:

- **c3** prepara d4 e dà una ritirata all'alfiere;
- **Te1** sostiene e4;
- il cavallo di b1 fa il giro **Cbd2-f1-g3**;
- **d4** si gioca quando i pezzi sono pronti.

Se il Nero gioca 3...Cf6, rispondi con 4.d3 e segui lo stesso schema. Contro le altre risposte a 1.e4 usa per ora i principi: 2.Cf3, sviluppo, arrocco; le idee specifiche sono al livello avanzato.

## Con il Nero contro 1.e4: 1...e5

Dopo 1.e4 e5 2.Cf3 Cc6:

| Mossa del Bianco | Risposta consigliata | Idea |
|---|---|---|
| 3.Ac4 (Italiana) | 3...Ac5 | sviluppo simmetrico, poi ...Cf6 e ...d6 |
| 3.Ab5 (Spagnola) | 3...a6 4.Aa4 Cf6 | scacciare o interrogare l'alfiere, poi ...Ae7 e arrocco |
| 3.d4 (Scozzese) | 3...exd4 4.Cxd4 Cf6 | attaccare subito e4 |
| 2.Cc3 (al posto di 2.Cf3) | 2...Cf6 | sviluppo e controllo di d5 ed e4 |

![Spagnola dopo 5...Ae7: il Nero è pronto ad arroccare.](diagrammi/90689c0aea.svg)

*Tocca al Bianco. Spagnola dopo 5...Ae7: il Nero è pronto ad arroccare.*

## Con il Nero contro 1.d4: il Gambetto di donna rifiutato

1.d4 d5 2.c4 e6 3.Cc3 Cf6 4.Ag5 Ae7 5.e3 O-O 6.Cf3 h6 7.Ah4

![La posizione dopo 7.Ah4.](diagrammi/58a4774727.svg)

*Tocca al Nero. La posizione dopo 7.Ah4.*

Il Nero tiene un pedone in d5, sviluppa con calma e prepara ...b6 e ...Ab7 per liberare l'alfiere di c8, che è il suo pezzo difficile. Le spinte liberatorie sono ...c5 o, più tardi, ...e5.

> **Approfondimento.** Nella posizione dopo 1.d4 d5 2.c4 e6 3.Cc3 Cf6 4.Ag5 Cbd7 5.cxd5 exd5 c'è una trappola nota. Se il Bianco prende il pedone con 6.Cxd5??, segue 6...Cxd5! 7.Axd8 Ab4+ 8.Dd2 Axd2+ 9.Rxd2 Rxd8 e il Nero ha un pezzo in più. Il cavallo f6 sembrava inchiodato, ma l'inchiodatura era solo relativa.

![La trappola: il pedone d5 sembra gratis.](diagrammi/ee8257b21a.svg)

*Tocca al Bianco. La trappola: il pedone d5 sembra gratis.*

## Come studiare un'apertura

1. Gioca le mosse sulla scacchiera spiegando ogni scelta a voce.
2. Dopo ogni partita, trova il primo momento in cui sei uscito dal repertorio.
3. Chiediti se hai rispettato centro, sviluppo e sicurezza del re.
4. Aggiungi una sola riga al tuo quaderno.

## Riepilogo

- Poche aperture, ripetute.
- Italiana col Bianco; 1...e5 e Gambetto di donna rifiutato col Nero.
- Si studiano le idee: quali case, quali spinte, quale pezzo è difficile.
- Se l'avversario devia, valgono i principi.

## Domande di autoverifica

1. A che cosa serve c3 nella Partita Italiana?
2. Qual è il pezzo difficile del Nero nel Gambetto di donna rifiutato?
3. Che cosa gioca il Nero contro 3.d4 nella Scozzese?

# 5. I finali di pedoni

In questo capitolo impari a decidere chi vince quando restano solo re e pedoni.

## Perché ci interessa

Ogni cambio di pezzi porta più vicino a un finale di pedoni. Se non sai valutarlo, non puoi decidere se cambiare. E qui un solo tempo cambia il risultato.

## La regola del quadrato

Immagina un quadrato con un lato che va dal pedone alla casa di promozione. Se il re avversario, quando tocca a lui, è dentro il quadrato o può entrarci, raggiunge il pedone.

![Il quadrato del pedone a4 va da a4 a e8.](diagrammi/8da02ad47f.svg)

*Tocca al Bianco. Il quadrato del pedone a4 va da a4 a e8.*

Il re nero è in f4, fuori dal quadrato. 1.a5 e il pedone non si ferma: il nuovo quadrato va da a5 a d8, e il re non può entrarci in tempo. Se toccasse al Nero, 1...Re5 entrerebbe nel quadrato.

## L'opposizione e le case chiave

Le **case chiave** di un pedone sono quelle che, occupate dal proprio re, garantiscono la promozione. Per un pedone in e2, fino a che il pedone è nella propria metà campo, sono le tre case due traverse davanti: d4, e4, f4.

![I re sono in opposizione e tocca al Bianco.](diagrammi/890346ffbe.svg)

*Tocca al Bianco. I re sono in opposizione e tocca al Bianco.*

Il re bianco è già su una casa chiave, quindi vince. L'opposizione però ce l'ha il Nero, perché tocca al Bianco: il modo più istruttivo di riprenderla è la mossa di riserva 1.e3!, dopo la quale il Nero deve cedere il passo e il re bianco avanza da un lato. Vincono anche 1.Rd4 e 1.Rf4, che restano sulle case chiave.

Confronta con la posizione seguente, dove il pedone è già in e3.

![Re fuori dalle case chiave, nessuna mossa di riserva: patta.](diagrammi/06bf18594e.svg)

*Tocca al Bianco. Re fuori dalle case chiave, nessuna mossa di riserva: patta.*

Le case chiave del pedone e3 sono d5, e5 e f5, e il Bianco non riesce a occuparle se il Nero si difende bene.

## Quando è patta

![Stallo: la partita è patta.](diagrammi/979620d07b.svg)

*Tocca al Nero. Stallo: la partita è patta.*

Con il pedone di torre (colonna a o h) il re difensore che raggiunge l'angolo di promozione pareggia: non si riesce a scacciarlo senza stallo.

> **Attenzione.** Regola pratica per chi difende: resta davanti al pedone e, quando devi arretrare, arretra in linea retta, per poter riprendere l'opposizione.

## Lo sfondamento

![Tre pedoni contro tre, ma i tuoi sono più avanzati.](diagrammi/9730c12531.svg)

*Tocca al Bianco. Tre pedoni contro tre, ma i tuoi sono più avanzati.*

1.b6! Se 1...axb6 2.c6! bxc6 3.a6 e il pedone va a donna. Se 1...cxb6 2.a6! bxa6 3.c6 con lo stesso esito. I re sono troppo lontani per intervenire.

## Il pedone passato

Un **pedone passato** non ha pedoni avversari davanti a sé, né sulla sua colonna né su quelle vicine. Più è avanzato, più vale. Un pedone passato **lontano** dagli altri attira il re avversario e lascia al tuo libero di raccogliere il resto.

## Riepilogo

- Regola del quadrato per la corsa dei pedoni.
- Il re va davanti al pedone, sulle case chiave.
- L'opposizione si guadagna spesso con una mossa di pedone di riserva.
- Pedone di torre: spesso patta.
- Il pedone passato lontano è un'arma.

## Domande di autoverifica

1. Che cos'è il quadrato del pedone?
2. Quali sono le case chiave di un pedone in e2?
3. Perché 1.e3 è la mossa giusta nel diagramma dell'opposizione?

# 6. Cambiare o no

In questo capitolo impari a scegliere quando semplificare.

## Perché ci interessa

Avere un pezzo in più non vince da solo. Si vince trasformando il vantaggio in una posizione facile, di solito con i cambi giusti.

## Le regole pratiche

| Situazione | Di solito conviene |
|---|---|
| Hai materiale in più | cambiare i **pezzi** |
| Hai materiale in meno | cambiare i **pedoni** |
| Il tuo re è attaccato | cambiare i pezzi attaccanti, soprattutto le donne |
| Stai attaccando | tenere i pezzi |
| Hai poco spazio | cambiare qualche pezzo |
| Il tuo alfiere è chiuso dai tuoi pedoni | cambiarlo |

Sono tendenze, non leggi. Prima di un cambio chiediti: **che finale resta, e chi lo vince?**

## Entrare in un finale di pedoni

![Il Bianco ha un pedone in più.](diagrammi/7150a04fc3.svg)

*Tocca al Bianco. Il Bianco ha un pedone in più.*

1.Txd8+ Rh7 lascia un finale di pedoni con un pedone passato lontano sulla colonna a: il re nero dovrà fermarlo, e quello bianco andrà a prendere i pedoni sull'altra ala. Il cambio è calcolabile, perché nel finale non ci sono sorprese di torre.

## Pezzi buoni e pezzi cattivi

Un **alfiere cattivo** ha i propri pedoni sul suo stesso colore e si muove poco. Un **cavallo buono** ha una casa stabile, protetta da un pedone, da cui nessun pedone avversario può scacciarlo. Quando cambi, cerca di dare il tuo pezzo peggiore per il suo pezzo migliore: conta l'attività, non solo il valore.

## Riepilogo

- In vantaggio, cambia pezzi e conserva pedoni.
- In svantaggio, cambia pedoni.
- Prima del cambio, guarda il finale che resta.
- Dai il pezzo passivo, tieni quello attivo.

## Domande di autoverifica

1. Sei un cavallo avanti: cambi i pezzi o i pedoni?
2. Che cos'è un alfiere cattivo?
3. Quale domanda ti fai prima di cambiare l'ultima torre?

# 7. Imparare dalle proprie partite

In questo capitolo dai un metodo all'analisi.

## Perché ci interessa

Le tue partite mostrano esattamente che cosa ti manca. Nessun libro lo sa meglio.

## L'analisi in quattro passi

1. **A caldo, da solo.** Segna i tre momenti in cui hai esitato. Per ciascuno scrivi le candidate che avevi considerato.
2. **Cerca il punto di svolta.** Dopo quale mossa il risultato è cambiato?
3. **Con il computer.** Confronta. Guarda soprattutto le mosse che cambiano nettamente la valutazione, non le piccole differenze.
4. **Traduci in parole.** "Ho perso perché non ho visto la scoperta" è utile; "la macchina preferiva Tc1" non lo è.

La valutazione del computer è espressa in pedoni: +1,5 significa che il Bianco sta meglio come se avesse un pedone e mezzo in più. Un valore preceduto da un segno di matto indica un matto forzato.

## Il registro, seconda versione

| Mossa | Che cosa pensavo | Che cosa c'era | Motivo |
|---|---|---|---|
| 18.Cd2 | tolgo il cavallo attaccato | 18...Axh2+ vinceva un pedone | scoperta |

## La settimana tipo (5-6 ore)

| Attività | Quanto |
|---|---|
| Tattica per tema | 20 minuti, 5 giorni |
| Partite 15+10 | 3 a settimana |
| Analisi | 20 minuti a partita |
| Repertorio | 1 ora |
| Finali di pedoni contro il computer | 30 minuti |

## Sei pronto per il livello avanzato?

Sì, se risolvi la maggior parte delle combinazioni in due mosse, vinci i finali di re e pedone contro re quando sono vinti, e superi il test.

## Riepilogo

- Prima da solo, poi col computer.
- Si cerca la causa, non la mossa perfetta.
- Il registro indica che cosa studiare.

## Domande di autoverifica

1. Perché annotare le candidate che avevi considerato?
2. Che cosa indica una valutazione di -3?
3. Quale frase nel registro è più utile: il nome della mossa migliore o il motivo dell'errore?

# Esercizi di riepilogo

Cerca ogni soluzione per intero prima di controllare in fondo al libro.

**Esercizio 1.** Il Bianco matta in una mossa.

![Guarda la colonna e.](diagrammi/1af275e1e9.svg)

*Tocca al Bianco. Guarda la colonna e.*

**Esercizio 2.** Il Bianco guadagna la donna.

![Cerca una forchetta.](diagrammi/69c794fb0a.svg)

*Tocca al Bianco. Cerca una forchetta.*

**Esercizio 3.** Il Bianco guadagna la donna in un altro modo.

![Re e donna sono sulla stessa traversa.](diagrammi/2d50884cd0.svg)

*Tocca al Bianco. Re e donna sono sulla stessa traversa.*

**Esercizio 4.** Il Bianco matta in una mossa.

![Il re è soffocato.](diagrammi/7638a78c2d.svg)

*Tocca al Bianco. Il re è soffocato.*

**Esercizio 5.** Il re nero riesce a fermare il pedone?

![Usa la regola del quadrato.](diagrammi/79b23c8794.svg)

*Tocca al Nero. Usa la regola del quadrato.*

# Glossario

| Termine | Significato |
|---|---|
| Adescamento | Obbligare un pezzo ad andare su una casa sfavorevole. |
| Alfiere cattivo | Alfiere ostacolato dai propri pedoni. |
| Attacco di scoperta | Attacco aperto dallo spostamento di un altro pezzo. |
| Case chiave | Case che, occupate dal re, assicurano la promozione. |
| Combinazione | Sequenza di mosse forzanti con un risultato. |
| Deviazione | Allontanare un pezzo da un compito. |
| Mossa candidata | Mossa che merita di essere calcolata. |
| Mossa intermedia | Mossa forzante inserita prima di quella attesa. |
| Opposizione | Re di fronte con una casa in mezzo; l'ha chi non deve muovere. |
| Pedone passato | Senza pedoni avversari davanti o sulle colonne vicine. |
| Repertorio | Le aperture che si giocano abitualmente. |
| Scacco doppio | Scacco di due pezzi insieme. |
| Sfondamento | Sacrificio di pedoni per crearne uno passato. |

# Soluzioni delle domande di autoverifica

**Capitolo 1.** 1: Una mossa che merita di essere calcolata. 2: Quando non ci sono più scacchi o catture importanti. 3: Una mossa forzante giocata prima di quella che ci si aspettava.

**Capitolo 2.** 1: Gli scacchi sono due, da direzioni diverse: un solo pezzo non li ferma entrambi. 2: La deviazione sposta il difensore, l'eliminazione lo toglie dalla scacchiera. 3: 1.Axh7+ Rxh7 2.Txd5: l'alfiere scopre la torre e dà scacco, poi la torre prende la donna.

**Capitolo 3.** 1: Il cavallo. 2: Protegge la torre e controlla una casa di fuga. 3: Il matto di Anastasia.

**Capitolo 4.** 1: Prepara d4 e offre una ritirata all'alfiere. 2: L'alfiere di c8. 3: 3...exd4 e, dopo 4.Cxd4, 4...Cf6.

**Capitolo 5.** 1: Il quadrato di lato dal pedone alla casa di promozione. 2: d4, e4, f4. 3: Passa il turno al Nero, che deve abbandonare l'opposizione (vincono anche Rd4 e Rf4).

**Capitolo 6.** 1: I pezzi. 2: Un alfiere con i propri pedoni sul suo colore. 3: Il finale che resta è vinto, pari o perso?

**Capitolo 7.** 1: Per capire se l'errore è nella lista o nel calcolo. 2: Il Nero sta meglio, come con tre pedoni di vantaggio. 3: Il motivo dell'errore.

**Esercizi di riepilogo.** 1: 1.Dxe8#. 2: 1.Ce7+ e 2.Cxc8. 3: 1.Ta4+ e, mosso il re, 2.Txh4. 4: 1.Cf7#. 5: No. Il quadrato del pedone h5 va da e5 a h8 e il re nero, anche muovendo per primo, non può entrarvi.

# Per approfondire

- J. Silman, *Il libro completo dei finali: da principiante a maestro di scacchi*, Prisma, 2010.
- I. Chernev, *Logical Chess: Move by Move*.
- J. R. Capablanca, *Chess Fundamentals*, 1921.
- Lichess, database aperto di partite ed esercizi (database.lichess.org), licenza CC0: esercizi divisi per tema.
