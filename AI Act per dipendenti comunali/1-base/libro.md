---
titolo: L'AI Act nel Comune
sottotitolo: Le basi per usare l'intelligenza artificiale in modo corretto
livello: Livello base
autore: Giovanni D'Addabbo
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo libro è scritto per tutte le persone che lavorano in un Comune: chi sta allo sportello anagrafe, chi istruisce le pratiche edilizie, l'assistente sociale, l'agente di polizia locale, chi lavora in ragioneria o in segreteria. Non servono conoscenze di diritto né di informatica: ogni termine tecnico è spiegato la prima volta che compare ed è raccolto nel glossario finale.

## Che cosa saprai fare alla fine
Al termine del livello base saprai:

1. distinguere, tra gli strumenti in uso nel Comune, quelli che sono sistemi di intelligenza artificiale da quelli che non lo sono, usando il criterio dell'inferenza;
2. spiegare con parole tue perché l'Unione europea ha scelto un regolamento basato sul rischio e descrivere i quattro livelli di rischio con un esempio ciascuno;
3. riconoscere in un caso concreto una pratica vietata;
4. riconoscere gli ambiti ad alto rischio più frequenti in un Comune;
5. distinguere il ruolo del fornitore da quello del deployer e spiegare perché il Comune è di norma deployer;
6. descrivere gli obblighi di trasparenza verso il cittadino;
7. usare l'IA generativa in ufficio in modo sicuro: quali dati non inserire, come verificare ciò che produce, perché la decisione e la responsabilità restano tue.

## Come è organizzato
Il capitolo 0 spiega in due pagine che cos'è un regolamento europeo. I capitoli 1-6 costruiscono i concetti fondamentali dell'**AI Act**, il Regolamento (UE) 2024/1689 sull'intelligenza artificiale. Il capitolo 7 è il più pratico: come usare gli strumenti di IA generativa nel lavoro di ogni giorno. Il capitolo 8 dice chi controlla e da quando valgono le regole.

Ogni capitolo si apre con gli obiettivi e con un caso concreto, si chiude con un riepilogo e con alcune domande di autoverifica. Le soluzioni sono in fondo al libro. I riquadri segnalano gli errori frequenti (**Attenzione**), esempi brevi (**Esempio**) e indicazioni per il lavoro (**In pratica**).

## Quanto tempo serve
Il corso in aula dura circa 6 ore. Per lo studio individuale calcola 4-5 ore di lettura e un'ora per le domande di autoverifica.

## Una precisazione importante
Le norme sono aggiornate all'8 dicembre 2026. Nel 2026 l'AI Act è stato modificato dal Regolamento (UE) 2026/1744, detto **Digital Omnibus sull'IA**, che ha spostato alcune scadenze: il libro tiene conto di queste modifiche. Il libro è uno strumento di formazione, non un parere legale: per i casi concreti del tuo ufficio rivolgiti al responsabile del servizio, al Responsabile per la transizione al digitale o al Responsabile della protezione dei dati del Comune.

# 0. Le fonti in due pagine

## In questo capitolo
- Distinguere un regolamento europeo da una direttiva.
- Capire che cosa significa che l'AI Act è "direttamente applicabile" anche al Comune.

## Perché ci interessa
Una collega dice: "L'AI Act è una legge europea, quindi finché lo Stato italiano non lo recepisce a noi non si applica". È vero? No, e capire perché è il primo passo per leggere tutto il resto.

## Regolamento e direttiva
L'Unione europea produce norme di vari tipi. Le due più importanti sono il regolamento e la direttiva (art. 288 del Trattato sul funzionamento dell'Unione europea).

| | Regolamento | Direttiva |
|---|---|---|
| Che cosa vincola | Tutto il suo contenuto | Il risultato da raggiungere |
| Serve una legge nazionale? | No: si applica così com'è | Sì: ogni Stato la "recepisce" con una propria legge |
| Effetto | Regole uguali in tutti gli Stati | Regole simili, ma con differenze nazionali |
| Esempio | GDPR (protezione dei dati), AI Act | Direttiva sulle pratiche commerciali sleali |

Un **regolamento** è **direttamente applicabile**: vale in tutti gli Stati membri dal giorno indicato nel testo, senza bisogno di una legge italiana che lo "trasformi". Vincola le imprese, i cittadini e anche le pubbliche amministrazioni, quindi il Comune.

> **Attenzione.** Il fatto che l'Italia abbia approvato una propria legge sull'IA (la L. 132/2025, che vedremo) non significa che l'AI Act sia stato "recepito". La legge italiana non ripete l'AI Act: lo affianca, regolando gli aspetti lasciati agli Stati (per esempio chi vigila) e alcuni temi nazionali (per esempio l'uso dell'IA nella pubblica amministrazione). La stessa L. 132/2025 dice che va interpretata e applicata in conformità all'AI Act (art. 1, comma 2).

## Perché proprio un regolamento
L'Unione ha scelto il regolamento perché i sistemi di IA si vendono e si usano in tutto il mercato europeo. Ventisette regole diverse avrebbero creato confusione per chi li produce e tutele diverse per i cittadini a seconda del Paese. Con un regolamento le regole sono le stesse a Bari, a Lione e a Varsavia.

## Dove si trova il testo
Il testo ufficiale, in italiano, si trova su **EUR-Lex**, il sito della legislazione europea: Regolamento (UE) 2024/1689. Le leggi italiane si trovano su **Normattiva**. Quando leggi un articolo citato in un documento, controlla sempre la versione vigente: l'AI Act è già stato modificato nel 2026.

## Come si legge una citazione
"Art. 26, par. 7" significa: articolo 26, paragrafo 7 (nelle norme europee i commi si chiamano paragrafi). "Allegato III, punto 5, lettera a)" indica una voce di un elenco allegato al regolamento. Nelle leggi italiane si parla invece di "comma": "L. 132/2025, art. 14, comma 2".

## Riepilogo
- Il regolamento europeo è direttamente applicabile: non serve una legge di recepimento.
- La direttiva vincola sul risultato e va recepita da ogni Stato.
- L'AI Act è un regolamento: vale anche per il Comune.
- La L. 132/2025 affianca l'AI Act, non lo sostituisce.

## Domande di autoverifica
1. Una collega sostiene che l'AI Act non si applica al Comune finché non c'è una legge italiana di recepimento. Che cosa le rispondi?
2. Perché l'Unione ha scelto la forma del regolamento per regolare l'IA?
3. Che cosa indica la citazione "Allegato III, punto 4"?

# 1. Che cos'è un sistema di IA

## In questo capitolo
- Conoscere la definizione di sistema di IA dell'AI Act.
- Usare il criterio dell'inferenza per decidere se uno strumento è un sistema di IA.
- Riconoscere esempi tipici in un Comune.

## Perché ci interessa
Nell'ufficio protocollo del Comune arriva un nuovo software che legge le PEC in entrata e propone a quale ufficio assegnarle. Il collega dei servizi sociali usa un foglio di calcolo che, inseriti ISEE e numero di figli, calcola automaticamente il punteggio per un contributo. Lo sportello online ha un assistente virtuale che risponde alle domande dei cittadini. Quali di questi strumenti sono "intelligenza artificiale" per la legge? La risposta decide se si applicano le regole dell'AI Act.

## L'idea intuitiva
Nel linguaggio comune "intelligenza artificiale" è un'espressione vaga: si usa per un robot, per un'app che ritocca le foto, per qualunque software "che sembra furbo". La legge non può essere vaga: deve dire con precisione che cosa regola. Per questo l'AI Act contiene una definizione.

L'idea di fondo è questa: un software tradizionale esegue istruzioni scritte una per una da una persona ("se l'ISEE è inferiore a 10.000 euro, assegna 5 punti"). Un sistema di IA, invece, ha **imparato** dai dati o ha **ricavato** da solo il modo di arrivare al risultato: nessuno ha scritto tutte le regole che usa.

## La definizione
L'art. 3, punto 1, dell'AI Act definisce il **sistema di IA** come un sistema automatizzato progettato per funzionare con livelli di autonomia variabili, che può presentare adattabilità dopo la diffusione e che, per obiettivi espliciti o impliciti, **deduce dall'input che riceve come generare output** quali previsioni, contenuti, raccomandazioni o decisioni che possono influenzare ambienti fisici o virtuali.

Smontiamola nei suoi elementi.

