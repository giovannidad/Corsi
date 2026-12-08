---
titolo: L'AI Act nel Comune
sottotitolo: Classificare, acquisire e gestire i sistemi di IA
livello: Livello medio
autore: Giovanni D'Addabbo
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo libro è per chi, nel Comune, decide di introdurre un sistema di intelligenza artificiale, lo acquista o ne gestisce l'uso: responsabili di servizio, titolari di incarichi di elevata qualificazione, RUP, funzionari che istruiscono procedimenti in cui l'IA entra nel processo. Presuppone il livello base: sai che cos'è un sistema di IA, conosci i livelli di rischio, le pratiche vietate, i ruoli di fornitore e deployer, le regole di trasparenza e di uso dell'IA generativa. Il capitolo 0 ripassa in poche pagine ciò che serve.

## Che cosa saprai fare alla fine
Al termine del livello medio saprai:

1. applicare definizione e ambito dell'AI Act (artt. 2-3) a casi limite e individuare quando il Comune diventa fornitore (art. 25);
2. classificare un sistema secondo l'art. 6 e l'Allegato III, valutando se si applica la deroga dell'art. 6, par. 3, e che cosa comporta;
3. elencare e applicare gli obblighi del deployer dell'art. 26 e il diritto alla spiegazione dell'art. 86;
4. impostare una valutazione d'impatto sui diritti fondamentali (art. 27) e coordinarla con la valutazione d'impatto sulla protezione dei dati del GDPR;
5. descrivere gli obblighi di registrazione nella banca dati dell'UE per i deployer pubblici;
6. redigere i requisiti essenziali di un capitolato per l'acquisto di un sistema di IA;
7. motivare un provvedimento adottato con il supporto di un sistema di IA rispettando la L. 132/2025 e i principi della giurisprudenza amministrativa.

## Come è organizzato
Il libro segue il percorso di un sistema di IA nel Comune: capire se è un sistema di IA e chi è il fornitore (cap. 1), classificarlo (cap. 2), conoscere gli obblighi d'uso (cap. 3), valutarne l'impatto (cap. 4), registrarlo e documentarlo (cap. 5), acquistarlo (cap. 6), usarlo nei provvedimenti (cap. 7), pianificare l'adeguamento nel tempo (cap. 8). Un caso guida accompagna tutti i capitoli: il sistema **SostegnoCasa**, un software che il Comune valuta di acquistare per istruire le domande di contributo per l'affitto.

I riquadri **Approfondimento** contengono precisazioni ed eccezioni; quelli **Attenzione** gli errori frequenti; quelli **In pratica** indicazioni operative.

## Quanto tempo serve
In aula circa 7 ore, con esercitazioni sul caso guida. Per lo studio individuale calcola 5-6 ore.

## Avvertenze
Norme aggiornate all'8 dicembre 2026, tenendo conto del Regolamento (UE) 2026/1744 (Digital Omnibus sull'IA). Il libro è uno strumento di formazione e non sostituisce il parere degli uffici competenti né la lettura del testo vigente delle norme.

# 0. Ripasso mirato

## Che cosa serve dal livello base
In questa sezione richiamiamo solo i concetti che il livello medio usa di continuo. Se qualcuno ti è poco chiaro, rileggi il capitolo indicato del livello base.

| Concetto | In breve | Livello base |
|---|---|---|
| AI Act | Regolamento (UE) 2024/1689, direttamente applicabile, modificato dal Reg. (UE) 2026/1744 | Cap. 0 |
| Sistema di IA | Sistema automatizzato che deduce dall'input come generare output; criterio decisivo: l'inferenza | Cap. 1 |
| Approccio basato sul rischio | Regole più severe quanto più l'uso è rischioso; livelli che possono sommarsi | Cap. 2 |
| Pratiche vietate | Art. 5: punteggio sociale, emozioni al lavoro e a scuola, biometria in tempo reale, ecc. | Cap. 3 |
| Alto rischio | Prodotti regolati (Allegato I) e ambiti sensibili (Allegato III) | Cap. 4 |
| Fornitore e deployer | Chi sviluppa e immette sul mercato o mette in servizio; chi usa sotto la propria autorità | Cap. 5 |
| Trasparenza | Art. 50: chatbot, contenuti sintetici, deepfake, testi di interesse pubblico | Cap. 6 |
| L. 132/2025, art. 14 | IA strumentale e di supporto; la persona resta l'unica responsabile; conoscibilità e tracciabilità; misure formative | Cap. 7 |

## Le date che useremo

| Data | Che cosa si applica |
|---|---|
| 2 febbraio 2025 | Divieti (art. 5) e alfabetizzazione (art. 4) |
| 2 agosto 2025 | Modelli per finalità generali, governance, sanzioni |
| 2 agosto 2026 | Trasparenza (art. 50) e applicazione generale |
| 2 dicembre 2026 | Nuovi divieti (deepfake sessuali, materiale pedopornografico); termine per la marcatura dei contenuti dei sistemi generativi già sul mercato |
| 2 dicembre 2027 | Obblighi per i sistemi ad alto rischio dell'Allegato III |
| 2 agosto 2028 | Obblighi per i sistemi ad alto rischio dell'Allegato I |
| 2 agosto 2030 | Termine per i sistemi ad alto rischio destinati alle autorità pubbliche già in uso |

## Una correzione rispetto al livello base
Al livello base abbiamo presentato i quattro livelli di rischio come una piramide. È una semplificazione. Più precisamente, l'AI Act contiene **blocchi di regole distinti** che si applicano a uno stesso sistema in modo cumulativo: divieti (art. 5), requisiti e obblighi per l'alto rischio (capo III), obblighi di trasparenza (art. 50), regole per i modelli per finalità generali (capo V), obbligo di alfabetizzazione (art. 4). Un chatbot ad alto rischio basato su un modello per finalità generali è soggetto a tre blocchi insieme. Per questo, in questo libro, classificare un sistema significa passare in rassegna tutti i blocchi, non collocarlo in un solo gradino.

# 1. Definizione e ambito con precisione

## In questo capitolo
- Applicare la definizione di sistema di IA ai casi limite, con l'aiuto delle linee guida della Commissione.
- Conoscere le esclusioni dall'ambito di applicazione (art. 2).
- Individuare quando il Comune assume gli obblighi del fornitore (art. 25).

## Perché ci interessa
Il fornitore di SostegnoCasa presenta il prodotto come "algoritmo intelligente". Il responsabile dei servizi sociali vuole sapere se l'AI Act si applica davvero, e se il Comune, che chiede di personalizzare il software con i propri criteri di punteggio, resta un semplice utilizzatore o diventa qualcosa di più.

## La definizione, elemento per elemento
Al livello base abbiamo isolato il criterio dell'inferenza. Più precisamente, la Commissione europea, nelle linee guida sulla definizione di sistema di IA pubblicate nel febbraio 2025, scompone l'art. 3, punto 1, in sette elementi: (1) sistema basato su macchine; (2) progettato per funzionare con livelli di autonomia variabili; (3) che può presentare adattabilità dopo la diffusione; (4) per obiettivi espliciti o impliciti; (5) che deduce dall'input come generare output; (6) output quali previsioni, contenuti, raccomandazioni o decisioni; (7) che possono influenzare ambienti fisici o virtuali.

Non tutti gli elementi devono essere presenti in ogni momento: l'adattabilità, per esempio, è eventuale ("può presentare"). L'elemento qualificante resta la **capacità di inferenza**, che le linee guida collegano alle tecniche di apprendimento automatico (supervisionato, non supervisionato, per rinforzo, profondo) e agli approcci basati sulla logica e sulla conoscenza.

> **Approfondimento.** Le linee guida indicano alcune categorie che, pur facendo calcoli anche sofisticati, di regola restano fuori dalla definizione perché la loro capacità di inferenza è limitata: per esempio i sistemi che migliorano l'ottimizzazione matematica con metodi consolidati, l'elaborazione di base dei dati (ordinare, filtrare, calcolare statistiche descrittive), l'euristica classica, i sistemi di previsione semplici basati su regole statistiche elementari (come la media storica). Le linee guida non sono vincolanti: l'interpretazione definitiva spetta alla Corte di giustizia dell'UE. La valutazione va fatta caso per caso, sul funzionamento effettivo.

## Esempi svolti
**SostegnoCasa.** Dalla documentazione tecnica risulta che il software usa un modello addestrato su dieci anni di domande di contributo di diversi Comuni per stimare il "rischio di dichiarazione non veritiera" e proporre un punteggio. Il modello ha ricavato dai dati i fattori e il loro peso: c'è inferenza. *È un sistema di IA.*

**La graduatoria con formula pubblicata nel bando.** Un software calcola il punteggio sommando i punti previsti dal bando (ISEE, componenti del nucleo, presenza di disabili). Le regole sono quelle del bando, scritte da persone. *Non è un sistema di IA*, anche se il fornitore lo chiama "algoritmo".

**Il cruscotto di previsione delle domande.** Stima il numero di domande dell'anno prossimo come media degli ultimi tre anni. È una previsione semplice basata su una regola statistica elementare. *Di regola non è un sistema di IA* secondo le linee guida.

> **Attenzione.** Il nome commerciale non conta: "algoritmo intelligente", "smart", "powered by AI" sono etichette di marketing. Conta il funzionamento descritto nella documentazione tecnica. Se il fornitore non sa o non vuole spiegarlo, è già un segnale da registrare nella valutazione dell'offerta.

## L'ambito di applicazione (art. 2)
L'art. 2 stabilisce a chi e a che cosa si applica l'AI Act. Per il Comune contano soprattutto due aspetti.