| Elemento | Che cosa vuol dire | Esempio |
|---|---|---|
| Sistema automatizzato | Funziona su macchine, cioè è software (eventualmente dentro un dispositivo) | Un programma, un'app, una telecamera "intelligente" |
| Autonomia variabile | Funziona con un certo grado di indipendenza dall'intervento umano | Propone l'assegnazione senza che qualcuno la calcoli |
| Adattabilità (eventuale) | Può continuare a imparare dopo l'installazione; non è obbligatorio | Un filtro antispam che migliora con l'uso |
| Obiettivi espliciti o impliciti | Ha uno scopo, dichiarato o ricavato dai dati | "Assegna la PEC all'ufficio giusto" |
| **Deduce dall'input come generare output** | È il cuore della definizione: l'**inferenza** | Dal testo della PEC ricava l'ufficio competente |
| Output | Previsioni, contenuti, raccomandazioni, decisioni | "Ufficio tributi, probabilità 92%" |
| Influenza ambienti | Il risultato ha effetti nel mondo reale o digitale | La PEC finisce su una scrivania invece che su un'altra |

## Il criterio decisivo: l'inferenza
L'elemento che fa la differenza è l'**inferenza**: la capacità del sistema di ricavare dall'input come produrre il risultato, perché ha imparato da esempi (apprendimento automatico) o perché ragiona su conoscenze codificate. Il considerando 12 dell'AI Act precisa che non sono sistemi di IA quelli basati su regole definite unicamente da persone fisiche per eseguire operazioni in modo automatico.

Quindi la domanda giusta non è "il software è complicato?" ma: **"le regole con cui arriva al risultato le ha scritte tutte una persona, oppure il sistema le ha ricavate dai dati?"**

> **Attenzione.** L'errore più frequente è pensare che "complesso" voglia dire "IA". Un gestionale con trecento regole scritte a mano è complesso, ma non è un sistema di IA. Un piccolo filtro antispam addestrato su esempi di posta indesiderata è semplice, ma è un sistema di IA.

## Esempi svolti
Torniamo ai tre strumenti del caso iniziale.

**Il foglio di calcolo per il contributo.** Calcola il punteggio con formule scritte dal collega: ISEE sotto una soglia, tanti punti; ogni figlio, tanti punti. Tutte le regole sono state scritte da una persona. *Non è un sistema di IA.* Attenzione: questo non significa che sia "libero da regole". Resta soggetto alle norme sul procedimento amministrativo e sulla protezione dei dati.

**Il software che smista le PEC.** È stato addestrato su migliaia di PEC già assegnate in passato e ha imparato a riconoscere quali parole e quali mittenti portano a quale ufficio. Nessuno ha scritto le regole che usa. *È un sistema di IA.*

**L'assistente virtuale dello sportello online.** Se risponde scegliendo tra frasi preimpostate in base a parole chiave fisse ("se il cittadino scrive 'carta d'identità', mostra la pagina X"), le regole sono scritte da persone: *non è un sistema di IA*. Se invece genera le risposte con un modello linguistico, cioè un sistema addestrato su grandi quantità di testo che compone frasi nuove, *è un sistema di IA*. Per sapere quale dei due casi hai davanti devi chiedere al fornitore o leggere la documentazione.

> **In pratica.** Quando nel tuo ufficio arriva un nuovo strumento "intelligente", la domanda da fare al fornitore o all'ufficio informatico è: "Il sistema è stato addestrato su dati o usa un modello di IA, oppure applica solo regole che avete scritto voi?". La risposta va scritta nella documentazione del Comune.

## Altri esempi dal Comune

| Strumento | È un sistema di IA? | Perché |
|---|---|---|
| Calcolatrice, foglio di calcolo con formule | No | Regole interamente scritte da persone |
| Termostato che accende il riscaldamento sotto i 19 °C | No | Una soglia fissa, nessuna inferenza |
| Riconoscimento automatico delle targhe (lettura dei caratteri) addestrato su immagini | Sì | Ha imparato a leggere i caratteri dagli esempi |
| Traduttore automatico per i cittadini stranieri | Sì | Modello addestrato su testi |
| Chatbot generativo (tipo ChatGPT, Copilot, Gemini, Claude) | Sì | Modello linguistico addestrato su testi |
| Software che segnala le pratiche "anomale" imparando dai casi passati | Sì | Inferenza dai dati storici |
| Modulo online che controlla che il codice fiscale sia scritto correttamente | No | Regola di controllo scritta da persone |

## L'IA generativa e i modelli per finalità generali
Una famiglia di sistemi di IA merita un nome a parte. L'**IA generativa** produce contenuti nuovi: testi, immagini, audio, video. Gli assistenti di scrittura e i chatbot che tutti conosciamo appartengono a questa famiglia.

Questi strumenti si basano su un **modello di IA per finalità generali** (spesso abbreviato in GPAI, dall'inglese *general-purpose AI*): un modello addestrato su enormi quantità di dati, capace di svolgere molti compiti diversi (scrivere, riassumere, tradurre, programmare) e che può essere integrato in tanti prodotti. L'AI Act regola questi modelli con regole specifiche per chi li sviluppa. Per chi li usa in ufficio contano soprattutto le regole che vedremo nei capitoli 6 e 7.

## Fuori dall'AI Act non vuol dire senza regole
Se uno strumento non è un sistema di IA, l'AI Act non si applica. Ma restano tutte le altre regole: il GDPR sulla protezione dei dati personali, la legge sul procedimento amministrativo (L. 241/1990), il Codice dell'amministrazione digitale, il codice di comportamento dei dipendenti pubblici.

> **Esempio.** Un algoritmo scritto a mano che stila una graduatoria per le case popolari non è un sistema di IA, ma i cittadini hanno comunque diritto di capire come funziona, e il Comune risponde dei suoi errori. Lo vedremo meglio al livello medio.

## Riepilogo
- L'AI Act definisce il sistema di IA all'art. 3, punto 1.
- Il criterio decisivo è l'inferenza: il sistema ricava dai dati come produrre il risultato.
- I sistemi basati solo su regole scritte da persone non sono sistemi di IA, anche se complessi.
- L'IA generativa produce contenuti e si basa su modelli per finalità generali.
- Ciò che resta fuori dall'AI Act resta soggetto alle altre norme.

## Domande di autoverifica
1. Un gestionale tributi applica 400 regole scritte dai programmatori su indicazione dell'ufficio. È un sistema di IA? Perché?
2. Un software di videosorveglianza riconosce automaticamente i veicoli che passano col rosso, dopo essere stato addestrato su migliaia di filmati. È un sistema di IA? Perché?
3. Che cos'è un modello di IA per finalità generali?
4. Se uno strumento non è un sistema di IA, il Comune può usarlo senza rispettare alcuna regola? Spiega.

# 2. Perché una legge sull'IA: l'approccio basato sul rischio

## In questo capitolo
- Spiegare perché l'Unione ha regolato l'IA.
- Descrivere i quattro livelli di rischio con un esempio ciascuno.

## Perché ci interessa
Nel 2020 nei Paesi Bassi è esploso lo scandalo dei sussidi per l'infanzia: per anni l'amministrazione fiscale aveva chiesto la restituzione dei sussidi a migliaia di famiglie, accusate ingiustamente di frode, anche sulla base di sistemi di analisi del rischio che penalizzavano, tra l'altro, chi aveva una doppia cittadinanza. Il caso ha portato alle dimissioni del governo nel gennaio 2021. È l'esempio più citato di ciò che l'AI Act vuole evitare: un'amministrazione pubblica che affida decisioni importanti a sistemi automatici opachi, senza controlli adeguati.

## I rischi dell'IA
L'IA porta grandi vantaggi: risposte più rapide ai cittadini, meno lavoro ripetitivo, analisi di grandi quantità di dati. Porta però anche rischi specifici:

- **errori su larga scala**: un errore umano riguarda una pratica, un errore di un sistema riguarda tutte le pratiche che tratta;
- **discriminazioni**: se i dati del passato contengono pregiudizi, il sistema li impara e li ripete (si parla di **bias**, cioè distorsione);
- **opacità**: spesso non è facile capire perché il sistema ha dato una certa risposta;
- **errori plausibili**: l'IA generativa può produrre testi convincenti ma falsi (le cosiddette **allucinazioni**);
- **sorveglianza e manipolazione**: alcune tecniche possono identificare le persone a distanza o influenzarne il comportamento.

## La scelta dell'AI Act: regolare l'uso, non la tecnologia
L'AI Act non vieta né autorizza "l'IA" in generale. Regola gli **usi**: lo stesso tipo di tecnologia può essere innocuo in un contesto e pericoloso in un altro. Un sistema che riconosce i volti per sbloccare il tuo telefono non è come uno che riconosce i volti dei passanti in piazza.

Per questo il regolamento segue un **approccio basato sul rischio**: più l'uso può danneggiare la salute, la sicurezza o i diritti fondamentali delle persone, più le regole sono severe.

## I quattro livelli di rischio
Si usa spesso l'immagine di una piramide. È una semplificazione utile, che correggeremo al livello medio: i livelli non sono sempre separati e uno stesso sistema può avere obblighi di più livelli insieme (per esempio un sistema ad alto rischio che dialoga con le persone ha anche obblighi di trasparenza).

| Livello | Che cosa comporta | Esempio |
|---|---|---|
| **Rischio inaccettabile** | Pratica vietata (art. 5) | Attribuire ai cittadini un "punteggio sociale" che li penalizza in ambiti scollegati |
| **Alto rischio** | Ammesso con obblighi stringenti (artt. 6 e seguenti) | Sistema che valuta chi ha diritto a un contributo sociale |
| **Rischio per la trasparenza** (spesso detto "limitato") | Obbligo di informare le persone (art. 50) | Chatbot che risponde ai cittadini |
| **Rischio minimo** | Nessun obbligo specifico dell'AI Act | Filtro antispam, correttore ortografico |

A questi si aggiungono le regole per i modelli di IA per finalità generali, che riguardano soprattutto chi li sviluppa.

> **Attenzione.** "Rischio minimo" non significa "nessuna regola". Anche per un filtro antispam valgono il GDPR e le altre norme. E per tutti i sistemi vale la regola sull'alfabetizzazione del personale (art. 4), che vediamo subito.

## L'alfabetizzazione in materia di IA
L'art. 4 dell'AI Act riguarda la **alfabetizzazione in materia di IA**: le competenze e le conoscenze che servono per usare i sistemi di IA in modo informato, conoscendone opportunità, rischi e possibili danni.

Il testo originale chiedeva a fornitori e deployer di garantire "nella misura del possibile" un livello sufficiente di alfabetizzazione del proprio personale. Il Digital Omnibus del 2026 lo ha riscritto: ora fornitori e deployer devono **adottare misure per sostenere lo sviluppo** dell'alfabetizzazione del personale, tenendo conto delle conoscenze, dell'esperienza e del contesto d'uso, senza però dover garantire un livello specifico per ogni persona. Commissione e Stati membri devono a loro volta sostenere questi sforzi.

Per il Comune la formazione resta comunque necessaria: la L. 132/2025 (art. 14, comma 3) chiede alle pubbliche amministrazioni di adottare misure tecniche, organizzative e **formative** per un uso responsabile dell'IA e per sviluppare le capacità del personale. Il d.lgs. 179/2026 (art. 40) affida inoltre al Ministro per la pubblica amministrazione il compito di definire, con linee guida, il quadro minimo di competenze sull'IA per il personale pubblico. Questo corso è una di quelle misure.

## Riepilogo
- L'IA porta vantaggi ma anche errori su larga scala, discriminazioni, opacità, allucinazioni.
- L'AI Act regola gli usi, non la tecnologia in sé.
- Quattro livelli: inaccettabile (vietato), alto rischio (obblighi), trasparenza (informare), minimo (nessun obbligo specifico).
- I livelli possono sommarsi; "minimo" non vuol dire "senza regole".
- Il Comune deve formare il personale: AI Act art. 4 e L. 132/2025 art. 14.

## Domande di autoverifica
1. Che cosa significa che l'AI Act regola gli usi e non la tecnologia? Fai un esempio.
2. A quale livello di rischio appartiene un correttore ortografico? E un sistema che decide chi ammettere a un contributo sociale?
3. Che cosa è cambiato con il Digital Omnibus nell'obbligo di alfabetizzazione dell'art. 4?
4. Che cos'è un bias?

# 3. Ciò che è vietato

## In questo capitolo
- Conoscere le pratiche di IA vietate dall'art. 5.
- Riconoscerle in casi concreti della vita di un Comune.

## Perché ci interessa
Un assessore propone: "Creiamo un indice di affidabilità dei cittadini: incrociamo multe non pagate, segnalazioni dei vicini e ritardi nei pagamenti TARI, e chi ha un punteggio basso passa in fondo alla graduatoria per il posto all'asilo nido". Sembra un'idea per premiare chi è in regola. In realtà, se realizzata con un sistema di IA, sarebbe una pratica vietata.

## Le pratiche vietate
Alcuni usi dell'IA sono considerati incompatibili con i valori dell'Unione e sono vietati del tutto, chiunque li metta in atto, Comune compreso. Sono elencati all'art. 5 e sono vietati dal **2 febbraio 2025**. Il Digital Omnibus ne ha aggiunti due, vietati dal **2 dicembre 2026**.

| Pratica vietata | In parole semplici | Esempio |
|---|---|---|
| Manipolazione (lett. a) | Tecniche subliminali o ingannevoli che alterano in modo significativo il comportamento e causano danni significativi | Un sistema che spinge le persone a decisioni dannose senza che se ne accorgano |
| Sfruttamento delle vulnerabilità (lett. b) | Approfittare dell'età, della disabilità o della situazione sociale o economica per alterare il comportamento, causando danni | Un'app che spinge anziani soli verso acquisti dannosi |
| Contenuti sessuali non consensuali (lett. b-bis, dal 2/12/2026) | Sistemi che generano o manipolano immagini, video o audio realistici di una persona identificabile in contesti sessuali senza il suo consenso libero, specifico, informato e inequivocabile | I cosiddetti *deepfake* sessuali |
| Materiale pedopornografico (lett. b-ter, dal 2/12/2026) | Sistemi che generano o manipolano materiale pedopornografico | |
| Punteggio sociale (lett. c) | Valutare o classificare le persone in base al comportamento sociale o alle caratteristiche personali, con trattamenti sfavorevoli in contesti scollegati o sproporzionati | L'"indice di affidabilità" del caso iniziale |
| Previsione di reati basata sulla sola profilazione (lett. d) | Valutare il rischio che una persona commetta un reato solo in base al profilo o ai tratti della personalità | "Questa persona, per età, quartiere e carattere, delinquerà" |
| Banche dati di volti da raccolta indiscriminata (lett. e) | Creare o ampliare banche dati di riconoscimento facciale raccogliendo immagini da internet o da telecamere senza un obiettivo mirato | Scaricare foto dai social per costruire un archivio di volti |
| Riconoscimento delle emozioni a scuola e al lavoro (lett. f) | Dedurre le emozioni delle persone sul luogo di lavoro o negli istituti di istruzione, salvo motivi medici o di sicurezza | Telecamere che misurano lo "stress" o la "motivazione" dei dipendenti allo sportello |
| Categorizzazione biometrica sensibile (lett. g) | Dedurre dai dati biometrici razza, opinioni politiche, appartenenza sindacale, convinzioni religiose, orientamento sessuale | Classificare le persone per origine etnica dalle foto |
| Identificazione biometrica remota "in tempo reale" per le forze dell'ordine (lett. h) | Riconoscere a distanza le persone in spazi pubblici, in diretta, a fini di polizia, salvo tre eccezioni strettissime | Telecamere in piazza che confrontano i volti dei passanti con una banca dati |

Alcuni termini usati nella tabella:

- **dati biometrici**: dati ricavati dalle caratteristiche fisiche, fisiologiche o comportamentali di una persona (volto, impronte digitali, voce, andatura);
- **identificazione biometrica remota**: riconoscere chi è una persona a distanza, senza la sua partecipazione attiva, confrontando i suoi dati biometrici con una banca dati;
- **profilazione**: trattamento automatico di dati personali per valutare aspetti di una persona, come il comportamento, l'affidabilità, la situazione economica (la definizione è quella del GDPR, art. 4, punto 4).

## Esempi svolti

**L'indice di affidabilità.** Il sistema valuterebbe i cittadini in base al loro comportamento (multe, pagamenti, segnalazioni) e li penalizzerebbe in un contesto scollegato (l'ammissione all'asilo nido, che con le multe non ha niente a che fare). È la pratica della lettera c): vietata. Il fatto che lo scopo sia "premiare chi è in regola" non cambia nulla.

**Le telecamere che misurano l'umore allo sportello.** Un fornitore propone telecamere che analizzano il volto dei dipendenti per misurare il loro livello di cortesia e stress, "per migliorare il servizio". Dedurre le emozioni sul luogo di lavoro è vietato (lettera f), salvo motivi medici o di sicurezza, che qui non ci sono.

**Il riconoscimento dei volti in piazza durante il mercato.** La polizia locale vorrebbe identificare in diretta i borseggiatori noti confrontando i volti dei passanti con un archivio. È identificazione biometrica remota in tempo reale in uno spazio pubblico a fini di polizia: vietata, salvo eccezioni molto ristrette (per esempio la ricerca di vittime di rapimento o la prevenzione di una minaccia imminente di attacco terroristico), che richiedono autorizzazione e una legge nazionale che le preveda. Il caso è approfondito al livello avanzato.

> **Attenzione.** Il divieto colpisce chiunque metta in atto la pratica: non solo chi produce il sistema, ma anche chi lo usa. Se il Comune usasse un sistema vietato, la responsabilità sarebbe anche del Comune.

> **In pratica.** Se ti viene proposto uno strumento che "valuta le persone", "legge le emozioni" o "riconosce i volti", fermati e segnala la proposta al responsabile del servizio prima di qualunque prova, anche gratuita.

## Riepilogo
- Le pratiche vietate sono elencate all'art. 5 e valgono dal 2 febbraio 2025.
- Dal 2 dicembre 2026 sono vietati anche i sistemi che generano deepfake sessuali non consensuali e materiale pedopornografico.
- Per un Comune i divieti più vicini sono il punteggio sociale, il riconoscimento delle emozioni sul lavoro e l'identificazione biometrica in tempo reale.
- Il divieto vale anche per chi usa il sistema, non solo per chi lo produce.

## Domande di autoverifica
1. Il Comune vuole un sistema di IA che riduca il punteggio nelle graduatorie per gli alloggi pubblici a chi ha ricevuto segnalazioni dai vicini per rumori molesti. È lecito? Perché?
2. Un sistema che analizza le espressioni degli studenti durante le lezioni della scuola civica di musica per misurarne l'attenzione è vietato? Perché?
3. Che cosa significa "identificazione biometrica remota"?

# 4. L'alto rischio in parole semplici

## In questo capitolo
- Capire che cosa rende "ad alto rischio" un sistema di IA.
- Riconoscere gli ambiti ad alto rischio più frequenti in un Comune.

## Perché ci interessa
L'ufficio servizi sociali valuta un software che, analizzando i dati delle famiglie, propone quali domande di contributo accogliere e con quale importo. Se il sistema sbaglia, una famiglia in difficoltà può restare senza aiuto. È esattamente il tipo di uso che l'AI Act considera ad alto rischio.

## Che cosa rende un sistema "ad alto rischio"
Un sistema di IA **ad alto rischio** non è vietato: si può usare, ma solo rispettando obblighi severi, perché i suoi errori possono incidere in modo significativo sulla salute, sulla sicurezza o sui diritti fondamentali delle persone.

In prima approssimazione (lo preciseremo al livello medio) i sistemi ad alto rischio sono di due tipi:

1. sistemi di IA che fanno parte di **prodotti già regolati** dalla normativa europea sulla sicurezza (macchinari, dispositivi medici, giocattoli, ascensori...) e che richiedono una verifica da parte di un ente terzo; sono elencati nell'Allegato I;
2. sistemi usati in alcuni **ambiti sensibili**, elencati nell'**Allegato III** dell'AI Act.

Per un Comune contano soprattutto i secondi.

## Gli ambiti dell'Allegato III
L'Allegato III elenca otto ambiti. Questi sono quelli che più spesso riguardano un Comune:

| Ambito (Allegato III) | Esempi di sistemi ad alto rischio | Uffici comunali coinvolti |
|---|---|---|
| 1. Biometria (dove consentita) | Identificazione biometrica remota, riconoscimento delle emozioni | Polizia locale, sicurezza urbana |
| 3. Istruzione e formazione | Sistemi che decidono l'accesso o l'ammissione, valutano i risultati dell'apprendimento | Servizi educativi, scuole civiche |
| 4. Occupazione e gestione del personale | Selezione dei candidati (filtrare curricula, valutare candidati), decisioni su promozioni, assegnazione dei compiti, valutazione delle prestazioni | Ufficio personale |
| 5. Accesso a servizi pubblici essenziali | Sistemi usati da autorità pubbliche per valutare chi ha diritto a prestazioni e servizi di assistenza pubblica, e per concederle, ridurle, revocarle o recuperarle; classificazione delle chiamate di emergenza | Servizi sociali, casa, tributi (agevolazioni) |

Gli altri ambiti sono le infrastrutture critiche (2), le attività di contrasto cioè di polizia (6), migrazione e controllo delle frontiere (7), amministrazione della giustizia e processi democratici (8).

## Esempi svolti

**Il software dei contributi sociali.** Valuta l'ammissibilità a una prestazione di assistenza pubblica e propone l'importo: rientra nell'Allegato III, punto 5, lettera a). *Alto rischio.*

**Il sistema che ordina i curricula per un concorso.** Filtra e valuta le candidature: Allegato III, punto 4, lettera a). *Alto rischio.*