**Chi è soggetto.** Fornitori che immettono sul mercato o mettono in servizio sistemi nell'Unione, ovunque abbiano sede; deployer stabiliti o situati nell'Unione; fornitori e deployer di Paesi terzi quando l'output del sistema è utilizzato nell'Unione; importatori e distributori; rappresentanti autorizzati dei fornitori extra-UE; persone interessate che si trovano nell'Unione.

Due ruoli che al livello base non avevamo visto: l'**importatore** è chi, stabilito nell'Unione, immette sul mercato un sistema che reca il nome di un soggetto di un Paese terzo; il **distributore** è chi, nella catena di fornitura, mette a disposizione un sistema già immesso sul mercato (per esempio un rivenditore o un integratore che rivende licenze). Fornitori, deployer, importatori, distributori e rappresentanti autorizzati sono chiamati insieme **operatori**.

**Che cosa è escluso.** Tra le esclusioni principali: i sistemi usati esclusivamente per scopi militari, di difesa o di sicurezza nazionale; i sistemi sviluppati e messi in servizio al solo scopo di ricerca e sviluppo scientifici; le attività di ricerca, prova e sviluppo prima dell'immissione sul mercato (ma le prove in condizioni reali non sono escluse); l'uso da parte di persone fisiche per attività puramente personali e non professionali; alcuni sistemi rilasciati con licenza libera e open source, salvo che siano ad alto rischio, vietati o soggetti all'art. 50.

> **Attenzione.** La "sperimentazione" non è un'esclusione generale. Un progetto pilota in cui il Comune usa SostegnoCasa su domande reali, con effetti sui cittadini, non è ricerca prima dell'immissione sul mercato: è uso. Gli obblighi si applicano.

L'art. 2 ricorda anche che l'AI Act non pregiudica il GDPR: i due regolamenti si applicano insieme. Ogni volta che un sistema di IA tratta dati personali, il Comune deve rispettare entrambi.

## Quando il Comune diventa fornitore (art. 25)
Al livello base abbiamo detto che chi cambia lo scopo o il funzionamento di un sistema può assumersi gli obblighi del fornitore. Più precisamente, l'art. 25 stabilisce che un distributore, un importatore, un deployer o un altro terzo è considerato fornitore di un sistema ad alto rischio, con tutti gli obblighi dell'art. 16, in tre casi:

1. appone il proprio **nome o marchio** su un sistema ad alto rischio già immesso sul mercato o messo in servizio (salvo accordi contrattuali che ripartiscano diversamente gli obblighi);
2. apporta una **modifica sostanziale** a un sistema ad alto rischio, in modo che resti ad alto rischio;
3. **modifica la finalità prevista** di un sistema di IA, compreso un sistema per finalità generali, che non era ad alto rischio, in modo che lo diventi.

In questi casi il fornitore originario non è più considerato fornitore di quel sistema specifico, ma deve cooperare e fornire le informazioni e l'assistenza tecnica necessarie.

Una **modifica sostanziale** è una modifica non prevista nella valutazione di conformità iniziale, che incide sulla conformità ai requisiti o cambia la finalità prevista. La **finalità prevista** è l'uso a cui il fornitore destina il sistema, come descritto nelle istruzioni per l'uso e nella documentazione.

## Esempi svolti
**Parametrizzare SostegnoCasa.** Il Comune inserisce le soglie ISEE e i criteri del proprio bando nei campi di configurazione previsti dal software. È un uso secondo le istruzioni: il Comune resta deployer.

**Riaddestrare SostegnoCasa.** Il Comune chiede al proprio personale informatico di riaddestrare il modello sui soli dati comunali, cambiando le variabili usate. Se la modifica non era prevista dal fornitore nella valutazione di conformità, è una modifica sostanziale: il Comune diventa fornitore, con tutti gli obblighi. Prima di farlo serve una decisione consapevole e un accordo con il fornitore.

**Usare un assistente generativo per pre-valutare le domande.** Un ufficio decide di usare l'assistente di scrittura generativo, acquistato per redigere testi, per leggere le domande di contributo e proporre "accogliere" o "respingere". Ha cambiato la finalità di un sistema per finalità generali facendolo diventare un sistema dell'Allegato III, punto 5: è il terzo caso dell'art. 25. Il Comune diventerebbe fornitore di un sistema ad alto rischio che nessuno ha progettato né verificato per quell'uso. È una scelta da evitare.

> **In pratica.** Ogni richiesta di "riaddestrare", "personalizzare il modello", "usare lo strumento anche per..." va valutata prima con il RTD e il fornitore: la domanda chiave è se l'intervento è previsto dalle istruzioni per l'uso.

## Riepilogo
- La definizione ha sette elementi; l'inferenza è decisiva; le linee guida della Commissione aiutano nei casi limite ma non sono vincolanti.
- L'ambito è ampio; le esclusioni sono tassative e la sperimentazione su casi reali non è esclusa.
- AI Act e GDPR si applicano insieme.
- Il Comune diventa fornitore se appone il suo nome, modifica in modo sostanziale o cambia la finalità rendendo il sistema ad alto rischio (art. 25).

## Domande di autoverifica
1. Un fornitore descrive come "IA" un software che calcola le graduatorie applicando i punteggi del bando. Come valuti la qualificazione?
2. Un progetto pilota usa un sistema di IA su domande reali di cittadini per sei mesi. È escluso dall'AI Act in quanto sperimentazione? Perché?
3. Indica i tre casi in cui un deployer diventa fornitore secondo l'art. 25.
4. Che cos'è la finalità prevista di un sistema e perché è importante?

# 2. Classificare l'alto rischio

## In questo capitolo
- Applicare una procedura completa di classificazione di un sistema di IA.
- Classificare i sistemi secondo l'art. 6 e l'Allegato III.
- Valutare la deroga dell'art. 6, par. 3, e la regola sulla profilazione.

## Perché ci interessa
Il fornitore di SostegnoCasa sostiene che il suo prodotto "non è ad alto rischio, perché la decisione finale la prende sempre l'operatore". Ha ragione? Da questa risposta dipende quasi tutto ciò che il Comune dovrà fare.

## La procedura in sette domande
Classificare un sistema significa porsi, in ordine, queste domande. Le prime due possono chiudere la valutazione.

| N. | Domanda | Se sì | Norma |
|---|---|---|---|
| 1 | È un sistema di IA? | Prosegui | Art. 3, punto 1 |
| 2 | L'uso rientra in una pratica vietata? | Stop: non si può usare | Art. 5 |
| 3 | È componente di sicurezza di un prodotto dell'Allegato I soggetto a verifica di terzi, o è esso stesso tale prodotto? | Alto rischio (Allegato I) | Art. 6, par. 1 |
| 4 | L'uso rientra in uno degli ambiti dell'Allegato III? | Alto rischio, salvo la domanda 5 | Art. 6, par. 2 |
| 5 | Si applica la deroga? (mai in caso di profilazione) | Non alto rischio, con documentazione e registrazione | Art. 6, par. 3-4 |
| 6 | Interagisce con le persone, genera contenuti, riconosce emozioni? | Obblighi di trasparenza | Art. 50 |
| 7 | È basato su un modello per finalità generali? | Informazioni del fornitore del modello lungo la catena | Capo V |

## L'Allegato III nel dettaglio per un Comune
Al livello base abbiamo visto gli ambiti principali. Ecco le voci che un Comune incontra più spesso, con la formulazione precisa.

| Punto | Voce | Esempi nel Comune |
|---|---|---|
| 1, lett. a) | Identificazione biometrica remota (esclusa la verifica uno a uno) | Riconoscimento facciale su immagini registrate |
| 1, lett. c) | Riconoscimento delle emozioni (dove non vietato) | Analisi delle emozioni dei cittadini in un'indagine di soddisfazione con telecamere |
| 3, lett. a) | Accesso, ammissione o assegnazione agli istituti di istruzione e formazione professionale | Ammissione a corsi della scuola civica; caso dubbio: nidi d'infanzia |
| 3, lett. b) | Valutazione dei risultati dell'apprendimento | Valutazione automatica dei corsi di formazione professionale comunali |
| 4, lett. a) | Assunzione o selezione: annunci mirati, analisi e filtro delle candidature, valutazione dei candidati | Preselezione dei concorsi, valutazione dei curricula |
| 4, lett. b) | Decisioni su condizioni di lavoro, promozioni, cessazioni, assegnazione dei compiti in base al comportamento o a caratteristiche personali, monitoraggio e valutazione delle prestazioni | Sistemi di valutazione della performance del personale |
| 5, lett. a) | Valutazione da parte di autorità pubbliche dell'ammissibilità a prestazioni e servizi di assistenza pubblica essenziali, e concessione, riduzione, revoca o recupero | Contributi sociali, contributi affitto, agevolazioni tariffarie per fasce deboli, servizi socio-assistenziali |
| 5, lett. d) | Valutazione e classificazione delle chiamate di emergenza, invio e priorità dei servizi di primo soccorso | Centrali operative che smistano le chiamate urgenti |

> **Attenzione.** Non tutto ciò che è "delicato" è nell'Allegato III. Un sistema che seleziona le posizioni tributarie da sottoporre ad accertamento non rientra nel punto 5 (che riguarda le prestazioni di assistenza, non i tributi) né nel punto 6 (che riguarda le autorità di contrasto dei reati). Non è ad alto rischio per l'AI Act, ma è profilazione ai sensi del GDPR: si applicano gli artt. 21-22 GDPR, la valutazione d'impatto sulla protezione dei dati e le regole sul procedimento.

## La deroga dell'art. 6, par. 3
Un sistema che rientra nell'Allegato III **non** è considerato ad alto rischio se non presenta un rischio significativo di danno per la salute, la sicurezza o i diritti fondamentali, anche perché non influenza materialmente il risultato del processo decisionale. Questo avviene se ricorre almeno una di queste condizioni:

| Lettera | Condizione | Esempio |
|---|---|---|
| a) | Il sistema esegue un **compito procedurale limitato** | Estrae i dati dai moduli e li trascrive nei campi del gestionale |
| b) | **Migliora il risultato di un'attività umana già completata** | Rilegge la lettera già scritta dall'operatore e ne migliora il linguaggio |
| c) | **Rileva schemi decisionali** o deviazioni da schemi precedenti, senza sostituire né influenzare la valutazione umana già completata senza un'adeguata revisione umana | Segnala a posteriori che un istruttore ha valutato in modo difforme da come fa di solito, per un controllo di coerenza |
| d) | Esegue un **compito preparatorio** a una valutazione rilevante per l'Allegato III | Traduce i documenti allegati alla domanda; li ordina per tipo |

**La regola sulla profilazione.** In ogni caso, un sistema dell'Allegato III è **sempre** considerato ad alto rischio se effettua la profilazione di persone fisiche. La deroga non si applica.

**Chi valuta e come.** La valutazione la fa il **fornitore**, che deve documentarla prima dell'immissione sul mercato o della messa in servizio, registrare il sistema nella banca dati dell'UE (art. 49, par. 2) e fornire la documentazione alle autorità che la chiedono (art. 6, par. 4). Il Comune, come deployer, non "decide" la deroga, ma deve chiedere e leggere quella documentazione: se la deroga non regge e il Comune usa il sistema per un'attività dell'Allegato III, il rischio ricade anche sull'amministrazione.

## Esempio svolto: SostegnoCasa
Applichiamo le sette domande.

1. **È IA?** Sì: modello addestrato che stima un rischio e propone un punteggio (cap. 1).
2. **Pratica vietata?** Va controllato: il sistema usa solo dati pertinenti alla domanda di contributo? Se incrociasse dati su comportamenti sociali scollegati (segnalazioni, multe) per penalizzare, si avvicinerebbe al punteggio sociale. Dalla documentazione risultano solo dati della domanda e dell'ISEE: non vietato.
3. **Allegato I?** No: non è un componente di sicurezza di un prodotto regolato.
4. **Allegato III?** Sì: punto 5, lett. a), valutazione dell'ammissibilità a una prestazione di assistenza pubblica e determinazione dell'importo.
5. **Deroga?** Il fornitore dice: "decide l'operatore". Ma il sistema propone un punteggio e stima un "rischio di dichiarazione non veritiera" della singola persona: non è un compito procedurale limitato né preparatorio, e influenza materialmente il risultato. Inoltre valuta aspetti della situazione economica e dell'affidabilità di una persona: è **profilazione**. La deroga è esclusa. *Alto rischio.*
6. **Trasparenza?** Non interagisce direttamente con i cittadini: nessun obbligo dell'art. 50 (salvo eventuali moduli conversazionali).
7. **Modello per finalità generali?** No, è un modello specifico.

Conclusione: SostegnoCasa è un sistema ad alto rischio. L'argomento "decide l'operatore" non basta, perché la deroga riguarda il **tipo di compito** svolto dal sistema e non la presenza formale di una firma umana a valle.

> **Attenzione.** È l'errore di classificazione più frequente. La presenza di un operatore che firma è un obbligo (sorveglianza umana), non un modo per uscire dall'alto rischio.

## Altri esempi brevi

| Sistema | Classificazione | Motivo |
|---|---|---|
| Software che estrae i dati dai moduli cartacei delle domande e li inserisce nel gestionale | Allegato III, ma deroga (lett. a) | Compito procedurale limitato, nessuna valutazione della persona |
| Sistema che ordina i candidati di un concorso per "affinità al profilo" | Alto rischio | Allegato III, punto 4, lett. a); valuta i candidati, profilazione |
| Strumento che migliora la leggibilità delle lettere già scritte dagli assistenti sociali | Allegato III solo indirettamente; deroga (lett. b) | Migliora un'attività umana completata |
| Chatbot che spiega come presentare domanda di contributo | Non Allegato III | Informa, non valuta l'ammissibilità; obblighi dell'art. 50 |
| Sistema che smista le PEC tra gli uffici | Non Allegato III | Nessun ambito sensibile |

## Riepilogo
- Classificare significa passare in rassegna tutti i blocchi di regole, con sette domande.
- L'Allegato III, punto 5, lett. a), riguarda molte attività dei servizi sociali.
- La deroga dell'art. 6, par. 3, dipende dal tipo di compito, non dalla presenza di un operatore.
- La profilazione esclude sempre la deroga.
- La valutazione della deroga la documenta il fornitore; il Comune deve chiederla e verificarla.

## Domande di autoverifica
1. Elenca le quattro condizioni della deroga dell'art. 6, par. 3.
2. Perché l'argomento "decide sempre l'operatore" non basta a escludere l'alto rischio?
3. Un sistema che seleziona le posizioni da sottoporre ad accertamento IMU è ad alto rischio per l'AI Act? Quali regole si applicano comunque?
4. Classifica un sistema che ordina i candidati a un concorso per "affinità al profilo".

# 3. Gli obblighi del Comune come deployer

## In questo capitolo
- Elencare e applicare gli obblighi del deployer di sistemi ad alto rischio (art. 26).
- Organizzare la sorveglianza umana.
- Applicare il diritto alla spiegazione (art. 86).

## Perché ci interessa
Il Comune ha deciso: acquisterà SostegnoCasa. Ora il responsabile dei servizi sociali deve sapere che cosa fare, chi lo fa e come dimostrarlo. L'art. 26 è la "lista di controllo" del deployer.