**Il chatbot che spiega come chiedere la carta d'identità.** Dà informazioni generali, non decide nulla su nessuno: non rientra negli ambiti dell'Allegato III. *Non è ad alto rischio*, ma ha obblighi di trasparenza (capitolo 6).

**Il traduttore automatico allo sportello stranieri.** Aiuta a comunicare, non valuta le persone né decide l'accesso a servizi. *Non è ad alto rischio* (ma attenzione alla qualità della traduzione e ai dati personali che si inseriscono).

> **Attenzione.** Non basta che un sistema "lavori in un ufficio sensibile" per essere ad alto rischio, e non basta che "non decida da solo" per escluderlo. Al livello medio vedremo che esiste una deroga per alcuni sistemi che svolgono compiti solo di supporto, con condizioni precise. Nel dubbio, la classificazione la fa il responsabile del servizio con il supporto degli uffici competenti, non il singolo operatore.

## Che cosa comporta l'alto rischio
Per i sistemi ad alto rischio l'AI Act prevede obblighi per chi li produce (qualità dei dati, documentazione, accuratezza, sicurezza, controlli prima della vendita) e per chi li usa. Per chi li usa, cioè per il Comune, i principali sono:

- usarli secondo le istruzioni del fornitore;
- affidare la **sorveglianza umana** a persone competenti, formate e con l'autorità per intervenire;
- controllare che i dati inseriti siano pertinenti;
- monitorare il funzionamento e segnalare i problemi;
- conservare i registri automatici (**log**) generati dal sistema;
- informare le persone interessate e i lavoratori;
- per gli enti pubblici, registrare l'uso nella banca dati europea e svolgere una valutazione d'impatto sui diritti fondamentali.

Il livello medio spiega questi obblighi passo per passo.

## Da quando valgono
Gli obblighi per i sistemi ad alto rischio dell'Allegato III si applicano dal **2 dicembre 2027** (il Digital Omnibus li ha rinviati dal 2 agosto 2026). Per i sistemi ad alto rischio destinati alle autorità pubbliche e già in uso prima di quella data, il termine ultimo per mettersi in regola è il **2 agosto 2030**. Questo non significa che fino ad allora si possa usarli senza cautele: i divieti, il GDPR e la L. 132/2025 valgono già.

## Riepilogo
- I sistemi ad alto rischio sono ammessi, ma con obblighi severi.
- Per il Comune contano gli ambiti dell'Allegato III: biometria, istruzione, personale, prestazioni sociali.
- Un sistema che valuta chi ha diritto a un contributo sociale è un esempio tipico di alto rischio.
- Il Comune, come utilizzatore, deve garantire sorveglianza umana, dati pertinenti, monitoraggio, log, informazione.
- Obblighi dal 2 dicembre 2027; sistemi pubblici già in uso: entro il 2 agosto 2030.

## Domande di autoverifica
1. Fai due esempi di sistemi ad alto rischio che un Comune potrebbe usare, indicando l'ambito dell'Allegato III.
2. Un chatbot che spiega gli orari degli uffici è ad alto rischio? Perché?
3. Che cos'è la sorveglianza umana?