## Gli obblighi dell'art. 26, paragrafo per paragrafo
Gli obblighi si applicano ai sistemi ad alto rischio dal 2 dicembre 2027 (dal 2 agosto 2028 per quelli dell'Allegato I); per i sistemi destinati alle autorità pubbliche già in uso, entro il 2 agosto 2030 (cap. 8).

| Par. | Obbligo | Che cosa significa per il Comune |
|---|---|---|
| 1 | Usare il sistema secondo le istruzioni per l'uso, con misure tecniche e organizzative adeguate | Le istruzioni del fornitore diventano una procedura interna |
| 2 | Affidare la sorveglianza umana a persone fisiche con competenza, formazione e autorità necessarie, e con il sostegno necessario | Atto di incarico dei sorveglianti; formazione specifica |
| 4 | Nella misura in cui controlla i dati di input, garantire che siano pertinenti e sufficientemente rappresentativi rispetto alla finalità | Controlli sui dati caricati; niente dati estranei |
| 5 | Monitorare il funzionamento; informare fornitore e autorità di vigilanza dei rischi; sospendere l'uso in caso di rischio; segnalare gli incidenti gravi | Procedura di monitoraggio e di segnalazione |
| 6 | Conservare i log generati automaticamente, sotto il proprio controllo, per un periodo adeguato e comunque di almeno sei mesi | Clausola contrattuale e conservazione |
| 7 | Prima di mettere in servizio o usare il sistema sul luogo di lavoro, informare i rappresentanti dei lavoratori e i lavoratori interessati | Informativa ai sindacati e al personale, se il sistema riguarda i lavoratori |
| 8 | Le autorità pubbliche rispettano gli obblighi di registrazione dell'art. 49; non usano un sistema non registrato nella banca dati dell'UE e ne informano fornitore o distributore | Controllo della registrazione prima dell'uso (cap. 5) |
| 9 | Usare le informazioni del fornitore (art. 13) per la valutazione d'impatto sulla protezione dei dati (art. 35 GDPR) | DPIA basata sulla documentazione tecnica (cap. 4) |
| 11 | Informare le persone fisiche che sono soggette all'uso di un sistema dell'Allegato III che adotta o assiste decisioni che le riguardano | Informativa ai richiedenti il contributo |
| 12 | Cooperare con le autorità competenti | Fornire documenti e accesso su richiesta |

(Il par. 3 precisa che questi obblighi lasciano liberi i deployer di organizzare le proprie risorse; il par. 10 riguarda l'identificazione biometrica a posteriori da parte delle autorità di contrasto.)

## La sorveglianza umana
La **sorveglianza umana** è prevista su due piani. Il fornitore deve progettare il sistema in modo che possa essere efficacemente supervisionato (art. 14): con strumenti per capirne capacità e limiti, interpretarne l'output, decidere di non usarlo, ignorarne o annullarne l'output, interromperlo. Il deployer deve affidare questa sorveglianza a persone adatte (art. 26, par. 2).

L'art. 14 chiede che le persone incaricate siano messe in grado, tra l'altro, di restare consapevoli della possibile tendenza a fare automaticamente affidamento sull'output: la **distorsione dell'automazione** (*automation bias*). È il fenomeno per cui, quando una macchina propone una risposta, tendiamo ad accettarla anche quando sbaglia, soprattutto se siamo sotto pressione.

Una sorveglianza efficace, nel Comune, ha cinque ingredienti:

1. **chi**: persone nominate per iscritto, con competenza nella materia (per SostegnoCasa, assistenti sociali e istruttori esperti dei contributi);
2. **formazione**: sul funzionamento del sistema, sui suoi limiti dichiarati, sui casi in cui sbaglia;
3. **autorità**: il potere effettivo di discostarsi dalla proposta senza dover giustificare la scelta più di quanto si giustifica l'adesione;
4. **tempo**: carichi di lavoro che consentano un controllo reale, non una firma a catena;
5. **strumenti**: possibilità di vedere su quali elementi si basa la proposta e di registrare il dissenso.

> **Attenzione.** Se gli operatori confermano il 99% delle proposte in pochi secondi, la sorveglianza è solo formale. Il monitoraggio deve misurarlo (per esempio la percentuale di proposte modificate e il tempo medio di revisione) e intervenire.

## Esempio svolto: la procedura d'uso di SostegnoCasa
1. **Ricezione della domanda**: l'istruttore verifica completezza e documenti (attività umana).
2. **Caricamento dei dati**: solo i dati previsti dalle istruzioni, controllati (par. 4).
3. **Proposta del sistema**: punteggio e indicatori, con gli elementi che li hanno determinati.
4. **Revisione**: l'istruttore valuta la proposta sulla base del fascicolo, conferma o modifica; se modifica, annota il motivo; se il sistema segnala un "rischio di dichiarazione non veritiera", il caso va a un controllo documentale, mai a un rigetto automatico.
5. **Decisione**: il responsabile del procedimento adotta il provvedimento motivato (cap. 7).
6. **Registrazione**: i log restano conservati almeno sei mesi (in pratica, per tutta la durata del possibile contenzioso, coordinandosi con la conservazione del fascicolo e con il GDPR).
7. **Monitoraggio mensile**: proposte modificate, reclami, differenze per gruppi di richiedenti; anomalie segnalate al fornitore.

## Informare i lavoratori e le persone
**I lavoratori (par. 7).** Se il sistema riguarda il personale (per esempio un sistema di valutazione delle prestazioni o di assegnazione dei compiti, Allegato III, punto 4), prima dell'uso vanno informati i rappresentanti dei lavoratori e i lavoratori interessati. In Italia si aggiungono gli obblighi informativi sui sistemi automatizzati previsti per il datore di lavoro (art. 1-bis del d.lgs. 152/1997, richiamato dall'art. 11 della L. 132/2025) e le regole sui controlli a distanza.

**Le persone interessate (par. 11).** Chi presenta domanda di contributo deve sapere che un sistema di IA ad alto rischio assiste la decisione. Il modo più semplice è inserire l'informazione nel modulo di domanda e nell'informativa privacy, in linguaggio chiaro.

## Il diritto alla spiegazione (art. 86)
Una persona destinataria di una decisione presa dal deployer sulla base dell'output di un sistema ad alto rischio dell'Allegato III (escluso il punto 2), che produce effetti giuridici o la incide in modo analogo e che ritiene abbia conseguenze negative per la sua salute, sicurezza o diritti fondamentali, ha diritto di ottenere dal deployer **spiegazioni chiare e significative sul ruolo del sistema di IA nella procedura decisionale e sui principali elementi della decisione**.

Il diritto non si applica quando il diritto dell'Unione o nazionale prevede eccezioni o limiti, e vale solo se il diritto dell'Unione non lo garantisce già in altro modo. In un procedimento amministrativo italiano si affianca all'obbligo di motivazione e al diritto di accesso (L. 241/1990): in pratica una buona motivazione (cap. 7) è anche la prima risposta all'art. 86.

## Riepilogo
- L'art. 26 elenca gli obblighi del deployer: istruzioni, sorveglianza umana, dati di input, monitoraggio, log, informazione, registrazione, DPIA, cooperazione.
- La sorveglianza umana richiede persone competenti, formate, con autorità, tempo e strumenti.
- La distorsione dell'automazione è il rischio principale: va misurata e contrastata.
- Lavoratori e persone interessate vanno informati prima dell'uso.
- L'art. 86 dà diritto a spiegazioni sul ruolo dell'IA nella decisione.

## Domande di autoverifica
1. Quali sono i cinque ingredienti di una sorveglianza umana efficace?
2. Per quanto tempo minimo vanno conservati i log di un sistema ad alto rischio?
3. Che cos'è la distorsione dell'automazione e come la si può misurare?
4. Chi deve informare il Comune prima di usare un sistema di valutazione delle prestazioni del personale?
5. Che cosa può chiedere un cittadino in base all'art. 86?

# 4. FRIA e DPIA

## In questo capitolo
- Individuare quando il Comune deve svolgere la valutazione d'impatto sui diritti fondamentali.
- Impostarne i contenuti.
- Coordinarla con la valutazione d'impatto sulla protezione dei dati.

## Perché ci interessa
Prima di usare SostegnoCasa il Comune deve chiedersi: quali persone saranno toccate dal sistema, che cosa può andare storto e come lo eviteremo? L'AI Act trasforma queste domande in un documento obbligatorio.

## La FRIA: chi deve farla
La **valutazione d'impatto sui diritti fondamentali** (in inglese *Fundamental Rights Impact Assessment*, **FRIA**) è prevista dall'art. 27. Va svolta, **prima del primo uso** di un sistema ad alto rischio dell'art. 6, par. 2 (Allegato III), escluso il punto 2 (infrastrutture critiche), da:

- i deployer che sono **organismi di diritto pubblico** (il Comune lo è);
- i deployer privati che **forniscono servizi pubblici** (per esempio una cooperativa che gestisce un servizio sociale per conto del Comune);
- i deployer dei sistemi per il merito creditizio e per le assicurazioni vita e malattia (Allegato III, punto 5, lett. b e c).

Per il Comune, quindi: ogni sistema ad alto rischio dell'Allegato III che usa richiede una FRIA. Se il servizio è affidato a un gestore esterno che usa il sistema, la FRIA spetta al gestore, ma il Comune deve prevederla nel contratto di affidamento.

## I contenuti della FRIA
L'art. 27, par. 1, elenca sei contenuti minimi:

| Lettera | Contenuto | SostegnoCasa |
|---|---|---|
| a) | Descrizione dei processi del deployer in cui il sistema è usato, in linea con la finalità prevista | Istruttoria delle domande di contributo affitto, dalla ricezione alla proposta di punteggio |
| b) | Periodo e frequenza d'uso | Due bandi l'anno, circa 1.500 domande ciascuno |
| c) | Categorie di persone e gruppi che possono essere interessati | Nuclei in affitto a basso reddito; sottogruppi: anziani soli, famiglie numerose, cittadini stranieri, persone con disabilità |
| d) | Rischi specifici di danno per quelle categorie, tenendo conto delle informazioni del fornitore (art. 13) | Esclusione ingiusta di nuclei con redditi irregolari; penalizzazione di chi presenta documenti in lingua straniera; segnalazioni di "rischio" non motivate |
| e) | Misure di sorveglianza umana, secondo le istruzioni per l'uso | Revisione di ogni proposta; nessun rigetto senza esame del fascicolo; sorveglianti nominati e formati |
| f) | Misure da adottare se i rischi si concretizzano, compresi governance interna e meccanismi di reclamo | Sospensione del sistema; riesame d'ufficio; canale di reclamo; comitato di monitoraggio |

## Procedura e aggiornamento
- La FRIA si fa **prima del primo uso**. Per casi simili si può fare affidamento su valutazioni precedenti o su quelle del fornitore, ma va **aggiornata** se uno degli elementi cambia.
- Il deployer **notifica i risultati all'autorità di vigilanza del mercato** (in Italia l'ACN, L. 132/2025, art. 20), presentando il modello compilato. L'Ufficio per l'IA della Commissione deve predisporre un modello di questionario, anche in forma automatizzata.
- Se gli obblighi sono già in parte soddisfatti dalla DPIA, la FRIA la **integra** (art. 27, par. 4).

## La DPIA: che cosa la distingue
La **valutazione d'impatto sulla protezione dei dati** (*Data Protection Impact Assessment*, **DPIA**) è prevista dall'art. 35 GDPR quando un trattamento può presentare un rischio elevato per i diritti e le libertà delle persone, in particolare in caso di valutazione sistematica e globale di aspetti personali basata su un trattamento automatizzato, compresa la profilazione, o di trattamento su larga scala di categorie particolari di dati. L'art. 26, par. 9, dell'AI Act chiede al deployer di usare le informazioni del fornitore per svolgerla.

| | FRIA (AI Act, art. 27) | DPIA (GDPR, art. 35) |
|---|---|---|
| Oggetto | Tutti i diritti fondamentali (non discriminazione, dignità, accesso ai servizi, buona amministrazione, ricorso effettivo...) | Diritti e libertà rispetto al trattamento dei dati personali |
| Presupposto | Sistema ad alto rischio dell'Allegato III usato da un ente pubblico o da chi fornisce servizi pubblici (e altri casi) | Trattamento che presenta un rischio elevato |
| Chi | Deployer | Titolare del trattamento, sentito il DPO |
| Notifica | All'autorità di vigilanza del mercato | Consultazione preventiva del Garante solo se il rischio residuo resta elevato |
| Quando | Prima del primo uso | Prima del trattamento |

## Come non fare due volte lo stesso lavoro
Per SostegnoCasa servono entrambe: è un sistema ad alto rischio (FRIA) e tratta dati personali con profilazione (DPIA). La soluzione pratica è un **unico documento integrato**, con:

1. una parte comune: descrizione del processo, del sistema, dei dati, delle persone coinvolte, della sorveglianza umana;
2. una sezione GDPR: base giuridica, necessità e proporzionalità, minimizzazione, conservazione, sicurezza, diritti degli interessati;
3. una sezione diritti fondamentali: non discriminazione e analisi per sottogruppi, accesso effettivo alla prestazione, reclami e rimedi;
4. un piano di misure con responsabili e scadenze;
5. il parere del DPO e la firma del responsabile del servizio.

> **In pratica.** Coinvolgi fin dall'inizio il DPO, il RTD, l'ufficio che usa il sistema e, se possibile, chi rappresenta le persone interessate (per esempio i servizi del terzo settore che conoscono le famiglie). I rischi per i sottogruppi si vedono meglio da vicino.

> **Attenzione.** Copiare la valutazione del fornitore non basta. Il fornitore conosce il sistema; solo il Comune conosce il proprio contesto: chi sono i richiedenti, come lavorano gli uffici, quali reclami arrivano.

## Riepilogo
- La FRIA (art. 27) è obbligatoria per il Comune prima del primo uso di un sistema ad alto rischio dell'Allegato III (escluso il punto 2).
- Ha sei contenuti minimi, va aggiornata e notificata all'autorità di vigilanza del mercato.
- La DPIA (art. 35 GDPR) riguarda il trattamento dei dati; la FRIA tutti i diritti fondamentali.
- Un documento integrato evita duplicazioni.

## Domande di autoverifica
1. Una cooperativa che gestisce per il Comune lo sportello per l'assistenza domiciliare usa un sistema ad alto rischio dell'Allegato III, punto 5, lett. a). Chi deve fare la FRIA?
2. Elenca i sei contenuti minimi della FRIA.
3. Indica due differenze tra FRIA e DPIA.
4. A chi si notificano i risultati della FRIA in Italia?

# 5. Registrazione e documentazione

## In questo capitolo
- Descrivere gli obblighi di registrazione nella banca dati dell'UE per i deployer pubblici.
- Organizzare il fascicolo del sistema di IA.

## Perché ci interessa
Il giorno in cui SostegnoCasa entra in funzione, l'autorità di vigilanza o un giudice potrebbero chiedere: il sistema era registrato? Chi lo sorvegliava? Su quali basi è stato scelto? Se le risposte non sono scritte, per il diritto non esistono.

## La banca dati dell'UE
L'art. 71 istituisce una **banca dati dell'UE** dei sistemi ad alto rischio, gestita dalla Commissione. Vi si registrano:

- i **fornitori** (e i rappresentanti autorizzati), che registrano se stessi e il sistema prima dell'immissione sul mercato (art. 49, par. 1), anche quando hanno concluso, con la deroga dell'art. 6, par. 3, che il sistema non è ad alto rischio (art. 49, par. 2);
- i **deployer che sono autorità pubbliche** (o che agiscono per loro conto), che prima di mettere in servizio o usare un sistema ad alto rischio dell'Allegato III (escluso il punto 2) devono **registrarsi, selezionare il sistema e registrarne l'uso** (art. 49, par. 3).

Per i sistemi dei punti 1 (biometria), 6 (attività di contrasto) e 7 (migrazione) dell'Allegato III la registrazione avviene in una sezione sicura non pubblica (art. 49, par. 4). Per gli altri, le informazioni sono in gran parte accessibili al pubblico: chiunque può vedere quali sistemi ad alto rischio un'amministrazione usa.

Ricorda l'art. 26, par. 8: un'autorità pubblica **non può usare** un sistema ad alto rischio che non risulta registrato dal fornitore nella banca dati; in quel caso deve informarne il fornitore o il distributore.

> **Approfondimento.** Il Digital Omnibus ha semplificato alcune informazioni richieste per la registrazione (Allegato VIII), ma ha mantenuto l'obbligo di registrare anche i sistemi per cui il fornitore ha applicato la deroga dell'art. 6, par. 3. Per il Comune significa poter verificare nella banca dati se il fornitore ha dichiarato il proprio sistema "non ad alto rischio" e con quale motivazione.

## I documenti del fornitore da chiedere
Per un sistema ad alto rischio il fornitore deve, tra l'altro: redigere la documentazione tecnica (art. 11), fornire istruzioni per l'uso (art. 13), sottoporre il sistema alla valutazione della conformità (art. 43), redigere la **dichiarazione di conformità UE** (art. 47) e apporre la **marcatura CE** (art. 48). Questi documenti sono la base per tutto ciò che il Comune deve fare.

## Il fascicolo del sistema di IA
Conviene creare per ogni sistema di IA rilevante un fascicolo, anche digitale, con un indice standard.

| Sezione | Contenuto | Riferimento |
|---|---|---|
| Identificazione | Nome, versione, fornitore, finalità prevista, ufficio che lo usa | Art. 13 |
| Classificazione | Le sette domande del cap. 2, con le conclusioni | Artt. 5, 6, 50 |
| Documenti del fornitore | Istruzioni per l'uso, dichiarazione di conformità UE, eventuale documentazione sulla deroga | Artt. 6, 13, 47 |
| Registrazione | Estremi della registrazione dell'uso nella banca dati UE | Art. 49, par. 3 |
| Valutazioni | FRIA, DPIA o documento integrato; notifica della FRIA | Art. 27; GDPR art. 35 |
| Organizzazione | Atti di nomina dei sorveglianti, formazione svolta, procedura d'uso | Artt. 4, 26 |
| Informazioni | Informativa ai lavoratori e alle persone interessate | Art. 26, par. 7 e 11 |
| Esercizio | Log (o modalità di accesso), report di monitoraggio, segnalazioni, incidenti | Art. 26, par. 5-6 |
| Contratto | Capitolato, contratto, accordo sul trattamento dei dati | Cap. 6 |

Il fascicolo è anche lo strumento per rispettare il principio di **tracciabilità** dell'art. 14, comma 1, della L. 132/2025.

## L'inventario dei sistemi
Il primo passo, prima di ogni fascicolo, è sapere quali sistemi di IA il Comune usa. Un **inventario** (o registro interno) elenca tutti gli strumenti, compresi i servizi in cloud e le funzioni di IA integrate in software già in uso, con la classificazione e il responsabile. Al livello avanzato vedremo come inserirlo nel modello organizzativo previsto dalle linee guida AgID.

> **Attenzione.** Molti sistemi di IA arrivano "dentro" software già acquistati, con un aggiornamento: un gestionale del personale che introduce la "valutazione automatica dei curricula", una suite d'ufficio che aggiunge l'assistente generativo. L'inventario va aggiornato a ogni nuova funzione, non solo a ogni nuovo contratto.

## Riepilogo
- I deployer pubblici registrano se stessi e l'uso dei sistemi ad alto rischio dell'Allegato III nella banca dati dell'UE (art. 49, par. 3).
- Non si può usare un sistema ad alto rischio non registrato dal fornitore (art. 26, par. 8).
- Il fascicolo del sistema raccoglie classificazione, documenti, valutazioni, organizzazione, esercizio e contratto.
- L'inventario dei sistemi viene prima di tutto e va aggiornato a ogni nuova funzione.

## Domande di autoverifica
1. Che cosa deve registrare un Comune nella banca dati dell'UE prima di usare un sistema ad alto rischio dell'Allegato III, punto 5?
2. Che cosa deve fare il Comune se scopre che il sistema non è registrato dal fornitore?
3. Indica cinque sezioni del fascicolo del sistema di IA.
4. Perché l'inventario va aggiornato anche quando non si stipulano nuovi contratti?

# 6. Acquistare l'IA

## In questo capitolo
- Conoscere le regole del Codice dei contratti sulle procedure automatizzate.
- Redigere i requisiti essenziali di un capitolato per un sistema di IA.
- Gestire nel contratto l'uso di strumenti di IA generativa.

## Perché ci interessa
Molti obblighi del Comune (istruzioni, log, informazioni per la FRIA, assistenza) si possono rispettare solo se il fornitore li garantisce. Se non sono nel capitolato, dopo la firma del contratto è troppo tardi.

## Il Codice dei contratti pubblici
Il d.lgs. 36/2023, all'**art. 30**, disciplina l'uso di procedure automatizzate nel ciclo di vita dei contratti pubblici. In sintesi (verifica sempre il testo vigente su Normattiva):

- le stazioni appaltanti, ove possibile, automatizzano le proprie attività ricorrendo anche all'IA;
- nell'acquistare o sviluppare tali soluzioni, assicurano la disponibilità del **codice sorgente**, della documentazione e di ogni altro elemento utile a comprenderne le logiche di funzionamento, e introducono nei bandi clausole per assicurare **assistenza e manutenzione** necessarie alla correzione degli errori e degli effetti indesiderati;
- le decisioni assunte con l'automazione rispettano i principi di **conoscibilità e comprensibilità**, **non esclusività della decisione algoritmica** e **non discriminazione algoritmica**;
- le amministrazioni pubblicano nella sezione "Amministrazione trasparente" l'elenco delle soluzioni tecnologiche usate per l'automazione.

Questi tre principi vengono dalla giurisprudenza del Consiglio di Stato che vedremo nel capitolo 7. L'art. 30 riguarda in senso stretto le procedure di gara, ma le sue indicazioni sul codice e sull'assistenza sono un buon modello per ogni acquisto di IA.

## Le linee guida AgID
Le Linee guida AgID per l'adozione di IA nella pubblica amministrazione (Determinazione n. 169 del 9 novembre 2026) sono il riferimento generale. L'AgID ha inoltre posto in consultazione pubblica, dal 12 marzo all'11 aprile 2026, linee guida specifiche sullo **sviluppo** e sul **procurement** di sistemi di IA nella PA: verifica sul sito dell'AgID se sono state adottate in via definitiva; fino ad allora possono essere usate come orientamento.

## I requisiti essenziali del capitolato
Per un sistema ad alto rischio come SostegnoCasa il capitolato dovrebbe contenere almeno i requisiti seguenti. Per un sistema non ad alto rischio molti restano buone pratiche.