# 5. Chi fa che cosa: fornitore e deployer

## In questo capitolo
- Distinguere il fornitore dal deployer.
- Spiegare perché il Comune è di norma deployer e quando potrebbe diventare fornitore.

## Perché ci interessa
Il software per le PEC del capitolo 1 sbaglia spesso con le comunicazioni scritte in inglese. Di chi è la colpa? Di chi lo ha costruito e addestrato, o del Comune che lo usa? L'AI Act risponde distribuendo gli obblighi tra i diversi soggetti, a seconda di ciò che ciascuno controlla.

## I due ruoli principali
Il **fornitore** è chi sviluppa un sistema di IA (o lo fa sviluppare) e lo immette sul mercato o lo mette in servizio con il proprio nome o marchio, a pagamento o gratuitamente (art. 3, punto 3). Può essere un'impresa, ma anche un'autorità pubblica.

Il **deployer** è chi usa un sistema di IA sotto la propria autorità, tranne quando l'uso è personale e non professionale (art. 3, punto 4). La versione italiana del regolamento usa il termine inglese "deployer"; nel linguaggio comune si potrebbe dire "l'utilizzatore professionale".

Due espressioni tecniche:

- **immissione sul mercato**: la prima messa a disposizione del sistema sul mercato dell'Unione (venderlo, darlo in licenza, offrirlo gratis);
- **messa in servizio**: la consegna del sistema per il primo uso, direttamente al deployer o per uso proprio.

## Chi risponde di che cosa
Il principio è semplice: **ciascuno risponde di ciò che controlla**.

| Il fornitore risponde di... | Il deployer risponde di... |
|---|---|
| Progettazione del sistema | Uso conforme alle istruzioni |
| Qualità e rappresentatività dei dati di addestramento | Pertinenza dei dati che inserisce |
| Accuratezza, sicurezza, documentazione tecnica | Sorveglianza umana da parte di personale competente |
| Istruzioni per l'uso chiare | Monitoraggio del funzionamento e segnalazione dei problemi |
| Controlli prima dell'immissione sul mercato | Informazione delle persone interessate |

Nel caso delle PEC: se il sistema sbaglia con l'inglese perché è stato addestrato quasi solo su testi italiani, il problema nasce dai dati di addestramento, di cui risponde il fornitore. Ma il Comune, come deployer, deve accorgersene (monitoraggio), segnalarlo al fornitore e organizzare un controllo umano finché il problema non è risolto.

> **Attenzione.** Un errore frequente è pensare che sia il Comune ad "addestrare" il sistema che acquista. Di regola l'addestramento lo fa il fornitore: è lui a rispondere della qualità dei dati. Il Comune risponde dei dati che inserisce durante l'uso.

> **Attenzione.** Non conta quanti dati sono stati usati, ma se sono di qualità e **rappresentativi**, cioè se rispecchiano davvero le situazioni in cui il sistema verrà usato. Tanti dati sbagliati restano dati sbagliati.

## Il Comune è (di norma) deployer
Quando il Comune acquista un software con IA, o attiva un servizio online che usa l'IA, e lo usa per le proprie attività, è un **deployer**. È il caso di gran lunga più frequente.

Il Comune può però diventare **fornitore** in alcuni casi. I principali:

- sviluppa da sé un sistema di IA (con il proprio personale o facendolo sviluppare su commissione) e lo mette in servizio con il proprio nome, anche solo per uso interno;
- mette il proprio nome o marchio su un sistema ad alto rischio già sul mercato;
- modifica in modo sostanziale un sistema ad alto rischio, o ne cambia la finalità facendolo diventare ad alto rischio.

Gli ultimi due casi sono regolati dall'art. 25 e sono approfonditi al livello medio. Per ora basta sapere che **chi cambia lo scopo o il funzionamento di un sistema può assumersi gli obblighi del fornitore**.

> **In pratica.** Non riconfigurare un sistema di IA per usarlo a scopi diversi da quelli per cui è stato acquistato (per esempio usare il chatbot informativo per "valutare" le richieste dei cittadini) senza aver coinvolto il responsabile del servizio e il Responsabile per la transizione al digitale.

## Quando si applica l'AI Act
L'AI Act si applica ai fornitori che immettono sistemi sul mercato dell'Unione, anche se hanno sede fuori dall'Unione, ai deployer che si trovano nell'Unione e, in certi casi, anche a fornitori e deployer di Paesi terzi quando l'output del sistema è usato nell'Unione. Per il Comune, che si trova in Italia, la conclusione è semplice: quando usa un sistema di IA per le sue attività, l'AI Act si applica, ovunque abbia sede il fornitore.

## Riepilogo
- Il fornitore sviluppa e immette sul mercato o mette in servizio con il proprio nome.
- Il deployer usa il sistema sotto la propria autorità, in ambito professionale.
- Ciascuno risponde di ciò che controlla: il fornitore della progettazione e dei dati di addestramento, il deployer dell'uso.
- Il Comune è di norma deployer, ma diventa fornitore se sviluppa un sistema proprio o se modifica o cambia lo scopo di un sistema ad alto rischio.

## Domande di autoverifica
1. Un Comune acquista un software di IA per la selezione del personale da un'impresa con sede negli Stati Uniti. Chi è il fornitore e chi il deployer?
2. Chi risponde della qualità dei dati di addestramento? E dei dati inseriti durante l'uso?
3. In quale caso il Comune può diventare fornitore? Fai un esempio.

# 6. Trasparenza verso il cittadino

## In questo capitolo
- Descrivere gli obblighi di trasparenza dell'art. 50.
- Applicarli ai casi tipici del Comune: chatbot, contenuti generati, comunicazioni pubbliche.

## Perché ci interessa
Una cittadina scrive sul sito del Comune per chiedere informazioni sulla TARI e riceve una risposta cortese e precisa. Poi scopre che non le ha risposto un impiegato, ma un sistema automatico, e si sente presa in giro. Le persone hanno il diritto di sapere quando parlano con una macchina e quando un contenuto è stato prodotto artificialmente.

## Gli obblighi dell'art. 50
L'art. 50 dell'AI Act si applica dal **2 agosto 2026** e prevede quattro obblighi principali.

| Situazione | Chi ha l'obbligo | Che cosa deve fare |
|---|---|---|
| Sistema che interagisce direttamente con le persone (es. chatbot) | Fornitore | Progettarlo in modo che le persone sappiano di interagire con un'IA, salvo che sia evidente |
| Sistema che genera audio, immagini, video o testi sintetici | Fornitore | Marcare i contenuti in modo leggibile da una macchina, perché si possa riconoscere che sono artificiali |
| Riconoscimento delle emozioni o categorizzazione biometrica (dove consentiti) | Deployer | Informare le persone esposte |
| Deepfake; testi pubblicati per informare il pubblico su questioni di interesse pubblico | Deployer | Dichiarare che il contenuto è generato o manipolato artificialmente |

Un **deepfake** è un'immagine, un audio o un video generato o manipolato dall'IA che somiglia a persone, oggetti, luoghi o eventi reali e che può sembrare falsamente autentico.

Le informazioni vanno date in modo chiaro e riconoscibile, al più tardi al momento della prima interazione o esposizione, e devono essere accessibili anche alle persone con disabilità.

## Esempi svolti

**Il chatbot del sito comunale.** L'obbligo di progettarlo in modo che il cittadino sappia di parlare con un'IA è del fornitore. Il Comune però sceglie e configura il servizio: deve verificare che l'avviso ci sia e sia chiaro (per esempio "Stai parlando con un assistente automatico basato sull'intelligenza artificiale. Le risposte possono contenere errori: per le pratiche fa fede la pagina ufficiale o lo sportello"). Se il Comune ha sviluppato il chatbot da sé, è fornitore e l'obbligo è direttamente suo.

**Il comunicato stampa scritto con l'aiuto dell'IA.** Un testo pubblicato per informare il pubblico su questioni di interesse pubblico, generato dall'IA, va dichiarato come tale. L'obbligo non si applica se il testo è stato sottoposto a revisione umana o a controllo editoriale e una persona ne ha la responsabilità editoriale. Il comunicato che l'ufficio stampa rilegge, corregge e firma rientra in questa eccezione. Resta però il principio della L. 132/2025: l'uso dell'IA nella PA deve essere conoscibile e tracciabile (art. 14, comma 1).