| Area | Requisito | Perché |
|---|---|---|
| Conformità | Dichiarazione di conformità UE, marcatura CE, registrazione del sistema nella banca dati UE, prima dell'uso | Artt. 47-49; art. 26, par. 8 |
| Classificazione | Dichiarazione motivata del fornitore sulla classificazione; se applica la deroga dell'art. 6, par. 3, la relativa documentazione | Art. 6, par. 4 |
| Istruzioni e informazioni | Istruzioni per l'uso complete (art. 13): finalità prevista, accuratezza, limiti, gruppi su cui il sistema è meno accurato, misure di sorveglianza umana | Base per uso conforme, FRIA, DPIA |
| Spiegabilità | Per ogni output, gli elementi principali che lo hanno determinato, in forma comprensibile all'operatore | Art. 86; motivazione; art. 30 d.lgs. 36/2023 |
| Log | Generazione dei log, accesso del Comune, conservazione per almeno sei mesi e per la durata concordata | Art. 26, par. 6 |
| Dati | Il Comune resta titolare dei dati; divieto di usarli per addestrare modelli del fornitore salvo autorizzazione espressa; localizzazione e sicurezza; accordo sul trattamento ai sensi dell'art. 28 GDPR | GDPR |
| Modifiche | Comunicazione preventiva di aggiornamenti che incidono su funzionamento o finalità; nessuna modifica sostanziale senza nuova valutazione | Artt. 25, 43 |
| Assistenza | Assistenza e manutenzione per correggere errori ed effetti indesiderati; tempi di intervento; cooperazione per incidenti gravi | Art. 30 d.lgs. 36/2023; art. 26, par. 5 |
| Supporto alle valutazioni | Informazioni e collaborazione per FRIA e DPIA | Artt. 26, par. 9, e 27 |
| Formazione | Formazione degli operatori e dei sorveglianti | Artt. 4, 26, par. 2 |
| Verifiche | Diritto del Comune di condurre verifiche, anche per gruppi di persone, e di sospendere l'uso | Art. 26, par. 5 |
| Uscita | Restituzione dei dati e dei log in formato aperto alla fine del contratto; trasferibilità | Continuità del servizio |
| Sicurezza | Misure di cybersicurezza coerenti con i requisiti per la PA | Art. 15 AI Act |

> **In pratica.** Inserisci i requisiti di conformità all'AI Act come requisiti di esecuzione e, dove possibile, come criteri di valutazione dell'offerta tecnica (per esempio la qualità della spiegabilità o le misure contro i bias). Un fornitore che non sa rispondere a queste domande è un rischio per il Comune.

## Esempio svolto: tre clausole per SostegnoCasa
1. *"Il fornitore garantisce che il sistema è conforme al Regolamento (UE) 2024/1689 come modificato, che è registrato nella banca dati dell'UE di cui all'art. 71 e consegna, prima dell'avvio dell'esecuzione, la dichiarazione di conformità UE e le istruzioni per l'uso di cui all'art. 13."*
2. *"Per ciascuna proposta di punteggio il sistema rende disponibili all'operatore gli elementi principali che l'hanno determinata, in forma comprensibile, e consente all'operatore di registrare la conferma o la modifica con il relativo motivo."*
3. *"I dati trattati per conto del Comune non sono utilizzati per l'addestramento o il miglioramento di modelli del fornitore o di terzi senza autorizzazione scritta del Comune."*

Queste formule sono esempi didattici: vanno adattate dall'ufficio contratti e dal RUP alla procedura specifica.

## L'IA generativa nei contratti
Gli assistenti generativi per l'ufficio sono di regola sistemi a rischio minimo o soggetti solo all'art. 50, ma il contratto è decisivo per la protezione dei dati. Verifica in particolare: licenza professionale (non personale); esclusione dell'uso dei dati inseriti per l'addestramento; localizzazione del trattamento e trasferimenti fuori dall'UE; conservazione delle conversazioni; controllo degli accessi e dei log; informazioni sul modello per finalità generali usato (che il fornitore del modello deve mettere a disposizione dei fornitori a valle). Le regole d'uso per il personale (livello base, cap. 7) vanno adottate insieme all'attivazione dello strumento.

## Riepilogo
- L'art. 30 del d.lgs. 36/2023 chiede codice sorgente o documentazione, assistenza, e il rispetto di conoscibilità, non esclusività e non discriminazione.
- Il capitolato traduce in clausole gli obblighi dell'AI Act e del GDPR: conformità, istruzioni, spiegabilità, log, dati, modifiche, assistenza, verifiche, uscita.
- Per l'IA generativa il contratto deve escludere l'addestramento sui dati del Comune e garantirne la protezione.

## Domande di autoverifica
1. Quali sono i tre principi dell'art. 30, comma 3, del d.lgs. 36/2023?
2. Perché il capitolato deve chiedere la registrazione del sistema nella banca dati UE prima dell'uso?
3. Indica cinque requisiti da inserire nel capitolato di un sistema ad alto rischio.
4. Quale clausola sui dati è essenziale nel contratto per un assistente generativo?

# 7. Decidere con l'IA

## In questo capitolo
- Applicare l'art. 14 della L. 132/2025 nei procedimenti.
- Conoscere i principi del Consiglio di Stato sulle decisioni algoritmiche e l'art. 22 GDPR.
- Motivare un provvedimento adottato con il supporto dell'IA.

## Perché ci interessa
Una cittadina riceve il diniego del contributo per l'affitto. Nella motivazione legge: "punteggio insufficiente secondo il sistema SostegnoCasa". Fa ricorso al TAR. Che cosa dirà il giudice?

## La regola italiana: l'IA è strumentale
La L. 132/2025, art. 14, fissa tre punti:

1. le pubbliche amministrazioni usano l'IA per aumentare l'efficienza, ridurre i tempi dei procedimenti e migliorare la qualità dei servizi, **assicurando agli interessati la conoscibilità del suo funzionamento e la tracciabilità del suo utilizzo** (comma 1);
2. l'IA è usata in funzione **strumentale e di supporto** all'attività provvedimentale, nel rispetto dell'autonomia e del potere decisionale della persona, che **resta l'unica responsabile** dei provvedimenti e dei procedimenti (comma 2);
3. le amministrazioni adottano misure tecniche, organizzative e formative per un uso responsabile e per sviluppare le capacità del personale (comma 3), senza nuovi oneri per la finanza pubblica (comma 4).

## I principi del Consiglio di Stato
Prima ancora dell'AI Act, la giurisprudenza amministrativa ha affrontato le decisioni prese con algoritmi. Il caso più noto riguarda la procedura nazionale di mobilità dei docenti gestita dal Ministero dell'istruzione con un algoritmo, che aveva assegnato a molti docenti sedi non corrispondenti alle preferenze espresse, senza che fosse possibile capire perché.

Con la sentenza della sezione VI n. 2270 dell'8 aprile 2019 il Consiglio di Stato ha qualificato l'algoritmo come "atto amministrativo informatico" e ne ha preteso la piena conoscibilità. Con la sentenza n. 8472 del 13 dicembre 2019 ha poi affermato che l'uso di algoritmi è ammesso anche per le attività discrezionali, nel rispetto di tre principi:

| Principio | Che cosa richiede |
|---|---|
| **Conoscibilità e comprensibilità** | L'algoritmo deve essere conoscibile in tutti i suoi aspetti (autori, procedimento, logica, dati) e la sua regola tradotta in termini comprensibili, per il cittadino e per il giudice |
| **Non esclusività** | Nel processo decisionale deve esserci un contributo umano capace di controllare, validare o smentire la decisione automatica |
| **Non discriminazione** | Il titolare deve adottare misure per evitare effetti discriminatori, correggendo i fattori che causano inesattezze |

Questi principi sono oggi scritti nell'art. 30 del Codice dei contratti e coerenti con l'art. 14 della L. 132/2025. Le sentenze riguardavano algoritmi in senso ampio, non solo sistemi di IA: valgono anche per le graduatorie con formule scritte a mano.

> **Approfondimento.** Gli estremi delle sentenze sono stati verificati sulla banca dati della giustizia amministrativa (giustizia-amministrativa.it) l'8 dicembre 2026. Se le citi in un atto, indica sezione, numero e data di pubblicazione.

## L'art. 22 GDPR
L'art. 22 GDPR dà alla persona il diritto di non essere sottoposta a una decisione basata **unicamente** sul trattamento automatizzato, compresa la profilazione, che produca effetti giuridici o la incida in modo analogo significativamente. Sono ammesse eccezioni (tra cui l'autorizzazione del diritto dell'Unione o nazionale con misure adeguate a tutela dei diritti), ma per un Comune la via ordinaria è evitare decisioni unicamente automatizzate.

"Unicamente" non si aggira con una firma: se l'operatore si limita a ratificare l'output senza un esame effettivo, la decisione resta unicamente automatizzata. È lo stesso problema della distorsione dell'automazione visto nel capitolo 3.

## La motivazione del provvedimento
L'art. 3 della L. 241/1990 impone di indicare i presupposti di fatto e le ragioni giuridiche della decisione, in relazione alle risultanze dell'istruttoria. Quando l'istruttoria è assistita dall'IA, la motivazione deve permettere di capire:

1. **che** un sistema di IA è stato usato e **per che cosa** (conoscibilità);
2. **quali elementi** del caso concreto hanno determinato la decisione (non solo il punteggio del sistema);
3. **come** il funzionario ha valutato la proposta del sistema (non esclusività);
4. **quali regole** sono state applicate (bando, regolamento, legge).

## Esempio svolto: due motivazioni a confronto

**Motivazione insufficiente.**
*"Si respinge la domanda in quanto il punteggio attribuito dal sistema SostegnoCasa (42/100) è inferiore alla soglia di ammissione."*

Problemi: rinvia a una "scatola nera"; non dice quali elementi hanno pesato; non mostra alcuna valutazione umana; il cittadino non può difendersi. In giudizio è a forte rischio di annullamento per difetto di motivazione e violazione dei principi di conoscibilità e non esclusività.

**Motivazione adeguata.**
*"L'istruttoria è stata svolta con il supporto del sistema di IA SostegnoCasa, utilizzato per proporre il punteggio sulla base dei criteri dell'art. 6 del bando (informazioni sul funzionamento: pagina 'Intelligenza artificiale' del sito istituzionale). Il sistema ha proposto 42 punti. L'istruttore ha verificato i dati: ISEE 14.800 euro (punti 10 su 40 secondo la tabella A del bando), canone pari al 22% del reddito (punti 12 su 30), nucleo di due persone senza componenti con disabilità (punti 20 su 30). Ha confermato il punteggio, rilevando che non risultano documentate situazioni di disagio ulteriori ai sensi dell'art. 7 del bando. Poiché il punteggio è inferiore alla soglia di 50 punti (art. 9), la domanda non è ammessa. Contro il presente provvedimento è ammesso..."*

Qui il sistema è dichiarato, la decisione si fonda sugli elementi del caso e sulle regole del bando, e la valutazione umana è visibile.

> **Attenzione.** Se il sistema ha segnalato un "rischio di dichiarazione non veritiera", questa segnalazione non può mai essere da sola il motivo di un rigetto: serve un controllo documentale e, se emerge un'irregolarità, la motivazione deve indicare i fatti accertati, non l'indicatore del sistema.

## Riepilogo
- L. 132/2025, art. 14: IA strumentale; la persona decide e risponde; conoscibilità e tracciabilità.
- Consiglio di Stato: conoscibilità, non esclusività, non discriminazione.
- Art. 22 GDPR: niente decisioni unicamente automatizzate con effetti significativi, salvo eccezioni; la firma senza esame non basta.
- La motivazione deve dichiarare l'uso dell'IA e fondarsi sugli elementi del caso e sulle regole applicate.

## Domande di autoverifica
1. Quali sono i tre principi affermati dal Consiglio di Stato sulle decisioni algoritmiche?
2. Una firma dell'operatore basta a evitare una decisione "unicamente automatizzata"? Perché?
3. Quali quattro elementi deve far capire la motivazione di un provvedimento adottato con il supporto dell'IA?
4. Perché la segnalazione di "rischio" del sistema non può essere da sola il motivo del rigetto?

# 8. Il calendario dopo il Digital Omnibus

## In questo capitolo
- Collocare nel tempo gli obblighi del Comune.
- Pianificare l'adeguamento dei sistemi già in uso e di quelli nuovi.

## Perché ci interessa
"Gli obblighi sull'alto rischio arrivano a dicembre 2027 e per la PA nel 2030: abbiamo tempo". È vero solo in parte. Alcune regole valgono già, e i sistemi scelti oggi saranno in uso quando gli obblighi scatteranno.

## Che cosa ha cambiato il Digital Omnibus
Il Regolamento (UE) 2026/1744, pubblicato nella Gazzetta ufficiale dell'UE il 24 luglio 2026 e in vigore dal 27 luglio 2026, ha tra l'altro:

- rinviato gli obblighi per i sistemi ad alto rischio dell'Allegato III al **2 dicembre 2027** e per quelli dell'Allegato I al **2 agosto 2028**;
- riscritto l'art. 4 sull'alfabetizzazione (misure di sostegno anziché garanzia di un livello sufficiente);
- aggiunto due pratiche vietate (deepfake sessuali non consensuali e materiale pedopornografico), dal 2 dicembre 2026;
- previsto per i sistemi generativi già sul mercato prima del 2 agosto 2026 il termine del 2 dicembre 2026 per la marcatura dei contenuti (art. 50, par. 2);
- rinviato al 2 agosto 2027 l'obbligo per gli Stati di istituire spazi di sperimentazione normativa;
- introdotto semplificazioni per le PMI e per le piccole imprese a media capitalizzazione;
- lasciato invariati i divieti già in vigore, gli obblighi di trasparenza dal 2 agosto 2026 e il termine del 2 agosto 2030 per i sistemi destinati alle autorità pubbliche.

> **Approfondimento.** Le date di questo capitolo sono verificate sul testo ufficiale del Digital Omnibus (Reg. UE 2026/1744, artt. 111 e 113 modificati) su EUR-Lex l'8 dicembre 2026. Prima di decisioni operative, verifica che non siano intervenute modifiche successive.

## La regola transitoria per le autorità pubbliche
L'art. 111, par. 2, stabilisce che i sistemi ad alto rischio immessi sul mercato o messi in servizio prima della data di applicazione degli obblighi sono soggetti al regolamento solo se, da quella data, subiscono modifiche significative della progettazione. Tuttavia, **i fornitori e i deployer di sistemi ad alto rischio destinati a essere usati da autorità pubbliche devono conformarsi entro il 2 agosto 2030**.

In pratica, per il Comune:

| Situazione | Da quando valgono gli obblighi dell'alto rischio |
|---|---|
| Sistema ad alto rischio (Allegato III) messo in servizio dal 2 dicembre 2027 | Dal primo uso |
| Sistema già in uso prima del 2 dicembre 2027, senza modifiche significative | Entro il 2 agosto 2030 |
| Sistema già in uso che dopo il 2 dicembre 2027 subisce modifiche significative della progettazione | Dalla modifica |

## Che cosa vale già oggi
- I **divieti** (dal 2 febbraio 2025 e, per i nuovi, dal 2 dicembre 2026): verifica che nessun sistema in uso vi rientri.
- L'**alfabetizzazione** (art. 4) e le **misure formative** della L. 132/2025.
- La **trasparenza** (art. 50) per chatbot e contenuti generati.
- La **L. 132/2025** (dal 10 ottobre 2025): strumentalità, responsabilità umana, conoscibilità, tracciabilità.
- Il **GDPR**, la L. 241/1990, il Codice dei contratti (art. 30) e i principi della giurisprudenza amministrativa, che valgono per ogni algoritmo.

## Esempio svolto: la tabella di marcia per SostegnoCasa
Il Comune acquista SostegnoCasa nel 2027 e lo mette in servizio a marzo 2027, prima del 2 dicembre 2027.

1. **Da subito**: classificazione, DPIA (GDPR), informazione dei richiedenti, sorveglianza umana, motivazione adeguata (L. 132/2025, L. 241/1990, art. 22 GDPR).
2. **Nel capitolato**: tutti i requisiti del capitolo 6, compresa la conformità all'AI Act "alla data di applicazione", per non dover rinegoziare.
3. **Entro il 2 agosto 2030** (o prima, se il sistema subisce modifiche significative dopo il 2 dicembre 2027): obblighi completi del deployer, FRIA notificata, registrazione dell'uso.
4. **Buona pratica**: anticipare FRIA e registrazione appena possibile. Costano poco in più rispetto alla DPIA e riducono i rischi di contenzioso.

> **In pratica.** Per i sistemi che sceglierai d'ora in poi, comportati come se gli obblighi dell'alto rischio valessero già. Il 2030 è un termine ultimo, non un obiettivo.

## Riepilogo
- Digital Omnibus: alto rischio Allegato III dal 2 dicembre 2027; Allegato I dal 2 agosto 2028.
- Sistemi pubblici già in uso: entro il 2 agosto 2030, salvo modifiche significative.
- Divieti, alfabetizzazione, trasparenza, L. 132/2025, GDPR e L. 241/1990 valgono già.
- Conviene anticipare FRIA e registrazione e scrivere la conformità nel capitolato.

## Domande di autoverifica
1. Un sistema ad alto rischio dell'Allegato III viene messo in servizio dal Comune a febbraio 2028. Da quando valgono gli obblighi del deployer?
2. Un sistema in uso dal 2025, senza modifiche, entro quando deve essere messo a norma?
3. Quali regole valgono già oggi per un sistema ad alto rischio in uso nel Comune?

# Glossario

I termini già definiti nel livello base (sistema di IA, inferenza, fornitore, deployer, alto rischio, deepfake, profilazione, ecc.) sono nel glossario di quel libro. Qui sono raccolti i termini nuovi o precisati.

**Banca dati dell'UE**: banca dati gestita dalla Commissione in cui si registrano i sistemi ad alto rischio e il loro uso da parte delle autorità pubbliche (artt. 49 e 71).

**Blocchi di regole**: gruppi di obblighi distinti dell'AI Act (divieti, alto rischio, trasparenza, modelli per finalità generali, alfabetizzazione) che si applicano in modo cumulativo.

**Conoscibilità e comprensibilità**: principio per cui l'algoritmo usato in un procedimento deve essere conoscibile e la sua logica comprensibile per il cittadino e il giudice.

**Deroga dell'art. 6, par. 3**: regola per cui un sistema dell'Allegato III non è ad alto rischio se svolge un compito procedurale limitato, migliora un'attività umana completata, rileva schemi decisionali senza sostituire la valutazione umana o svolge un compito preparatorio; non si applica in caso di profilazione.

**Dichiarazione di conformità UE**: documento con cui il fornitore attesta che il sistema ad alto rischio rispetta i requisiti (art. 47).

**Distorsione dell'automazione** (*automation bias*): tendenza a fare affidamento automaticamente sull'output di un sistema.

**Distributore**: operatore della catena di fornitura, diverso da fornitore e importatore, che mette a disposizione un sistema sul mercato dell'Unione.

**DPIA**: valutazione d'impatto sulla protezione dei dati (art. 35 GDPR).

**Fascicolo del sistema di IA**: raccolta organizzata dei documenti relativi a un sistema usato dal Comune (classificazione, documenti del fornitore, valutazioni, organizzazione, esercizio, contratto).