**L'immagine realistica per la campagna sulla raccolta differenziata.** Un'immagine generata che ritrae un falso "assessore" mentre butta i rifiuti nel cassonetto sbagliato, o un video realistico di un evento mai avvenuto, è un deepfake: va dichiarato. Un'illustrazione palesemente di fantasia o artistica ha obblighi più leggeri, ma la regola di prudenza nel Comune è dichiarare sempre l'uso dell'IA nelle immagini.

> **In pratica.** Per le comunicazioni istituzionali segui le indicazioni del Comune. In assenza di indicazioni, dichiara l'uso dell'IA nelle immagini e nei video generati, e fai sempre rileggere e firmare i testi da una persona responsabile.

## Trasparenza e L. 132/2025
La legge italiana aggiunge un principio generale per tutta la pubblica amministrazione: chi usa l'IA deve assicurare agli interessati la **conoscibilità del suo funzionamento** e la **tracciabilità del suo utilizzo** (art. 14, comma 1). In pratica il cittadino deve poter sapere se e come l'IA è stata usata in un procedimento che lo riguarda, e il Comune deve poterlo ricostruire.

## Riepilogo
- Art. 50: dal 2 agosto 2026, obblighi di trasparenza.
- Chatbot: le persone devono sapere che parlano con un'IA.
- Deepfake e testi di interesse pubblico generati dall'IA vanno dichiarati, salvo revisione umana con responsabilità editoriale per i testi.
- L. 132/2025: l'uso dell'IA nella PA deve essere conoscibile e tracciabile.

## Domande di autoverifica
1. Il Comune attiva un chatbot fornito da un'impresa. Chi deve garantire che il cittadino sappia di parlare con un'IA? Che cosa deve controllare il Comune?
2. Un comunicato stampa redatto con l'IA, riletto e firmato dalla responsabile dell'ufficio stampa, deve riportare che è stato generato dall'IA in base all'art. 50? Perché?
3. Che cos'è un deepfake?

# 7. Usare l'IA generativa in ufficio

## In questo capitolo
- Applicare le regole di uso sicuro dell'IA generativa: dati da non inserire, verifica dell'output.
- Spiegare perché la decisione e la responsabilità restano alla persona.

## Perché ci interessa
Un istruttore amministrativo deve rispondere a un'istanza di accesso agli atti. Copia nel chatbot gratuito che usa a casa il testo dell'istanza, con nome, indirizzo e codice fiscale del richiedente, e chiede: "Scrivimi la risposta di diniego citando la normativa". In trenta secondi ottiene una lettera ben scritta, con il riferimento a un articolo di legge che non esiste. In un solo gesto ha commesso tre errori: ha trasferito dati personali a un servizio non autorizzato, ha affidato una valutazione giuridica a uno strumento che non la può garantire, e stava per firmare un atto con una citazione inventata.

## Che cosa sa fare (e che cosa no) l'IA generativa
Un modello linguistico produce il testo più plausibile data la richiesta, sulla base di ciò che ha visto durante l'addestramento. È molto bravo a scrivere in modo fluente, riassumere, riformulare, tradurre, proporre una struttura. Non "sa" se ciò che scrive è vero: può inventare con sicurezza articoli di legge, sentenze, numeri, date. Sono le **allucinazioni**.

| Usi adatti (con verifica) | Usi da evitare |
|---|---|
| Prima bozza di una comunicazione generale | Decidere l'esito di un'istanza |
| Riassunto di un documento non riservato | Inserire dati personali o riservati in strumenti non autorizzati |
| Riformulare un testo in linguaggio chiaro | Cercare norme o sentenze da citare senza controllarle sulla fonte ufficiale |
| Traduzione di un avviso al pubblico | Valutare candidati, famiglie, utenti |
| Idee per la struttura di una presentazione | Usare l'output così com'è in un atto ufficiale |

## Regola 1: usa solo gli strumenti autorizzati dal Comune
Gli strumenti gratuiti per uso personale spesso conservano ciò che scrivi e possono usarlo per migliorare i propri modelli; i server possono trovarsi fuori dall'Unione. Il Comune, invece, può acquistare servizi con contratti che garantiscono la protezione dei dati e la riservatezza. Usa solo gli strumenti indicati dall'amministrazione, con l'account di lavoro, secondo le istruzioni interne.

Il codice di comportamento dei dipendenti pubblici (DPR 62/2013, aggiornato nel 2023) contiene regole sull'uso degli strumenti informatici dell'amministrazione: valgono anche per gli strumenti di IA.

## Regola 2: non inserire dati personali, riservati o sensibili
Un **dato personale** è qualunque informazione che riguarda una persona identificata o identificabile: nome, codice fiscale, indirizzo, ma anche un numero di pratica o una descrizione che permette di risalire a qualcuno. Alcuni dati sono particolarmente delicati (**categorie particolari di dati**, art. 9 GDPR): salute, origine etnica, opinioni politiche, convinzioni religiose, orientamento sessuale, dati biometrici, oltre ai dati giudiziari.

Prima di inserire un testo in uno strumento di IA:

1. chiediti se contiene dati personali o informazioni riservate (atti non ancora pubblici, dati di gara, segreto d'ufficio);
2. se lo strumento non è autorizzato per quei dati, togli o sostituisci i riferimenti ("il richiedente", "la pratica X");
3. ricorda che a volte anche senza nome una persona resta riconoscibile ("l'unico farmacista del paese").

> **Attenzione.** "Tanto è solo una bozza" non è una giustificazione: il trasferimento dei dati avviene nel momento in cui li inserisci, non quando pubblichi il risultato.

## Regola 3: verifica sempre il risultato
Tutto ciò che produce l'IA è una bozza da controllare:

- **norme e sentenze**: verifica ogni citazione sulla fonte ufficiale (Normattiva, EUR-Lex, Gazzetta Ufficiale, banche dati della giustizia amministrativa);
- **numeri, date, importi, scadenze**: controllali sui documenti originali;
- **nomi e uffici**: verifica che esistano e siano corretti;
- **tono e contenuto**: il testo deve rispecchiare la posizione dell'amministrazione, non quella "media" di internet.

## Regola 4: la decisione e la responsabilità restano tue
La L. 132/2025 lo dice chiaramente: l'IA nella pubblica amministrazione è usata in funzione **strumentale e di supporto** all'attività provvedimentale; la persona resta **l'unica responsabile** dei provvedimenti e dei procedimenti in cui l'IA è stata usata (art. 14, comma 2).

Firmare un atto preparato con l'IA significa farlo proprio. Davanti a un cittadino, a un giudice o alla Corte dei conti non si può dire "l'ha scritto il computer".

> **Esempio.** Torniamo all'istanza di accesso agli atti. Il modo corretto: l'istruttore valuta lui l'istanza secondo la normativa e le indicazioni dell'ufficio; se vuole, chiede a uno strumento autorizzato di aiutarlo a scrivere in modo chiaro una risposta di cui fornisce lui il contenuto, senza dati personali; poi controlla ogni riferimento normativo sulla fonte ufficiale e firma un testo che ha riletto e condivide.

## Regola 5: rendi conoscibile e tracciabile l'uso dell'IA
Se l'IA ha avuto un ruolo in un procedimento, quel ruolo deve poter essere ricostruito (L. 132/2025, art. 14, comma 1). Segui le indicazioni del Comune su come documentarlo nel fascicolo. Nei casi dubbi, chiedi.

## Regola 6: segnala i problemi
Se uno strumento di IA dà risposte sbagliate in modo ricorrente, tratta in modo diverso categorie di persone, o ti sembra usato per scopi non previsti, segnalalo al tuo responsabile. Il monitoraggio è un obbligo del Comune, e chi usa lo strumento ogni giorno è il primo a vedere i problemi.

## Le sei regole in una tabella

| | Regola | Domanda da farsi |
|---|---|---|
| 1 | Strumenti autorizzati | È uno strumento indicato dal Comune? |
| 2 | Niente dati personali o riservati | Questo testo permette di riconoscere qualcuno o contiene informazioni riservate? |
| 3 | Verifica | Ho controllato norme, numeri, nomi sulla fonte? |
| 4 | Decisione umana | La decisione l'ho presa io, con i miei criteri? |
| 5 | Tracciabilità | Si può ricostruire come è stata usata l'IA? |
| 6 | Segnalazione | Ho notato errori ricorrenti o usi impropri? |

## Riepilogo
- L'IA generativa scrive bene ma può inventare (allucinazioni).
- Usa solo strumenti autorizzati e non inserire dati personali o riservati.
- Verifica ogni norma, numero e nome sulla fonte ufficiale.
- L'IA supporta; la persona decide e risponde (L. 132/2025, art. 14, comma 2).
- Documenta l'uso dell'IA e segnala i problemi.

## Domande di autoverifica
1. Quali errori ha commesso l'istruttore del caso iniziale?
2. Perché è rischioso usare il chatbot gratuito personale per lavoro?
3. Che cosa prevede l'art. 14, comma 2, della L. 132/2025?
4. Elenca tre cose da controllare in un testo prodotto dall'IA prima di usarlo.

# 8. Chi vigila e quando

## In questo capitolo
- Conoscere le date chiave dell'AI Act.
- Sapere chi vigila e a chi rivolgersi nel Comune.

## Perché ci interessa
Un collega dice: "Tanto l'AI Act entra in vigore nel 2027, per ora possiamo fare quello che vogliamo". Non è così: alcune regole valgono già da tempo, altre arriveranno più tardi. Bisogna conoscere il calendario.

## Il calendario
L'AI Act è entrato in vigore il 1° agosto 2024, ma si applica per gradi. Il Digital Omnibus (Reg. UE 2026/1744, in vigore dal 27 luglio 2026) ha spostato alcune scadenze.

| Data | Che cosa si applica |
|---|---|
| 1° agosto 2024 | Entrata in vigore dell'AI Act |
| 2 febbraio 2025 | Pratiche vietate (art. 5); alfabetizzazione in materia di IA (art. 4) |
| 2 agosto 2025 | Regole per i modelli di IA per finalità generali; governance; sanzioni |
| 10 ottobre 2025 | Entrata in vigore della legge italiana sull'IA (L. 132/2025) |
| 2 agosto 2026 | Obblighi di trasparenza (art. 50); applicazione generale |
| 2 dicembre 2026 | Nuovi divieti: deepfake sessuali non consensuali e materiale pedopornografico |
| 2 dicembre 2027 | Obblighi per i sistemi ad alto rischio dell'Allegato III |
| 2 agosto 2028 | Obblighi per i sistemi ad alto rischio inseriti in prodotti regolati (Allegato I) |
| 2 agosto 2030 | Termine ultimo per i sistemi ad alto rischio destinati alle autorità pubbliche già in uso |

## Chi vigila
- **A livello europeo**: la Commissione, tramite l'**Ufficio per l'IA** (AI Office), vigila in particolare sui modelli di IA per finalità generali; il Comitato europeo per l'IA coordina gli Stati.
- **In Italia** (L. 132/2025, art. 20, e d.lgs. 179/2026, artt. 4-6): l'**AgID** (Agenzia per l'Italia digitale) promuove l'innovazione ed è l'autorità di notifica, cioè si occupa degli organismi che verificano la conformità dei sistemi; l'**ACN** (Agenzia per la cybersicurezza nazionale) è l'autorità di vigilanza del mercato, con poteri di ispezione e sanzione, e il punto di contatto con le istituzioni europee.
- Il **Garante per la protezione dei dati personali** mantiene i propri poteri su tutto ciò che riguarda i dati personali.