**Finalità prevista**: uso a cui il fornitore destina il sistema, come indicato nelle istruzioni e nella documentazione.

**FRIA**: valutazione d'impatto sui diritti fondamentali (art. 27).

**Importatore**: operatore stabilito nell'Unione che immette sul mercato un sistema recante il nome di un soggetto di un Paese terzo.

**Inventario dei sistemi di IA**: elenco interno di tutti i sistemi di IA in uso nell'ente, con classificazione e responsabile.

**Istruzioni per l'uso**: informazioni che il fornitore deve dare al deployer su finalità, accuratezza, limiti e sorveglianza umana (art. 13).

**Marcatura CE**: marcatura con cui il fornitore indica la conformità del sistema ad alto rischio (art. 48).

**Modifica sostanziale**: modifica non prevista nella valutazione di conformità iniziale che incide sulla conformità o sulla finalità prevista.

**Non discriminazione algoritmica**: principio per cui chi usa un algoritmo deve prevenire effetti discriminatori.

**Non esclusività della decisione algoritmica**: principio per cui nella decisione deve esserci un contributo umano capace di controllare, validare o smentire l'output.

**Operatore**: fornitore, fabbricante del prodotto, deployer, rappresentante autorizzato, importatore o distributore.

**Spiegazione (diritto alla)**: diritto della persona di ottenere dal deployer spiegazioni chiare e significative sul ruolo del sistema ad alto rischio nella decisione (art. 86).

# Soluzioni delle domande di autoverifica

## Capitolo 1
1. Se il software applica solo i punteggi del bando, le regole sono scritte da persone: non c'è inferenza e non è un sistema di IA, qualunque sia il nome commerciale. Restano le regole su algoritmi e procedimento (cap. 7).
2. No: l'esclusione riguarda la ricerca e lo sviluppo prima dell'immissione sul mercato o della messa in servizio, e le prove in condizioni reali non sono escluse. Un pilota con effetti su cittadini è uso.
3. Apporre il proprio nome o marchio su un sistema ad alto rischio; modificarlo in modo sostanziale restando ad alto rischio; modificare la finalità di un sistema non ad alto rischio rendendolo tale.
4. È l'uso a cui il fornitore destina il sistema; determina la classificazione e il perimetro dell'uso conforme. Cambiarla può far diventare fornitore il deployer (art. 25).

## Capitolo 2
1. Compito procedurale limitato; miglioramento di un'attività umana già completata; rilevazione di schemi decisionali senza sostituire o influenzare la valutazione umana senza revisione; compito preparatorio.
2. Perché la deroga dipende dal tipo di compito svolto dal sistema e dalla sua influenza sul risultato, non dalla presenza formale di un operatore; inoltre la profilazione esclude sempre la deroga.
3. No, non rientra nell'Allegato III (il punto 5 riguarda prestazioni di assistenza, il punto 6 le autorità di contrasto dei reati). Si applicano comunque GDPR (profilazione, DPIA, artt. 21-22), L. 241/1990 e principi sulle decisioni algoritmiche.
4. Alto rischio: Allegato III, punto 4, lett. a), valutazione dei candidati con profilazione; la deroga non si applica.

## Capitolo 3
1. Persone nominate e competenti; formazione; autorità di discostarsi; tempo sufficiente; strumenti per capire l'output e registrare il dissenso.
2. Almeno sei mesi (art. 26, par. 6), salvo diverse disposizioni del diritto dell'Unione o nazionale.
3. La tendenza ad accettare l'output della macchina; si misura per esempio con la percentuale di proposte modificate e il tempo medio di revisione.
4. I rappresentanti dei lavoratori e i lavoratori interessati (art. 26, par. 7), oltre agli obblighi informativi italiani sui sistemi automatizzati.
5. Spiegazioni chiare e significative sul ruolo del sistema nella procedura decisionale e sui principali elementi della decisione.

## Capitolo 4
1. La cooperativa, in quanto ente privato che fornisce un servizio pubblico e usa il sistema come deployer. Il Comune deve prevederlo nel contratto di affidamento.
2. Processi d'uso; periodo e frequenza; categorie di persone interessate; rischi specifici di danno; misure di sorveglianza umana; misure in caso di rischio, governance e reclami.
3. Per esempio: la FRIA riguarda tutti i diritti fondamentali, la DPIA il trattamento dei dati; la FRIA si notifica all'autorità di vigilanza del mercato, la DPIA prevede la consultazione del Garante solo se il rischio residuo resta elevato.
4. All'autorità di vigilanza del mercato, in Italia l'ACN.

## Capitolo 5
1. Deve registrare se stesso, selezionare il sistema già registrato dal fornitore e registrarne l'uso (art. 49, par. 3).
2. Non deve usarlo e deve informarne il fornitore o il distributore (art. 26, par. 8).
3. Per esempio: identificazione; classificazione; documenti del fornitore; registrazione; valutazioni; organizzazione; informazioni; esercizio; contratto.
4. Perché funzioni di IA possono arrivare con aggiornamenti di software già in uso.

## Capitolo 6
1. Conoscibilità e comprensibilità; non esclusività della decisione algoritmica; non discriminazione algoritmica.
2. Perché un'autorità pubblica non può usare un sistema ad alto rischio non registrato (art. 26, par. 8): se il fornitore non lo garantisce, il Comune non può usare ciò che ha acquistato.
3. Per esempio: dichiarazione di conformità UE e registrazione; istruzioni per l'uso; spiegabilità degli output; log; divieto di addestramento sui dati del Comune; assistenza e manutenzione; supporto a FRIA e DPIA; diritto di verifica; restituzione dei dati.
4. L'esclusione dell'uso dei dati inseriti per l'addestramento di modelli del fornitore o di terzi senza autorizzazione, con un accordo sul trattamento dei dati.

## Capitolo 7
1. Conoscibilità e comprensibilità; non esclusività; non discriminazione.
2. No: se l'operatore ratifica l'output senza un esame effettivo, la decisione resta unicamente automatizzata.
3. Che l'IA è stata usata e per che cosa; gli elementi del caso che hanno determinato la decisione; come il funzionario ha valutato la proposta; le regole applicate.
4. Perché è un indicatore statistico, non un fatto accertato: serve un controllo documentale e la motivazione deve indicare i fatti verificati.

## Capitolo 8
1. Dal primo uso, perché la messa in servizio è successiva al 2 dicembre 2027.
2. Entro il 2 agosto 2030, salvo modifiche significative della progettazione dopo il 2 dicembre 2027.
3. Divieti, alfabetizzazione e misure formative, trasparenza se pertinente, L. 132/2025, GDPR (DPIA, art. 22), L. 241/1990, principi giurisprudenziali.

# Fonti

Fonti ufficiali usate per questo volume, verificate l'8 dicembre 2026 sui siti istituzionali indicati (EUR-Lex, Normattiva, Corte di giustizia, giustizia amministrativa, AgID, Commissione europea). Le norme cambiano: prima di citarne una in un atto, controlla il testo vigente.

## Normativa europea

- **Regolamento (UE) 2024/1689** del 13 giugno 2024 (AI Act), testo ufficiale in italiano e versione consolidata: [EUR-Lex](http://data.europa.eu/eli/reg/2024/1689/oj).
- **Regolamento (UE) 2026/1744** dell'8 luglio 2026 (Digital Omnibus sull'IA), GU UE serie L del 24 luglio 2026, in vigore dal 27 luglio 2026: [EUR-Lex](http://data.europa.eu/eli/reg/2026/1744/oj).
- **Regolamento (UE) 2016/679** (GDPR): [EUR-Lex](http://data.europa.eu/eli/reg/2016/679/oj).
- **Direttiva (UE) 2024/2853** sulla responsabilità per danno da prodotti difettosi: [EUR-Lex](http://data.europa.eu/eli/dir/2024/2853/oj).

## Normativa italiana

- **Legge 23 settembre 2025, n. 132**, Disposizioni e deleghe al Governo in materia di intelligenza artificiale (GU n. 223 del 25 settembre 2025, in vigore dal 10 ottobre 2025): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-09-23;132).
- **D.lgs. 7 ottobre 2026, n. 179**, adeguamento al regolamento (UE) 2024/1689 in materia di poteri delle Autorità nazionali e di formazione (GU n. 234 dell'8 ottobre 2026, in vigore dal 23 ottobre 2026): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-10-07;179).
- **D.lgs. 31 marzo 2023, n. 36** (Codice dei contratti pubblici), art. 30: [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art30).
- **Legge 7 agosto 1990, n. 241** (procedimento amministrativo): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241).
- **D.lgs. 26 maggio 1997, n. 152**, art. 1-bis (informazione sui sistemi automatizzati): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-05-26;152).

## Giurisprudenza

- **Consiglio di Stato, sez. VI, sentenza n. 2270 dell'8 aprile 2019** (algoritmo come atto amministrativo informatico; piena conoscibilità) e **sentenza n. 8472 del 13 dicembre 2019** (conoscibilità, non esclusività, non discriminazione, anche per l'attività discrezionale): [giustizia-amministrativa.it](https://www.giustizia-amministrativa.it), ricerca per sezione e numero.

## Linee guida

- **AgID, Linee guida per l'adozione dell'IA nella pubblica amministrazione**, Determinazione n. 169 del 9 novembre 2026: [agid.gov.it](https://www.agid.gov.it/it/linee-guida), sezione Intelligenza artificiale.
- **Commissione europea, linee guida sulle pratiche di IA vietate** (4 febbraio 2025) e **sulla definizione di sistema di IA** (6 febbraio 2025), non vincolanti: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai).