## Le sanzioni, in breve
L'AI Act prevede sanzioni amministrative molto elevate: fino a 35 milioni di euro o al 7% del fatturato mondiale annuo per le pratiche vietate; fino a 15 milioni o al 3% per la violazione di altri obblighi, tra cui quelli dei deployer e quelli di trasparenza. Per le pubbliche amministrazioni ogni Stato decide se e in che misura applicare le sanzioni pecuniarie (art. 99, par. 8). Al di là delle multe, per il dipendente contano le responsabilità che già conosciamo: disciplinare, civile, amministrativa e contabile.

## A chi rivolgersi nel Comune
| Dubbio | A chi chiedere |
|---|---|
| Posso usare questo strumento di IA per questo lavoro? | Responsabile del servizio |
| Lo strumento è autorizzato? Come si configura? | Responsabile per la transizione al digitale (RTD) e ufficio informatico |
| Posso inserire questi dati? | Responsabile della protezione dei dati (DPO) |
| Il sistema fa errori o tratta male alcune persone | Responsabile del servizio, che informa il RTD |

## Le linee guida AgID
Con la Determinazione n. 169 del 9 novembre 2026 l'AgID ha adottato le **Linee guida per l'adozione di IA nella pubblica amministrazione**. Ribadiscono che la responsabilità delle decisioni prese con il supporto dell'IA resta all'amministrazione, chiedono a ogni ente un modello organizzativo per governare l'IA e prevedono la formazione del personale. Al livello medio e avanzato vedremo come applicarle.

## Riepilogo
- Divieti e alfabetizzazione: già dal 2025; trasparenza: dal 2 agosto 2026; alto rischio: dal 2 dicembre 2027.
- In Italia vigilano l'ACN (vigilanza del mercato) e l'AgID (notifica e promozione); il Garante resta competente sui dati.
- Le sanzioni sono elevate; per le PA decide ogni Stato.
- Nel Comune: responsabile del servizio, RTD, DPO.

## Domande di autoverifica
1. Da quando sono vietate le pratiche dell'art. 5 (nella versione originale)?
2. Da quando si applicano gli obblighi per i sistemi ad alto rischio dell'Allegato III?
3. Quale autorità italiana ha poteri di ispezione e sanzione sui sistemi di IA?
4. A chi ti rivolgi se hai un dubbio sull'inserimento di dati personali in uno strumento di IA?

# Glossario

**AgID**: Agenzia per l'Italia digitale; autorità nazionale per l'IA con funzioni di notifica e promozione (L. 132/2025, art. 20).

**ACN**: Agenzia per la cybersicurezza nazionale; autorità di vigilanza del mercato per l'IA in Italia.

**AI Act**: Regolamento (UE) 2024/1689 sull'intelligenza artificiale.

**Alfabetizzazione in materia di IA**: competenze e conoscenze per usare i sistemi di IA in modo informato, conoscendone opportunità e rischi (art. 4).

**Allucinazione**: risposta dell'IA generativa plausibile ma falsa.

**Alto rischio (sistema ad)**: sistema di IA ammesso ma soggetto a obblighi stringenti, perché usato in prodotti regolati (Allegato I) o in ambiti sensibili (Allegato III).

**Approccio basato sul rischio**: criterio per cui le regole sono tanto più severe quanto maggiore è il rischio dell'uso per salute, sicurezza e diritti.

**Bias**: distorsione sistematica nei dati o nel funzionamento di un sistema, che può portare a discriminazioni.

**Categorie particolari di dati**: dati personali particolarmente delicati (salute, origine etnica, opinioni politiche, convinzioni religiose, orientamento sessuale, dati biometrici...), art. 9 GDPR.

**Dati biometrici**: dati ricavati da caratteristiche fisiche, fisiologiche o comportamentali di una persona (volto, impronte, voce).

**Dato personale**: informazione che riguarda una persona identificata o identificabile.

**Deepfake**: immagine, audio o video generato o manipolato dall'IA che somiglia a persone, luoghi o eventi reali e può sembrare autentico.

**Deployer**: chi usa un sistema di IA sotto la propria autorità, in ambito non personale (art. 3, punto 4).

**Digital Omnibus sull'IA**: Regolamento (UE) 2026/1744, che ha modificato l'AI Act rinviando gli obblighi per l'alto rischio e introducendo altre modifiche.

**Direttamente applicabile**: caratteristica del regolamento UE, che vale negli Stati senza bisogno di leggi nazionali di recepimento.

**Fornitore**: chi sviluppa un sistema di IA o lo fa sviluppare e lo immette sul mercato o lo mette in servizio con il proprio nome o marchio (art. 3, punto 3).

**IA generativa**: IA che produce contenuti nuovi (testi, immagini, audio, video).

**Identificazione biometrica remota**: riconoscimento a distanza di una persona confrontando i suoi dati biometrici con una banca dati.

**Immissione sul mercato**: prima messa a disposizione di un sistema di IA sul mercato dell'Unione.

**Inferenza**: capacità di un sistema di ricavare dall'input come generare l'output; criterio decisivo della definizione di sistema di IA.

**Log**: registri generati automaticamente dal sistema durante il funzionamento.

**Messa in servizio**: consegna di un sistema di IA per il primo uso, al deployer o per uso proprio.

**Modello di IA per finalità generali (GPAI)**: modello addestrato su grandi quantità di dati, capace di svolgere compiti diversi e di essere integrato in molti sistemi.

**Pratica vietata**: uso dell'IA proibito dall'art. 5.

**Profilazione**: trattamento automatico di dati personali per valutare aspetti di una persona (GDPR, art. 4, punto 4).

**Rappresentatività (dei dati)**: corrispondenza tra i dati usati e le situazioni reali in cui il sistema sarà usato.

**Regolamento UE**: atto dell'Unione obbligatorio in tutti i suoi elementi e direttamente applicabile.

**Direttiva UE**: atto dell'Unione che vincola gli Stati sul risultato e va recepito con leggi nazionali.

**Sistema di IA**: sistema automatizzato che, con livelli di autonomia variabili, deduce dall'input come generare output che possono influenzare ambienti fisici o virtuali (art. 3, punto 1).

**Sorveglianza umana**: controllo del funzionamento di un sistema di IA da parte di persone competenti, con l'autorità per intervenire.

# Soluzioni delle domande di autoverifica

## Capitolo 0
1. Non è corretto: l'AI Act è un regolamento, quindi è direttamente applicabile in tutti gli Stati membri senza recepimento. Vincola anche le pubbliche amministrazioni. La L. 132/2025 lo affianca, non lo recepisce.
2. Per avere regole uguali in tutto il mercato europeo, evitando frammentazione e tutele diverse da Paese a Paese.
3. La voce numero 4 dell'elenco contenuto nell'Allegato III del regolamento (l'ambito "occupazione e gestione dei lavoratori").

## Capitolo 1
1. No: tutte le regole sono state scritte da persone; manca l'inferenza. La complessità non conta.
2. Sì: è stato addestrato su filmati e ricava dagli esempi come riconoscere i veicoli. C'è inferenza.
3. Un modello addestrato su grandi quantità di dati, capace di svolgere molti compiti diversi e di essere integrato in vari sistemi, come quelli alla base dei chatbot generativi.
4. No: restano le altre norme (GDPR, legge sul procedimento amministrativo, CAD, codice di comportamento). L'AI Act semplicemente non si applica.

## Capitolo 2
1. Le regole dipendono da come e dove si usa un sistema, non dalla tecnica. Esempio: il riconoscimento facciale per sbloccare il proprio telefono e quello per identificare i passanti in piazza usano tecniche simili ma hanno regole opposte.
2. Correttore ortografico: rischio minimo. Sistema che decide chi ammettere a un contributo sociale: alto rischio (Allegato III, punto 5).
3. Prima fornitori e deployer dovevano garantire, nella misura del possibile, un livello sufficiente di alfabetizzazione; ora devono adottare misure per sostenerne lo sviluppo, senza garantire un livello specifico per ogni persona. Per il Comune la formazione resta necessaria anche per l'art. 14, comma 3, della L. 132/2025.
4. Una distorsione sistematica nei dati o nel funzionamento del sistema, che può portare a trattare in modo diverso e ingiusto alcuni gruppi di persone.

## Capitolo 3
1. No, se realizzato con un sistema di IA: è un punteggio sociale (art. 5, lett. c) che valuta il comportamento delle persone e le penalizza in un contesto scollegato e in modo sproporzionato. Anche senza IA, sarebbe comunque illegittimo per le regole del procedimento.
2. Sì: è riconoscimento delle emozioni in un istituto di istruzione (lett. f), vietato salvo motivi medici o di sicurezza.
3. Riconoscere chi è una persona a distanza, senza la sua partecipazione attiva, confrontando i suoi dati biometrici con una banca dati.

## Capitolo 4
1. Per esempio: un software che valuta l'ammissibilità ai contributi sociali (punto 5, lett. a); un sistema che filtra e valuta i curricula in un concorso (punto 4, lett. a).
2. No: dà informazioni generali e non valuta né decide su nessuno; non rientra nell'Allegato III. Ha però obblighi di trasparenza.
3. Il controllo del funzionamento del sistema da parte di persone competenti, formate e con l'autorità per intervenire, correggere o fermarlo.

## Capitolo 5
1. Fornitore: l'impresa statunitense, che immette il sistema sul mercato dell'Unione. Deployer: il Comune, che lo usa sotto la propria autorità. L'AI Act si applica a entrambi.
2. Dei dati di addestramento risponde il fornitore; dei dati inseriti durante l'uso il deployer.
3. Per esempio se sviluppa da sé un chatbot e lo mette in servizio con il proprio nome, o se modifica in modo sostanziale un sistema ad alto rischio o ne cambia la finalità rendendolo ad alto rischio.

## Capitolo 6
1. Il fornitore deve progettare il chatbot in modo che il cittadino sappia di parlare con un'IA. Il Comune deve verificare che l'avviso sia presente, chiaro e accessibile, e che indichi dove trovare le informazioni ufficiali.
2. No: l'obbligo dell'art. 50 non si applica ai testi sottoposti a revisione umana o controllo editoriale con una persona che ne ha la responsabilità. Resta il principio di conoscibilità e tracciabilità della L. 132/2025.
3. Un contenuto (immagine, audio, video) generato o manipolato dall'IA che somiglia a persone, luoghi o eventi reali e può sembrare autentico.

## Capitolo 7
1. Ha inserito dati personali in uno strumento non autorizzato; ha affidato all'IA la valutazione giuridica e la decisione; stava per firmare un atto con una citazione normativa inventata, senza verificarla.
2. Perché può conservare e riutilizzare i dati inseriti, i server possono essere fuori dall'Unione e non c'è un contratto con il Comune che garantisca protezione dei dati e riservatezza.
3. Che l'IA è usata in funzione strumentale e di supporto all'attività provvedimentale e che la persona resta l'unica responsabile dei provvedimenti e dei procedimenti in cui è stata usata.
4. Per esempio: norme e sentenze citate (sulla fonte ufficiale); numeri, date e importi; nomi di persone e uffici.

## Capitolo 8
1. Dal 2 febbraio 2025.
2. Dal 2 dicembre 2027 (rinvio deciso dal Digital Omnibus).
3. L'ACN, Agenzia per la cybersicurezza nazionale, autorità di vigilanza del mercato.
4. Al Responsabile della protezione dei dati (DPO) del Comune, informando il responsabile del servizio.

# Fonti

Fonti ufficiali usate per questo volume, verificate l'8 dicembre 2026 sui siti istituzionali indicati (EUR-Lex, Normattiva, Corte di giustizia, giustizia amministrativa, AgID, Commissione europea). Le norme cambiano: prima di citarne una in un atto, controlla il testo vigente.

## Normativa europea

- **Regolamento (UE) 2024/1689** del 13 giugno 2024 (AI Act), testo ufficiale in italiano e versione consolidata: [EUR-Lex](http://data.europa.eu/eli/reg/2024/1689/oj).
- **Regolamento (UE) 2026/1744** dell'8 luglio 2026 (Digital Omnibus sull'IA), GU UE serie L del 24 luglio 2026, in vigore dal 27 luglio 2026: [EUR-Lex](http://data.europa.eu/eli/reg/2026/1744/oj).
- **Regolamento (UE) 2016/679** (GDPR): [EUR-Lex](http://data.europa.eu/eli/reg/2016/679/oj).

## Normativa italiana

- **Legge 23 settembre 2025, n. 132**, Disposizioni e deleghe al Governo in materia di intelligenza artificiale (GU n. 223 del 25 settembre 2025, in vigore dal 10 ottobre 2025): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-09-23;132).
- **D.lgs. 7 ottobre 2026, n. 179**, adeguamento al regolamento (UE) 2024/1689 in materia di poteri delle Autorità nazionali e di formazione (GU n. 234 dell'8 ottobre 2026, in vigore dal 23 ottobre 2026): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-10-07;179).

## Linee guida

- **AgID, Linee guida per l'adozione dell'IA nella pubblica amministrazione**, Determinazione n. 169 del 9 novembre 2026: [agid.gov.it](https://www.agid.gov.it/it/linee-guida), sezione Intelligenza artificiale.
- **Commissione europea, linee guida sulle pratiche di IA vietate** (4 febbraio 2025) e **sulla definizione di sistema di IA** (6 febbraio 2025), non vincolanti: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai).
