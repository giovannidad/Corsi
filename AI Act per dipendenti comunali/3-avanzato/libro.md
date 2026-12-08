---
titolo: L'AI Act nel Comune
sottotitolo: Governance, casi difficili e responsabilità
livello: Livello avanzato
autore: Giovanni D'Addabbo
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo libro è per chi, nel Comune, deve governare l'intelligenza artificiale e risponderne: segretario comunale, avvocatura e ufficio legale, Responsabile per la transizione al digitale (RTD) e Ufficio per la transizione al digitale (UTD), Responsabile della protezione dei dati (DPO), referenti per la compliance, l'anticorruzione e i controlli interni. Presuppone i livelli base e medio: sai classificare un sistema, conosci gli obblighi del deployer, FRIA, DPIA, registrazione, requisiti di capitolato e principi della motivazione.

## Che cosa saprai fare alla fine
Al termine del livello avanzato saprai:

1. giustificare la qualificazione di casi ambigui (deroga dell'art. 6, par. 3, biometria e polizia locale, sistemi generativi riadattati) con il sillogismo giuridico;
2. integrare AI Act e GDPR (art. 22, basi giuridiche, art. 4-bis AI Act sui dati particolari per il controllo dei bias) e risolvere le sovrapposizioni;
3. progettare il modello organizzativo dell'IA del Comune: inventario, ruoli, policy d'uso, formazione;
4. valutare i profili di responsabilità (amministrativa, civile, contabile, disciplinare) e il regime sanzionatorio applicabile alle PA;
5. diagnosticare i vizi di un provvedimento algoritmico e prevederne gli esiti in giudizio;
6. valutare l'effetto del Digital Omnibus e delle norme transitorie sul piano di adeguamento del Comune;
7. criticare una FRIA o un capitolato individuando lacune ed errori sottili.

## Come è organizzato
Il capitolo 1 ricostruisce l'architettura delle fonti. I capitoli 2 e 3 affrontano i casi difficili e il rapporto con il GDPR. I capitoli 4-6 riguardano governance, vigilanza e responsabilità. Il capitolo 7 è un progetto integrato, con una FRIA difettosa da correggere. Il capitolo 8 raccoglie le questioni aperte e le fonti per aggiornarsi.

Il tono è quello di chi deve decidere in condizioni di incertezza: molte risposte sono "dipende", ma il libro indica sempre **da che cosa** dipende e quale soluzione è più difendibile.

## Quanto tempo serve
In aula circa 7 ore, con una larga parte di lavoro sui casi. Per lo studio individuale calcola 6-7 ore.

## Avvertenze
Norme aggiornate e verificate sulle fonti ufficiali all'8 dicembre 2026 (elenco nella sezione Fonti). Alcune questioni restano aperte nell'interpretazione: il libro lo segnala ogni volta. Prima di citare un articolo o una sentenza in un atto, verificane il testo vigente sulle fonti ufficiali. Il libro è uno strumento di formazione, non un parere legale.

# 0. Ripasso dei punti critici

## Cinque punti in cui sbagliano anche i professionisti
Il ripasso non riprende tutto il livello medio, ma i punti in cui, nella pratica, si commettono gli errori più costosi.

| Punto critico | Errore tipico | Regola corretta | Livello medio |
|---|---|---|---|
| Deroga dell'art. 6, par. 3 | "Decide l'operatore, quindi non è alto rischio" | Conta il tipo di compito e l'influenza sul risultato; la profilazione esclude sempre la deroga | Cap. 2 |
| Art. 25 | Riaddestrare o riadattare uno strumento senza accorgersi di diventare fornitore | Nome o marchio, modifica sostanziale, cambio di finalità verso l'alto rischio | Cap. 1 |
| Sorveglianza umana | Firma a catena delle proposte | Persone competenti, con autorità, tempo, strumenti; misurare la distorsione dell'automazione | Cap. 3 |
| FRIA e DPIA | Copiare la valutazione del fornitore | Valutazione del contesto del Comune, documento integrato, notifica all'ACN | Cap. 4 |
| Motivazione | Rinvio al punteggio del sistema | Uso dichiarato, elementi del caso, valutazione umana, regole applicate | Cap. 7 |

## Il calendario in una riga
Divieti dal 2 febbraio 2025 (nuovi divieti dal 2 dicembre 2026); trasparenza dal 2 agosto 2026; alto rischio dell'Allegato III dal 2 dicembre 2027; Allegato I dal 2 agosto 2028; sistemi ad alto rischio destinati alle autorità pubbliche già in uso: entro il 2 agosto 2030 (art. 111, par. 2).

# 1. L'architettura delle fonti

## In questo capitolo
- Ricostruire il sistema delle fonti che regolano l'IA nella PA.
- Risolvere i conflitti tra fonti europee, nazionali e atti di soft law.

## Perché ci interessa
Un consigliere comunale chiede al segretario se il Comune debba seguire "le linee guida della Commissione, quelle dell'AgID o il decreto attuativo italiano", che sembrano dire cose diverse su un sistema di videosorveglianza. Rispondere richiede di sapere che valore ha ciascuna fonte.

## I livelli delle fonti
| Livello | Fonte | Valore |
|---|---|---|
| Trattati e Carta | TFUE (base giuridica art. 114; art. 16 per i dati), Carta dei diritti fondamentali dell'UE | Parametro di validità e di interpretazione |
| Regolamenti UE | AI Act (Reg. 2024/1689) come modificato dal Reg. 2026/1744; GDPR | Direttamente applicabili, primato sul diritto interno |
| Atti delegati e di esecuzione | Atti della Commissione previsti dall'AI Act (per esempio modifiche dell'Allegato III ai sensi dell'art. 7, modelli e procedure) | Vincolanti nei limiti della delega |
| Norme armonizzate e specifiche comuni | Norme tecniche europee (art. 40), specifiche comuni della Commissione (art. 41) | Volontarie, ma danno presunzione di conformità |
| Linee guida e codici | Linee guida della Commissione (art. 96), codici di buone pratiche per i modelli per finalità generali (art. 56) | Non vincolanti, ma orientano autorità e giudici |
| Legge italiana | L. 132/2025 e decreti legislativi attuativi; L. 241/1990; CAD; Codice dei contratti; Codice privacy | Vincolante, da interpretare in conformità al diritto UE |
| Atti delle autorità nazionali | Linee guida AgID (art. 71 CAD); provvedimenti del Garante; atti dell'ACN | Variabile: le linee guida AgID ex art. 71 CAD sono considerate vincolanti per le amministrazioni |
| Atti del Comune | Regolamenti, atti di indirizzo, policy, disposizioni organizzative | Vincolanti all'interno dell'ente |

## Il primato del diritto UE e i criteri per le antinomie
Se una norma italiana contrasta con l'AI Act, il giudice e la stessa amministrazione devono applicare il regolamento e **disapplicare** la norma interna contrastante (primato del diritto dell'Unione, riconosciuto dalla Corte costituzionale a partire dalla sentenza n. 170 del 1984). La L. 132/2025 lo dichiara espressamente: va interpretata e applicata in conformità all'AI Act (art. 1, comma 2).

Per i conflitti tra fonti interne valgono i criteri classici: **gerarchico** (la fonte superiore prevale), **cronologico** (la successiva prevale sulla precedente di pari grado), **di specialità** (la norma speciale prevale su quella generale). Tra AI Act e GDPR non c'è gerarchia: i due regolamenti si applicano cumulativamente, e l'AI Act dichiara di non pregiudicare il GDPR (art. 2, par. 7).

## Margini nazionali
L'AI Act lascia agli Stati alcune scelte. Per il Comune le più rilevanti sono:

- la designazione delle autorità (in Italia AgID e ACN, L. 132/2025, art. 20);
- le regole sull'applicabilità delle sanzioni pecuniarie alle autorità pubbliche (art. 99, par. 8);
- la possibilità di prevedere con legge nazionale l'uso dell'identificazione biometrica remota in tempo reale nelle eccezioni dell'art. 5 (art. 5, par. 5), o di non prevederla affatto;
- norme più favorevoli ai lavoratori sull'uso dell'IA nel lavoro (art. 2, par. 11).

La L. 132/2025 contiene inoltre principi generali, norme di settore (lavoro, professioni, PA, giustizia, sanità), deleghe al Governo per l'adeguamento dell'ordinamento e alcune norme penali (tra cui il nuovo reato di illecita diffusione di contenuti generati o alterati con sistemi di IA, art. 612-quater del codice penale). Le deleghe sono state attuate, tra l'altro, con il **d.lgs. 9 settembre 2026, n. 160** (IA nelle attività delle Forze di polizia, responsabilità civile e penale) e con il **d.lgs. 7 ottobre 2026, n. 179** (poteri delle autorità, sanzioni, spazi di sperimentazione, formazione).

## Il valore delle linee guida
Le **linee guida della Commissione** (sulla definizione di sistema di IA e sulle pratiche vietate, febbraio 2025, e quelle successive) non sono vincolanti: la Corte di giustizia può discostarsene. Ma sono la lettura dell'istituzione che applica il regolamento e delle autorità che lo fanno rispettare: discostarsene richiede una motivazione solida.

Le **linee guida AgID** adottate ai sensi dell'art. 71 del CAD, come quelle per l'adozione dell'IA nella PA (Determinazione n. 169 del 9 novembre 2026), sono considerate vincolanti per le pubbliche amministrazioni, secondo l'orientamento consolidato sulle linee guida del CAD. Le linee guida su sviluppo e procurement, in consultazione nella primavera 2026, hanno il valore che deriverà dalla loro adozione: fino ad allora restano un orientamento.

> **Approfondimento.** Le **norme armonizzate** in materia di IA sono elaborate dagli organismi europei di normazione su richiesta della Commissione. Il loro ritardo è stato uno dei motivi del rinvio deciso con il Digital Omnibus: senza norme armonizzate, la conformità dei sistemi ad alto rischio è più difficile da dimostrare. Per il Comune significa che, nei capitolati, il riferimento alle norme armonizzate va formulato in modo dinamico ("se e quando disponibili").

## Esempio svolto: rispondere al consigliere
1. **Questione**: quale fonte segue il Comune per la videosorveglianza con riconoscimento facciale?
2. **Norme**: AI Act (art. 5, par. 1, lett. h; Allegato III, punto 1), GDPR, normativa italiana sulla videosorveglianza e moratoria sul riconoscimento facciale (cap. 2), linee guida della Commissione sulle pratiche vietate, eventuali indicazioni AgID e del Garante.
3. **Rapporto**: il regolamento prevale; la legge italiana regola i margini lasciati agli Stati e può essere più restrittiva dove l'AI Act lo consente; le linee guida orientano l'interpretazione.
4. **Conclusione**: il Comune applica l'AI Act e la legge italiana insieme; dove la legge italiana sospende o vieta, prevale la regola più restrittiva compatibile con il regolamento; le linee guida si seguono salvo ragioni motivate.

## Riepilogo
- Le fonti sono su più livelli: regolamenti UE, atti delegati, norme tecniche, linee guida, legge italiana, atti AgID, atti del Comune.
- Il regolamento prevale sulla legge interna contrastante; AI Act e GDPR si applicano insieme.
- Gli Stati hanno margini definiti: autorità, sanzioni per le PA, biometria, lavoro.
- Linee guida della Commissione: non vincolanti ma autorevoli; linee guida AgID ex art. 71 CAD: vincolanti per le PA.

## Domande di autoverifica
1. Che cosa deve fare un funzionario davanti a una norma regionale che contrasta con l'AI Act?
2. Che valore hanno le linee guida della Commissione sulla definizione di sistema di IA?
3. Indica tre margini che l'AI Act lascia agli Stati membri.

# 2. Casi difficili di qualificazione

## In questo capitolo
- Applicare il sillogismo giuridico a casi ambigui.
- Valutare criticamente le classificazioni dei fornitori.

## Perché ci interessa
Le classificazioni facili le fa chiunque. Il segretario e il legale vengono chiamati quando la risposta non è ovvia, e quando una scelta sbagliata può costare un divieto violato, un contenzioso o una sanzione.

## Il metodo
Per ogni caso: **fatto** (che cosa fa esattamente il sistema, con quali dati, con quale effetto), **norma** (le disposizioni candidate), **qualificazione** (il fatto rientra nella norma? con quali argomenti a favore e contro?), **conclusione** (la soluzione più difendibile e le cautele).

## Caso A: il sistema che ordina le pratiche
**Fatto.** Un sistema stabilisce l'ordine in cui gli istruttori esaminano le domande di contributo sociale, in base a una stima di "complessità" e "urgenza". Non propone l'esito. I fondi sono limitati: le domande esaminate per ultime possono trovare il fondo esaurito.

**Norma.** Allegato III, punto 5, lett. a); art. 6, par. 3, lett. a) (compito procedurale limitato) o d) (compito preparatorio).

**Qualificazione.** A favore della deroga: il sistema non valuta l'ammissibilità né propone l'esito; ordinare le pratiche sembra un compito procedurale. Contro: se l'ordine determina chi trova fondi disponibili, il sistema **influenza materialmente il risultato**; inoltre stimare l'"urgenza" di una famiglia significa valutare aspetti della sua situazione personale, cioè profilare.

**Conclusione.** Con fondi limitati e una stima dell'urgenza basata su caratteristiche personali, la qualificazione più difendibile è l'**alto rischio**. La deroga sarebbe sostenibile solo se l'ordine non incidesse sull'esito (per esempio fondi sufficienti per tutti, o graduatoria finale indipendente dall'ordine di esame) e se il criterio non profilasse le persone (per esempio ordine per data e completezza documentale).

> **Attenzione.** Lo stesso sistema può essere o non essere ad alto rischio a seconda di **come il Comune organizza il procedimento**. La qualificazione del fornitore va verificata alla luce del contesto d'uso concreto.

## Caso B: la polizia locale e la biometria
**Fatto.** La polizia locale chiede: (1) di identificare in diretta, con le telecamere della piazza, persone ricercate; (2) di analizzare a posteriori le registrazioni di un episodio di vandalismo per identificare gli autori con un software di riconoscimento facciale.

**Norma.** Art. 5, par. 1, lett. h), e par. 2-7 (identificazione biometrica remota in tempo reale a fini di attività di contrasto); Allegato III, punto 1, lett. a) (identificazione biometrica remota, alto rischio); art. 26, par. 10 (identificazione a posteriori da parte delle autorità di contrasto); GDPR e d.lgs. 51/2018 (trattamenti a fini di prevenzione e repressione dei reati); in Italia la sospensione dei sistemi di riconoscimento facciale in luoghi pubblici o aperti al pubblico introdotta dall'art. 9, comma 9, del d.l. 139/2021, prorogata fino al **31 dicembre 2027**, che non si applica ai trattamenti delle autorità competenti a fini di prevenzione e repressione dei reati con parere favorevole del Garante (comma 12); il **d.lgs. 160/2026** (artt. 8-10), che disciplina l'identificazione biometrica in tempo reale e il riconoscimento facciale a posteriori nelle attività di polizia.

**Qualificazione.**
- (1) In tempo reale, in spazio pubblico, a fini di contrasto: è la pratica vietata della lett. h), salvo i tre obiettivi tassativi (ricerca mirata di vittime di sottrazione, tratta, sfruttamento sessuale e persone scomparse; prevenzione di una minaccia specifica, sostanziale e imminente alla vita o di un attacco terroristico; localizzazione o identificazione di sospettati di reati gravi elencati), con autorizzazione preventiva di un'autorità giudiziaria o amministrativa indipendente e una **legge nazionale** che lo preveda. In Italia quella legge ora c'è (d.lgs. 160/2026, art. 8, e art. 359-ter c.p.p.), ma riguarda le **Forze di polizia**: l'uso è chiesto dal questore o dai comandanti provinciali dei Carabinieri e della Guardia di finanza al procuratore della Repubblica, per finalità tassative, aree delimitate e periodi non superiori a quindici giorni. Non è uno strumento a disposizione del Comune: per la polizia locale la risposta è no.
- (2) A posteriori: non è vietata dall'AI Act, ma è un sistema ad alto rischio (Allegato III, punto 1) con le cautele dell'art. 26, par. 10 (autorizzazione, uso mirato, nessuna decisione negativa basata solo sull'output). Il d.lgs. 160/2026 (art. 10) consente di attivare il riconoscimento facciale a posteriori su impianti di videosorveglianza legittimi solo per la ricerca mirata di una persona indiziata di un reato, con autorizzazione del giudice per le indagini preliminari chiesta dal pubblico ministero entro quarantotto ore. Il ruolo della polizia locale, come polizia giudiziaria, va valutato nel caso concreto.

**Conclusione.** (1) non consentita al Comune; (2) mai per iniziativa dell'ufficio: solo dentro un procedimento penale, su autorizzazione del giudice, con parere legale e coinvolgimento del DPO.

> **Approfondimento.** Il d.lgs. 160/2026 prevede anche una valutazione d'impatto sui diritti fondamentali preventiva, log non modificabili conservati per cinque anni e la notifica al Garante dopo ogni uso del sistema in tempo reale (art. 9). Sono obblighi delle Forze di polizia, non del Comune; ma se la polizia locale riceve richieste di collaborazione (per esempio l'accesso alle registrazioni comunali), coinvolgi subito il DPO e l'ufficio legale.

## Caso C: il chatbot che "dice se hai diritto"
**Fatto.** Il Comune vuole un assistente generativo che, alle domande dei cittadini, risponda anche "in base a quanto mi hai detto, probabilmente hai diritto al contributo X" oppure "probabilmente non hai diritto".

**Norma.** Allegato III, punto 5, lett. a) ("utilizzati dalle autorità pubbliche ... per valutare l'ammissibilità"); art. 50, par. 1; L. 132/2025, art. 14.

**Qualificazione.** Contro l'alto rischio: il chatbot non è usato dall'amministrazione per decidere; la domanda formale resta libera. A favore: è l'autorità pubblica che lo mette a disposizione e l'output è una valutazione di ammissibilità; un "non hai diritto" può dissuadere una persona dal presentare domanda, con effetti concreti sull'accesso alla prestazione.

**Conclusione.** La qualificazione è incerta. La soluzione più prudente è **progettare il servizio per evitare il problema**: il chatbot informa sui requisiti e sulla procedura, ma non formula giudizi di ammissibilità sul singolo caso e invita sempre a presentare domanda in caso di dubbio. Se il Comune vuole un servizio di pre-valutazione, deve trattarlo come ad alto rischio.

## Caso D: il controllo antifrode sulle prestazioni
**Fatto.** Un sistema individua tra i beneficiari del contributo quelli da controllare per un possibile recupero delle somme.

**Norma.** Allegato III, punto 5, lett. a), che menziona espressamente la **revoca** e il **recupero** delle prestazioni.

**Qualificazione.** Selezionare i beneficiari per il recupero è valutarli rispetto alla revoca o al recupero; è profilazione. Il caso dei sussidi olandesi richiamato al livello base nasce esattamente da qui.

**Conclusione.** Alto rischio, con particolare attenzione ai bias (variabili come nazionalità o quartiere possono funzionare da indicatori indiretti di origine etnica) e al divieto di fondare il recupero sul solo output.

> **Attenzione.** Il punto 5, lett. b) dell'Allegato III esclude dall'alto rischio i sistemi per individuare frodi finanziarie, ma riguarda il merito creditizio, non le prestazioni pubbliche. Non va esteso per analogia al punto 5, lett. a).

## Caso E: i servizi educativi 0-6
**Fatto.** Un sistema propone le graduatorie di ammissione ai nidi d'infanzia comunali.

**Norma.** Allegato III, punto 3, lett. a): "accesso, ammissione o assegnazione agli istituti di istruzione e formazione professionale a tutti i livelli"; punto 5, lett. a), per gli aspetti di servizio di assistenza.

**Qualificazione.** Nell'ordinamento italiano il nido rientra nel sistema integrato di educazione e di istruzione dalla nascita fino a sei anni (d.lgs. 65/2017): ci sono buoni argomenti per ricondurlo al punto 3. Se il sistema applica solo i criteri del bando senza inferenza, il problema non si pone. Se invece usa un modello che stima, per esempio, la "probabilità di frequenza effettiva" delle famiglie, è un sistema di IA che valuta le famiglie e incide sull'accesso.

**Conclusione.** Nel secondo caso, alto rischio (punto 3 o, in subordine, punto 5); nel dubbio la qualificazione più protettiva è anche la più difendibile.

## Riepilogo
- Usa sempre il sillogismo: fatto, norma, qualificazione con argomenti a favore e contro, conclusione con cautele.
- La qualificazione dipende anche da come il Comune organizza il procedimento.
- Biometria: tempo reale per finalità di contrasto vietata salvo eccezioni con legge nazionale; in Italia il d.lgs. 160/2026 le ammette solo per le Forze di polizia, con autorizzazione del procuratore; moratoria sul riconoscimento facciale fino al 31 dicembre 2027.
- Quando la qualificazione è incerta, si può riprogettare il servizio per ridurre il rischio.

## Domande di autoverifica
1. Perché un sistema che ordina le pratiche può essere ad alto rischio anche se non propone l'esito?
2. La polizia locale può usare l'identificazione biometrica in tempo reale per cercare un borseggiatore abituale? Motiva.
3. Come si può progettare un chatbot informativo per evitare la qualificazione come alto rischio?
4. Perché un sistema di selezione dei beneficiari per il recupero delle somme è ad alto rischio?

# 3. AI Act e GDPR

## In questo capitolo
- Integrare AI Act e GDPR: ruoli, basi giuridiche, diritti.
- Applicare l'art. 22 GDPR alla luce della giurisprudenza della Corte di giustizia.
- Conoscere la nuova regola sui dati particolari per il controllo dei bias.

## Perché ci interessa
Per SostegnoCasa il Comune ha fatto una FRIA esemplare. Ma il Garante contesta la mancanza di una base giuridica adeguata per la profilazione dei richiedenti. L'AI Act e il GDPR sono due regolamenti diversi con logiche diverse: rispettarne uno non significa rispettare l'altro.

## Due logiche diverse
| | AI Act | GDPR |
|---|---|---|
| Oggetto | Il prodotto e il suo uso (sicurezza e diritti) | Il trattamento dei dati personali |
| Ruoli | Fornitore, deployer, importatore, distributore | Titolare, responsabile, contitolari |
| Approccio | Classificazione per rischio, requisiti di prodotto | Principi, basi giuridiche, diritti, accountability |
| Autorità in Italia | ACN, AgID | Garante |

I ruoli non coincidono automaticamente. Di regola il Comune è **deployer** e **titolare del trattamento**; il fornitore che tratta i dati per conto del Comune è **responsabile del trattamento** (art. 28 GDPR). Ma se il fornitore usa i dati del Comune per addestrare o migliorare i propri modelli, per quella finalità ne determina i mezzi e i fini: diventa **titolare autonomo**, e serve una base giuridica che spesso non c'è. Da qui l'importanza della clausola sul divieto di addestramento (livello medio, cap. 6).

## Le basi giuridiche per il Comune
Il Comune tratta dati per l'esecuzione di compiti di interesse pubblico o connessi all'esercizio di pubblici poteri (art. 6, par. 1, lett. e, GDPR). Nell'ordinamento italiano la base deve essere prevista da una norma di legge o, nei casi previsti, di regolamento o atto amministrativo generale (art. 2-ter del Codice privacy, d.lgs. 196/2003; verificare il testo vigente). Per le categorie particolari di dati servono le condizioni dell'art. 9, par. 2, GDPR (in particolare la lett. g, motivi di interesse pubblico rilevante) e le norme interne (art. 2-sexies del Codice privacy).

Il punto critico è la **proporzionalità** dell'uso dell'IA: la norma che attribuisce al Comune il compito (per esempio erogare contributi) legittima il trattamento dei dati necessari, ma non autorizza automaticamente qualunque modalità di trattamento, in particolare una profilazione predittiva su larga scala. La DPIA deve dimostrare necessità e proporzionalità della scelta di usare l'IA rispetto ad alternative meno invasive.

## L'art. 22 GDPR dopo la sentenza SCHUFA
Al livello medio abbiamo visto il diritto di non essere sottoposti a decisioni basate unicamente su trattamenti automatizzati. La Corte di giustizia, nella sentenza del 7 dicembre 2023, causa C-634/21 (SCHUFA), ha chiarito che anche il calcolo automatizzato di un punteggio costituisce una "decisione" ai sensi dell'art. 22 quando il terzo che lo riceve **fa dipendere in modo determinante** dal punteggio la propria decisione.

Per il Comune ne derivano due conseguenze:

1. un punteggio prodotto dal sistema che l'operatore recepisce di fatto senza valutazione autonoma può integrare una decisione unicamente automatizzata, anche se formalmente decide l'operatore;
2. la sorveglianza umana dell'AI Act e la non esclusività della giurisprudenza amministrativa non sono solo adempimenti: sono ciò che tiene la decisione fuori dall'art. 22, par. 1.

Le eccezioni dell'art. 22, par. 2, includono le decisioni autorizzate dal diritto dell'Unione o dello Stato membro, con misure adeguate a tutela dei diritti; ma per le categorie particolari di dati il par. 4 pone limiti ulteriori. Per un Comune, la strada di una decisione interamente automatizzata richiede una base normativa espressa che di regola manca.

> **Approfondimento.** La Corte di giustizia è tornata sul diritto della persona di ottenere "informazioni significative sulla logica utilizzata" nelle decisioni automatizzate (art. 15, par. 1, lett. h, GDPR) con la sentenza del 27 febbraio 2025, causa C-203/22 (Dun & Bradstreet Austria), che richiede una spiegazione della procedura e dei principi effettivamente applicati, comprensibile per l'interessato. Il diritto alla spiegazione dell'art. 86 AI Act si somma a questo diritto, nei limiti in cui il diritto dell'Unione non lo garantisca già.

## Bias e dati particolari: il nuovo art. 4-bis
Per scoprire se un sistema discrimina (per esempio le persone di origine straniera) bisogna, paradossalmente, trattare dati sull'origine: senza quel dato non si può misurare la differenza di trattamento. Il testo originale dell'AI Act consentiva ai fornitori di sistemi ad alto rischio di trattare categorie particolari di dati per il rilevamento e la correzione dei bias a condizioni rigorose (art. 10, par. 5).

Il Digital Omnibus ha spostato questa base giuridica in un nuovo **art. 4-bis** del capo I, su due livelli:

- **par. 1**: i **fornitori di sistemi ad alto rischio** possono trattare categorie particolari di dati nella misura strettamente necessaria a rilevare e correggere i bias, a **condizioni cumulative**: lo scopo non si può raggiungere con altri dati, compresi quelli sintetici o anonimizzati; limiti tecnici al riutilizzo e pseudonimizzazione; accessi controllati e documentati; nessuna trasmissione a terzi; cancellazione una volta corretto il bias o alla scadenza del periodo di conservazione; registro dei trattamenti che spieghi perché il trattamento era necessario;
- **par. 2**: anche i fornitori e i deployer di altri sistemi e modelli e i **deployer di sistemi ad alto rischio**, come il Comune, possono **eccezionalmente** trattare tali dati, se strettamente necessario e alle stesse condizioni del par. 1.

La norma è una facoltà, non un obbligo: non impone a nessuno di andare a cercare i bias. Se il Comune vuole verificare da sé gli effetti discriminatori di un sistema, ha una base nell'AI Act, ma solo come eccezione motivata e documentata, oltre al rispetto del GDPR.

> **Attenzione.** Il controllo dei bias è una tensione reale con il principio di minimizzazione. La soluzione non è rinunciare al controllo, ma progettarlo: chi lo fa (il fornitore, con quali dati), quando, con quali garanzie, e come il Comune ne riceve i risultati. Va scritto nel capitolato e nella DPIA.

## Riepilogo
- AI Act e GDPR hanno logiche e ruoli diversi; rispettarne uno non basta.
- Il fornitore che usa i dati del Comune per addestrare diventa titolare autonomo.
- La base giuridica del Comune deve coprire anche la modalità di trattamento con IA, con proporzionalità.
- Dopo SCHUFA, un punteggio recepito senza valutazione autonoma può essere una decisione automatizzata.
- Il nuovo art. 4-bis regola il trattamento di dati particolari per il controllo dei bias, a condizioni cumulative.

## Domande di autoverifica
1. In quale caso il fornitore di un sistema di IA diventa titolare autonomo del trattamento?
2. Che cosa ha chiarito la sentenza SCHUFA sull'art. 22 GDPR e perché interessa il Comune?
3. Perché il controllo dei bias può richiedere dati particolari e come lo regola oggi l'AI Act?

# 4. La governance dell'IA nel Comune

## In questo capitolo
- Progettare il modello organizzativo dell'IA del Comune.
- Definire ruoli, inventario, policy d'uso, formazione, controlli.

## Perché ci interessa
Un Comune medio, oggi, usa già una decina di sistemi di IA senza saperlo: funzioni nei gestionali, assistenti nelle suite d'ufficio, chatbot sul sito, strumenti gratuiti usati dai dipendenti. Senza una governance, ogni ufficio decide da sé, e nessuno può dimostrare all'autorità di vigilanza, al Garante o a un giudice di avere il controllo.

## Che cosa chiedono le linee guida AgID
Le Linee guida per l'adozione dell'IA nella pubblica amministrazione (AgID, Determinazione n. 169 del 9 novembre 2026) sono adottate ai sensi dell'art. 71 del CAD, previste dal Piano triennale per l'informatica nella PA e redatte in un tavolo di concertazione con ACN, ANAC, ANCI e altri soggetti. Si articolano in quattro macro-aree:

| Macro-area | Che cosa chiede |
|---|---|
| Classificazione del rischio e conformità | Classificare ogni sistema secondo le categorie dell'AI Act e collegarlo agli obblighi che ne derivano |
| Modello di adozione | Un ciclo di miglioramento continuo PDCA (pianificare, fare, verificare, agire), con riferimento alla norma ISO/IEC 42001 sui sistemi di gestione dell'IA, e un'autovalutazione del livello di maturità dell'ente |
| Qualità dei dati e sicurezza | Dati accurati, coerenti, completi e aggiornati; difese contro gli attacchi tipici dei sistemi di IA (evasione, avvelenamento dei dati, attacchi alla riservatezza, abusi) |
| Codice etico e competenze | Un codice di condotta etica, l'alfabetizzazione del personale e profili specialistici nell'Ufficio per la transizione al digitale |

Le linee guida ribadiscono che la responsabilità delle decisioni assistite dall'IA resta all'amministrazione. Le linee guida su sviluppo e procurement di IA, poste in consultazione nel 2026, non risultano pubblicate tra le linee guida AgID alla data di verifica (8 dicembre 2026).

Il modello in sei componenti che segue è una proposta didattica che traduce le linee guida nell'organizzazione di un Comune: il ciclo PDCA corrisponde a processo di introduzione (pianificare), uso secondo la policy (fare), monitoraggio e controlli (verificare), aggiornamento del modello (agire).

## Il modello in sei componenti
| Componente | Contenuto | Atto |
|---|---|---|
| 1. Indirizzo | Obiettivi, principi, limiti (per esempio: nessuna decisione unicamente automatizzata; nessun sistema vietato; priorità ai servizi ai cittadini) | Delibera di Giunta; integrazione nel PIAO |
| 2. Ruoli | Chi decide, chi valuta, chi sorveglia, chi controlla | Disposizione organizzativa |
| 3. Inventario | Tutti i sistemi di IA in uso, con classificazione, responsabile e stato degli adempimenti | Registro tenuto dall'UTD |
| 4. Processo di introduzione | Valutazione preventiva obbligatoria per ogni nuovo sistema o nuova funzione | Procedura interna |
| 5. Policy d'uso | Regole per il personale sull'IA generativa e sugli altri sistemi | Disciplinare interno, in coerenza con il codice di comportamento |
| 6. Formazione e controllo | Formazione per profili; monitoraggio; audit; aggiornamento | Piano della formazione nel PIAO; controlli interni |

## I ruoli
| Ruolo | Responsabilità nell'IA |
|---|---|
| Giunta e Sindaco | Indirizzo politico, approvazione del modello e delle scelte strategiche |
| Segretario comunale | Garanzia di legittimità, coordinamento dei controlli interni, raccordo con anticorruzione e trasparenza |
| RTD e UTD | Coordinamento tecnico, tenuta dell'inventario, valutazione tecnica dei sistemi, rapporto con fornitori e AgID |
| DPO | Pareri su DPIA e trattamenti, sorveglianza sul GDPR |
| Responsabili di servizio | "Titolari" del sistema per il proprio ambito: classificazione, FRIA, procedura d'uso, nomina dei sorveglianti, monitoraggio |
| Sorveglianti | Sorveglianza umana operativa (art. 26, par. 2) |
| RUP e ufficio contratti | Requisiti AI Act e GDPR nei capitolati e nei contratti |
| Avvocatura o ufficio legale | Pareri sui casi dubbi, gestione del contenzioso |
| Tutto il personale | Uso conforme alla policy, segnalazione dei problemi |

Per evitare che il modello resti sulla carta conviene istituire un **gruppo di lavoro sull'IA** (UTD, DPO, segretario o suo delegato, un responsabile di servizio a rotazione) che esamina ogni proposta di nuovo sistema prima dell'acquisto.

## Il processo di introduzione: un "cancello" prima di ogni sistema
1. **Proposta** dell'ufficio: bisogno, sistema, dati, effetti sulle persone.
2. **Classificazione** con le sette domande (livello medio, cap. 2) e i casi difficili (cap. 2 di questo libro).
3. **Esito**: vietato (stop); alto rischio (percorso completo: FRIA, DPIA, capitolato, registrazione, sorveglianza); trasparenza o rischio minimo (percorso semplificato: DPIA se necessaria, policy, informazione).
4. **Approvazione** del responsabile competente, con il parere del gruppo di lavoro.
5. **Iscrizione** nell'inventario e apertura del fascicolo.
6. **Riesame** periodico e a ogni modifica significativa.

## La policy d'uso
La policy traduce in regole interne le sei regole del livello base e le estende: strumenti autorizzati e account; dati ammessi per ciascuno strumento; verifica degli output; divieto di usare l'IA per decisioni non previste; documentazione nel fascicolo; trasparenza verso i cittadini; segnalazioni; conseguenze delle violazioni. La violazione della policy può avere rilievo disciplinare, perché la policy specifica gli obblighi del codice di comportamento sull'uso degli strumenti informatici.

## Formazione per profili
| Profilo | Contenuti | Livello del corso |
|---|---|---|
| Tutto il personale | Concetti, divieti, trasparenza, uso dell'IA generativa | Base |
| Responsabili, RUP, sorveglianti | Classificazione, obblighi del deployer, FRIA, capitolati, motivazione | Medio |
| Segretario, legale, RTD, DPO | Governance, casi difficili, GDPR, responsabilità | Avanzato |
| Sorveglianti di un sistema specifico | Funzionamento, limiti, casi di errore del sistema | Formazione specifica dal fornitore |

## Controlli e trasparenza
- **Controlli interni**: il controllo successivo di regolarità amministrativa (art. 147-bis del d.lgs. 267/2000) può includere un campione di atti adottati con il supporto dell'IA, verificando motivazione, fascicolo e sorveglianza.
- **Anticorruzione**: i processi in cui l'IA incide su contributi, selezioni e controlli vanno considerati nella mappatura dei rischi.
- **Trasparenza**: pubblicazione dell'elenco delle soluzioni di automazione (art. 30, comma 5, d.lgs. 36/2023, per l'ambito dei contratti) e, come buona pratica, una pagina "Intelligenza artificiale" sul sito con l'elenco dei sistemi che incidono sui cittadini e le informazioni sul loro funzionamento, in attuazione della conoscibilità richiesta dall'art. 14 della L. 132/2025.

## Riepilogo
- Le linee guida AgID chiedono un modello organizzativo, ribadiscono la responsabilità dell'amministrazione, valorizzano l'UTD e la formazione.
- Il modello ha sei componenti: indirizzo, ruoli, inventario, processo di introduzione, policy, formazione e controllo.
- Un cancello di valutazione preventiva evita che i sistemi entrino senza classificazione.
- Controlli interni, anticorruzione e trasparenza completano il quadro.

## Domande di autoverifica
1. Quali sono le sei componenti del modello organizzativo proposto?
2. Chi è il "titolare" di un sistema di IA nel modello e quali compiti ha?
3. Come si possono usare i controlli interni per verificare gli atti adottati con l'IA?

# 5. Vigilanza e sanzioni

## In questo capitolo
- Conoscere le autorità e i loro poteri.
- Valutare il regime sanzionatorio applicabile al Comune.

## Perché ci interessa
L'ACN avvia un'ispezione su un sistema di valutazione delle prestazioni del personale usato dal Comune. Che cosa può chiedere, che cosa rischia l'ente, e chi deve rispondere?

## Le autorità
| Livello | Autorità | Ruolo |
|---|---|---|
| UE | Commissione, Ufficio per l'IA | Vigilanza sui modelli per finalità generali; dopo il Digital Omnibus, competenze rafforzate anche su alcuni sistemi basati su tali modelli; linee guida, modelli |
| UE | Comitato europeo per l'IA | Coordinamento tra Stati, raccomandazioni (anche sull'alfabetizzazione) |
| Italia | ACN | Autorità di vigilanza del mercato e punto di contatto unico: ispezioni, sanzioni, notifica delle FRIA |
| Italia | AgID | Autorità di notifica (organismi di valutazione della conformità), promozione, linee guida per la PA |
| Italia | Garante privacy | Vigilanza sul GDPR, anche quando il trattamento avviene con sistemi di IA |
| Italia | Banca d'Italia, CONSOB, IVASS | Vigilanza del mercato per i settori finanziari |

La L. 132/2025 (art. 20) prevede un comitato di coordinamento tra AgID, ACN e Dipartimento per la trasformazione digitale e fa salvi i poteri del Garante e dell'AGCOM.

## I poteri delle autorità di vigilanza del mercato
Le autorità di vigilanza possono chiedere documentazione, accedere ai dati e, a determinate condizioni, al codice sorgente; svolgere ispezioni; ordinare misure correttive, il ritiro o il richiamo; ricevere i reclami. Chiunque ritenga che vi sia una violazione dell'AI Act può presentare **reclamo** all'autorità di vigilanza del mercato (art. 85). Le segnalazioni di violazioni da parte di dipendenti sono tutelate dalla disciplina europea sul whistleblowing (art. 87).

Per il Comune la miglior difesa in ispezione è il **fascicolo del sistema** (livello medio, cap. 5): classificazione, documenti del fornitore, FRIA notificata, registrazione, nomine, formazione, log, monitoraggio.

## Le sanzioni dell'AI Act
| Violazione | Massimo |
|---|---|
| Pratiche vietate (art. 5) | 35 milioni di euro o 7% del fatturato mondiale annuo, se superiore |
| Altri obblighi di operatori (compresi deployer, art. 26, e trasparenza, art. 50) | 15 milioni o 3% |
| Informazioni inesatte, incomplete o fuorvianti alle autorità | 7,5 milioni o 1% |
| Solo in Italia: obblighi degli artt. 27 (FRIA) e 86 (spiegazione) (d.lgs. 179/2026, art. 23, comma 4) | 1 milione o 0,5% |

Per PMI e start-up si applica l'importo inferiore. Le sanzioni tengono conto di natura, gravità, durata, collaborazione, dolo o colpa (art. 99, par. 7).

In Italia il regime sanzionatorio è dettato dal **d.lgs. 7 ottobre 2026, n. 179** (artt. 19-25): l'ACN e le altre autorità di vigilanza irrogano le sanzioni nei confronti dei soggetti dell'art. 99, par. 1 (art. 21); per le violazioni di scarsa offensività possono, in alternativa, ordinare di eliminare l'infrazione o disporre una dichiarazione pubblica della violazione (art. 22); i provvedimenti sanzionatori sono pubblicati sul sito dell'autorità.

**E il Comune?** L'art. 99, par. 8, permette a ciascuno Stato membro di stabilire **se e in che misura** applicare sanzioni pecuniarie alle autorità e agli organismi pubblici. Le norme sanzionatorie del d.lgs. 179/2026 non contengono una disciplina specifica per le pubbliche amministrazioni: prima di qualunque valutazione sul caso concreto serve un parere legale. In ogni caso restano le misure correttive, il divieto d'uso, la dichiarazione pubblica, il danno reputazionale e le responsabilità individuali (cap. 6).

> **Approfondimento.** Una sanzione pagata dal Comune per una condotta gravemente colposa di un dipendente può essere fonte di responsabilità erariale per quest'ultimo. Dopo il regime temporaneo dell'art. 21, comma 2, del d.l. 76/2020, la L. 7 gennaio 2026, n. 1 ha riscritto l'art. 1 della L. 20/1994: oggi è colpa grave la violazione manifesta delle norme di diritto applicabili, il travisamento del fatto o l'affermazione (o negazione) di un fatto smentito (o provato) in modo incontrastabile dagli atti. Non è colpa grave la condotta conforme a indirizzi giurisprudenziali prevalenti o a pareri delle autorità competenti: un motivo in più per chiedere i pareri e conservarli nel fascicolo del sistema. Per i fatti anteriori conta il regime vigente all'epoca.

## Riepilogo
- In Italia l'ACN vigila sul mercato e sanziona; l'AgID notifica e promuove; il Garante vigila sul GDPR.
- Chiunque può presentare reclamo all'autorità di vigilanza (art. 85).
- Sanzioni fino a 35 milioni o 7% per i divieti; 15 milioni o 3% per gli obblighi dei deployer.
- Regime italiano: d.lgs. 179/2026; per le PA nessuna disciplina specifica (art. 99, par. 8): serve un parere legale.
- Il fascicolo del sistema è la principale difesa in ispezione.

## Domande di autoverifica
1. Quale autorità riceve i reclami per violazioni dell'AI Act in Italia?
2. Il Comune può essere sanzionato con una multa per violazione dell'art. 26? Da che cosa dipende?
3. Quali documenti presenteresti all'ACN in un'ispezione?

# 6. Responsabilità e contenzioso

## In questo capitolo
- Valutare i profili di responsabilità connessi all'uso dell'IA.
- Diagnosticare i vizi di un provvedimento algoritmico e prevederne gli esiti in giudizio.

## Perché ci interessa
Dodici famiglie escluse dal contributo affitto ricorrono al TAR. Sostengono che SostegnoCasa penalizza chi ha redditi da lavoro intermittente. Il Comune deve decidere se difendere gli atti, annullarli in autotutela o riesaminarli. E qualcuno chiede: chi paga, se il Comune perde?

## I quattro piani della responsabilità
| Piano | Chi risponde | Presupposti | Esempio |
|---|---|---|---|
| Amministrativa (legittimità degli atti) | L'atto è annullabile | Vizi di legittimità | Diniego motivato solo con il punteggio |
| Civile | Il Comune (e, nei rapporti interni, il dipendente) | Danno ingiusto da provvedimento illegittimo o da comportamento | Famiglia che ha perso il contributo e ha subito uno sfratto |
| Amministrativa-contabile | Il dipendente, davanti alla Corte dei conti | Danno erariale, dolo o colpa grave | Acquisto di un sistema inutilizzabile perché non conforme; risarcimenti pagati per errori gravi |
| Disciplinare | Il dipendente | Violazione del codice di comportamento o della policy | Uso di uno strumento non autorizzato con dati personali |

La L. 132/2025 (art. 14, comma 2) chiude il cerchio: la persona resta **l'unica responsabile** dei provvedimenti e dei procedimenti. Il ricorso all'IA non sposta la responsabilità sul fornitore né la diluisce.

> **Approfondimento.** Sul piano del fornitore, la nuova direttiva sulla responsabilità per danno da prodotti difettosi (direttiva (UE) 2024/2853, da recepire entro il 9 dicembre 2026) include espressamente il software, compresi i sistemi di IA, tra i prodotti. La proposta di direttiva sulla responsabilità civile per l'IA è stata invece ritirata dalla Commissione nel 2025. Per il Comune, ciò significa poter agire in rivalsa verso il fornitore nei casi previsti dalla legge e dal contratto: per questo le clausole su garanzie, assistenza e manleva sono importanti.

## I vizi tipici del provvedimento algoritmico
| Vizio | Come si manifesta | Norme e principi |
|---|---|---|
| Difetto di motivazione | Rinvio al punteggio o all'"elaborazione automatica" | Art. 3 L. 241/1990; conoscibilità |
| Difetto di istruttoria | Mancata verifica degli elementi del caso; recepimento acritico | Art. 6 L. 241/1990; non esclusività |
| Violazione dell'art. 14 L. 132/2025 | Decisione di fatto affidata al sistema; nessuna tracciabilità | L. 132/2025 |
| Violazione dell'art. 22 GDPR | Decisione unicamente automatizzata | GDPR; SCHUFA |
| Eccesso di potere per disparità di trattamento | Effetti discriminatori su gruppi | Non discriminazione; art. 3 Cost. |
| Violazione dell'AI Act | Sistema vietato; obblighi del deployer non rispettati | Artt. 5, 26, 27 |
| Violazione delle regole di partecipazione | Assenza di preavviso di rigetto con le ragioni effettive | Art. 10-bis L. 241/1990 |

## Il processo: accesso, prova, autotutela
**Accesso.** Il ricorrente chiederà l'accesso al fascicolo e alle informazioni sul funzionamento del sistema. La giurisprudenza amministrativa ha riconosciuto il diritto di conoscere l'algoritmo usato in un procedimento, anche nei suoi aspetti tecnici, bilanciandolo con i diritti di proprietà intellettuale del fornitore. Se il contratto non garantisce l'accesso alla documentazione e alla logica, il Comune rischia di non poter né spiegare né difendere i propri atti.

**Prova.** In giudizio contano il fascicolo, i log, i report di monitoraggio, la FRIA e la motivazione. Se i dati di monitoraggio mostrano che gli operatori confermavano quasi tutte le proposte, la tesi della "decisione umana" sarà difficile da sostenere.

**Autotutela.** Se dall'analisi emerge un difetto sistematico (per esempio un bias sui redditi intermittenti), la scelta più corretta e spesso più conveniente è **sospendere l'uso** (art. 26, par. 5), segnalarlo al fornitore e all'autorità se si tratta di rischio, **riesaminare d'ufficio** le domande interessate e annullare o riformare gli atti viziati (artt. 21-octies e 21-nonies L. 241/1990, nei limiti previsti).

## Esempio svolto: diagnosi del caso delle dodici famiglie
1. **Fatto**: esclusioni concentrate su nuclei con redditi intermittenti; motivazioni standard che rinviano al punteggio; tasso di conferma delle proposte da parte degli istruttori del 98%.
2. **Vizi probabili**: difetto di motivazione; difetto di istruttoria; possibile decisione sostanzialmente automatizzata (art. 22 GDPR, art. 14 L. 132/2025); possibile disparità di trattamento.
3. **Previsione**: alta probabilità di annullamento degli atti impugnati.
4. **Strategia**: sospensione dell'uso per i casi con redditi intermittenti; analisi del bias con il fornitore; riesame d'ufficio di tutte le domande escluse con quella caratteristica, non solo delle dodici impugnate; nuova motivazione; revisione della procedura di sorveglianza; aggiornamento della FRIA; valutazione della rivalsa contrattuale verso il fornitore.

> **Attenzione.** Difendere in giudizio atti con vizi evidenti per "non creare un precedente" espone il Comune a spese, risarcimenti e responsabilità erariale. L'autotutela tempestiva è spesso la scelta di buona amministrazione.

## Riepilogo
- Quattro piani di responsabilità: legittimità degli atti, civile, contabile, disciplinare; il fornitore risponde nei casi previsti da legge e contratto.
- I vizi tipici sono motivazione, istruttoria, decisione automatizzata, discriminazione, violazioni dell'AI Act.
- In giudizio contano fascicolo, log, monitoraggio e motivazione.
- Davanti a un difetto sistematico: sospensione, riesame d'ufficio, autotutela, rivalsa.

## Domande di autoverifica
1. Quali sono i quattro piani della responsabilità connessa all'uso dell'IA nel Comune?
2. Elenca quattro vizi tipici di un provvedimento algoritmico.
3. Perché un tasso di conferma delle proposte del 98% è un problema in giudizio?
4. Che cosa fai se scopri un bias sistematico in un sistema in uso?

# 7. Progetto integrato

## In questo capitolo
- Progettare l'adeguamento di un sistema ad alto rischio dal caso concreto ai documenti.
- Criticare una FRIA individuando errori sottili.

## Il caso
Il Comune di Valleverde (40.000 abitanti, caso di fantasia) vuole introdurre **AssistiSmart**, un sistema di IA che, per l'assistenza economica comunale, propone l'ammissione, l'importo e la durata del contributo, e segnala i beneficiari da sottoporre a controllo per l'eventuale recupero. Il sistema usa un modello addestrato dal fornitore su dati di altri enti e verrebbe alimentato con i dati delle domande, dell'ISEE e delle banche dati comunali (anagrafe, tributi). Avvio previsto: settembre 2027.

## Fase 1: qualificazione
- Sistema di IA: sì.
- Pratiche vietate: occorre escludere l'uso di dati su comportamenti sociali scollegati (per esempio irregolarità tributarie usate per ridurre un'assistenza economica senza un nesso normativo), che avvicinerebbe il sistema al punteggio sociale. **Decisione**: esclusi i dati tributari dalle variabili predittive, ammessi solo per i controlli previsti dalla legge.
- Allegato III, punto 5, lett. a): ammissibilità, concessione, recupero. Profilazione: sì. **Alto rischio**, nessuna deroga.
- Messo in servizio prima del 2 dicembre 2027: in base all'art. 111, par. 2, termine ultimo il 2 agosto 2030. **Decisione di governance**: adempimenti completi fin dall'avvio.

## Fase 2: piano dei documenti
| Documento | Contenuti chiave | Responsabile | Quando |
|---|---|---|---|
| Scheda di classificazione | Le sette domande e le decisioni della fase 1 | Responsabile servizi sociali con UTD | Prima della gara |
| Capitolato | Requisiti del livello medio, cap. 6, più: analisi dei bias per sottogruppi con risultati consegnati al Comune; esclusione delle variabili tributarie; esportabilità dei log | RUP | Prima della gara |
| DPIA e FRIA integrate | Necessità e proporzionalità; analisi dei sottogruppi; misure; reclami | Responsabile servizi sociali, DPO | Prima dell'avvio |
| Notifica FRIA | Modello compilato | Responsabile servizi sociali | Prima dell'avvio |
| Registrazione nella banca dati UE | Registrazione dell'ente e dell'uso | UTD | Prima dell'avvio |
| Procedura d'uso e nomine | Sorveglianti, soglie di revisione obbligatoria, divieto di recupero sulla sola segnalazione | Responsabile servizi sociali | Prima dell'avvio |
| Informative | Modulo di domanda, pagina "Intelligenza artificiale" del sito | Servizi sociali, comunicazione | Prima dell'avvio |
| Piano di monitoraggio | Indicatori: modifiche delle proposte, tempi di revisione, esiti per sottogruppi, reclami, ricorsi | Gruppo di lavoro sull'IA | Trimestrale |

## Fase 3: una FRIA difettosa da correggere
Il consulente esterno consegna questa bozza di FRIA. Individua gli errori prima di leggere la correzione.

> **Esempio.** *Bozza di FRIA (estratto).* "1. Processi: il sistema è usato per l'assistenza economica. 2. Frequenza: continuativa. 3. Persone interessate: i richiedenti. 4. Rischi: il fornitore certifica un'accuratezza del 94% e l'assenza di bias, come da documentazione allegata; il rischio è pertanto basso. 5. Sorveglianza: la decisione finale è sempre firmata dal responsabile del servizio. 6. Misure: in caso di problemi si contatterà il fornitore. La presente valutazione sostituisce la DPIA. Non è necessaria la notifica, trattandosi di ente pubblico."

**Correzione.**
1. **Processi troppo generici**: vanno descritti i passaggi (domanda, proposta, revisione, decisione, controlli, recupero) e il ruolo del sistema in ciascuno (lett. a).
2. **Frequenza indeterminata**: indicare periodi, volumi e frequenza (lett. b).
3. **Persone senza sottogruppi**: mancano le categorie più esposte (persone straniere, anziani soli, nuclei con redditi intermittenti, persone con disabilità, senza dimora) (lett. c).
4. **Rischi delegati al fornitore**: un'accuratezza media del 94% può nascondere errori molto più alti per un sottogruppo; "assenza di bias" non è una prova; mancano i rischi specifici nel contesto del Comune, compreso quello del recupero ingiusto (lett. d).
5. **Sorveglianza ridotta alla firma**: è l'errore classico; servono sorveglianti formati, autorità, tempo, indicatori sulla distorsione dell'automazione (lett. e).
6. **Misure vaghe**: mancano soglie di sospensione, riesame d'ufficio, canale di reclamo, governance (lett. f).
7. **"Sostituisce la DPIA"**: errato; la FRIA può integrare la DPIA, non sostituirla; servono base giuridica, proporzionalità, minimizzazione, parere del DPO.
8. **"Non è necessaria la notifica"**: errato; la notifica all'autorità di vigilanza del mercato è dovuta proprio dai deployer pubblici.

## Fase 4: la policy di sezione
Per gli operatori dei servizi sociali la policy aggiunge regole specifiche: nessun recupero avviato sulla sola segnalazione del sistema; revisione approfondita obbligatoria quando la proposta è di rigetto o di importo inferiore a quello dell'anno precedente; annotazione del motivo quando ci si discosta dalla proposta, ma anche, a campione, quando la si conferma; segnalazione immediata di schemi sospetti.

## Riepilogo
- Il progetto parte dalla qualificazione e da decisioni di progettazione (quali dati usare, come organizzare il procedimento).
- Ogni documento ha un responsabile e una scadenza.
- Una FRIA è difettosa se è generica, si affida al fornitore, riduce la sorveglianza alla firma, sostituisce la DPIA o omette la notifica.

## Domande di autoverifica
1. Perché il Comune ha escluso i dati tributari dalle variabili predittive di AssistiSmart?
2. Perché un'accuratezza media del 94% non basta a dire che il rischio è basso?
3. Indica tre errori della bozza di FRIA e come correggerli.

# 8. Questioni aperte e dove aggiornarsi

## In questo capitolo
- Riconoscere le principali questioni aperte nell'applicazione dell'AI Act alla PA.
- Sapere dove cercare gli aggiornamenti.

## Le questioni aperte
**1. I confini della definizione.** Le linee guida della Commissione aiutano, ma non sono vincolanti. Molti sistemi "ibridi" (regole scritte a mano più componenti statistiche) restano in una zona grigia. Una pronuncia della Corte di giustizia potrebbe spostare il confine.

**2. L'autovalutazione della deroga.** La deroga dell'art. 6, par. 3, è valutata dal fornitore, che ha un interesse a escludere l'alto rischio. La registrazione nella banca dati e i poteri delle autorità sono i contrappesi; per il Comune, l'unico contrappeso immediato è la propria verifica.

**3. L'efficacia della sorveglianza umana.** La ricerca sulla distorsione dell'automazione mostra che la presenza di una persona non garantisce un controllo reale. Il diritto chiede una sorveglianza "efficace", ma i criteri per misurarla sono ancora in costruzione.

**4. AI Act e art. 22 GDPR.** Dopo la sentenza SCHUFA, il confine tra decisione "assistita" e decisione "unicamente automatizzata" dipende dal peso effettivo dell'output. È probabile che il contenzioso si concentri qui.

**5. Le sanzioni per le PA e la disciplina nazionale.** I d.lgs. 160/2026 e 179/2026 hanno attuato la delega, ma senza una disciplina specifica sulle sanzioni pecuniarie alle amministrazioni (art. 99, par. 8): come le autorità e i giudici applicheranno il regime generale ai Comuni è ancora da vedere.

**6. Le norme armonizzate e il rinvio.** Il Digital Omnibus ha spostato le scadenze anche perché gli strumenti tecnici non erano pronti. Ulteriori rinvii o semplificazioni non si possono escludere: il Comune deve pianificare sul testo vigente, non su previsioni.

**7. L'IA generativa nella PA.** Gli strumenti generativi sono di regola fuori dall'alto rischio, ma il loro uso diffuso nella redazione di atti pone problemi di qualità, di tracciabilità e di dipendenza dai fornitori. È un tema di governance più che di classificazione.

**8. Sovranità e dipendenza tecnologica.** La scelta tra servizi di grandi fornitori, soluzioni europee e sviluppo interno incide su protezione dei dati, continuità e costi. Le linee guida AgID su sviluppo e procurement, quando adottate, saranno un riferimento centrale.

## Dove aggiornarsi
| Fonte | Che cosa trovi |
|---|---|
| EUR-Lex (eur-lex.europa.eu) | Testo consolidato dell'AI Act e del Digital Omnibus, atti delegati e di esecuzione |
| Commissione europea, pagine sull'AI Act e sull'Ufficio per l'IA (digital-strategy.ec.europa.eu) | Linee guida, modelli (anche per la FRIA), codici di buone pratiche, FAQ |
| Normattiva (normattiva.it) | L. 132/2025, d.lgs. 160/2026 e 179/2026, Codice dei contratti, L. 241/1990, CAD |
| AgID (agid.gov.it) | Linee guida per la PA, stato di adozione di quelle su sviluppo e procurement |
| ACN (acn.gov.it) | Indicazioni come autorità di vigilanza del mercato |
| Garante privacy (garanteprivacy.it) | Provvedimenti e indicazioni su IA e dati personali |
| Comitato europeo per la protezione dei dati (edpb.europa.eu) | Linee guida e pareri su IA e GDPR |
| Corte di giustizia (curia.europa.eu) | Sentenze su GDPR e AI Act |
| Giustizia amministrativa (giustizia-amministrativa.it) | Sentenze di TAR e Consiglio di Stato sulle decisioni algoritmiche |

## Riepilogo
- Le questioni aperte riguardano la definizione, l'autovalutazione della deroga, la sorveglianza umana, l'art. 22 GDPR, le scelte nazionali, gli strumenti tecnici, l'IA generativa e la dipendenza tecnologica.
- L'aggiornamento è parte del lavoro: le fonti ufficiali vanno consultate periodicamente.

## Domande di autoverifica
1. Perché l'autovalutazione della deroga da parte del fornitore è un punto critico per il Comune?
2. Su quale confine si concentrerà probabilmente il contenzioso dopo la sentenza SCHUFA?
3. Dove trovi il testo consolidato dell'AI Act?

# Glossario

I termini dei livelli base e medio sono nei rispettivi glossari. Qui sono raccolti i termini nuovi.

**Art. 4-bis AI Act**: disposizione introdotta dal Digital Omnibus che regola, a condizioni cumulative, il trattamento di categorie particolari di dati per rilevare e correggere i bias.

**Autotutela**: potere dell'amministrazione di riesaminare i propri atti, annullandoli o riformandoli (artt. 21-octies e 21-nonies L. 241/1990).

**Cancello di valutazione**: procedura interna che impone la classificazione e l'approvazione di ogni nuovo sistema o funzione di IA prima dell'uso.

**Comitato europeo per l'IA**: organismo di coordinamento tra gli Stati membri.

**Disapplicazione**: mancata applicazione della norma interna contrastante con il diritto dell'Unione direttamente applicabile.

**Gruppo di lavoro sull'IA**: organismo interno al Comune che esamina le proposte di nuovi sistemi e coordina il monitoraggio.

**Modello organizzativo per l'IA**: insieme di indirizzi, ruoli, procedure, policy e controlli con cui l'ente governa l'adozione dell'IA.

**Moratoria sul riconoscimento facciale**: sospensione dei sistemi di videosorveglianza con riconoscimento facciale in luoghi pubblici o aperti al pubblico prevista dall'art. 9 del d.l. 139/2021, prorogata fino al 31 dicembre 2027.

**Norme armonizzate**: norme tecniche europee il cui rispetto dà presunzione di conformità ai requisiti dell'AI Act (art. 40).

**Policy d'uso**: disciplinare interno con le regole per il personale sull'uso dei sistemi di IA.

**Reclamo (art. 85)**: segnalazione di una violazione dell'AI Act all'autorità di vigilanza del mercato, che chiunque può presentare.

**Responsabilità amministrativa-contabile**: responsabilità del dipendente per danno erariale, davanti alla Corte dei conti.

**Sillogismo giuridico**: metodo di qualificazione: fatto, norma, qualificazione, conclusione.

**Titolare del sistema**: nel modello organizzativo proposto, il responsabile di servizio che risponde di un sistema di IA nel proprio ambito.

**Ufficio per l'IA (AI Office)**: struttura della Commissione europea che vigila in particolare sui modelli di IA per finalità generali.

# Soluzioni delle domande di autoverifica

## Capitolo 1
1. Applicare l'AI Act e disapplicare la norma interna contrastante, per il primato del diritto dell'Unione; segnalare la questione agli uffici competenti.
2. Non sono vincolanti; sono un'interpretazione autorevole dell'istituzione che applica il regolamento, da cui ci si può discostare solo con motivazione solida; l'ultima parola spetta alla Corte di giustizia.
3. Per esempio: designazione delle autorità; sanzioni alle autorità pubbliche (art. 99, par. 8); legge nazionale sull'identificazione biometrica in tempo reale (art. 5, par. 5); norme più favorevoli ai lavoratori.

## Capitolo 2
1. Perché, se l'ordine di esame incide sull'esito (per esempio con fondi limitati) e il criterio valuta la situazione personale, il sistema influenza materialmente il risultato e profila: la deroga non si applica.
2. No: la ricerca di un borseggiatore abituale non rientra nei tre obiettivi tassativi dell'art. 5, par. 1, lett. h); in Italia manca la legge nazionale abilitante e vige la moratoria fino al 31 dicembre 2027.
3. Facendo in modo che informi su requisiti e procedura senza formulare giudizi di ammissibilità sul singolo caso, e invitando sempre a presentare domanda in caso di dubbio.
4. Perché l'Allegato III, punto 5, lett. a), comprende la revoca e il recupero delle prestazioni, e la selezione dei beneficiari è profilazione.

## Capitolo 3
1. Quando usa i dati del Comune per finalità proprie, per esempio l'addestramento o il miglioramento dei propri modelli.
2. Che il calcolo automatizzato di un punteggio è una decisione ai sensi dell'art. 22 se chi lo riceve ne fa dipendere in modo determinante la propria decisione; per il Comune, un punteggio recepito senza valutazione autonoma rende la decisione sostanzialmente automatizzata.
3. Perché per misurare la discriminazione verso un gruppo servono dati sull'appartenenza al gruppo; il nuovo art. 4-bis lo consente ai fornitori di sistemi ad alto rischio (par. 1) e, in via eccezionale, anche ai deployer come il Comune (par. 2), a condizioni cumulative (stretta necessità, assenza di alternative, garanzie, cancellazione).

## Capitolo 4
1. Indirizzo; ruoli; inventario; processo di introduzione; policy d'uso; formazione e controllo.
2. Il responsabile del servizio che usa il sistema: classificazione, FRIA, procedura d'uso, nomina dei sorveglianti, monitoraggio.
3. Inserendo nel campione del controllo successivo di regolarità amministrativa (art. 147-bis TUEL) atti adottati con il supporto dell'IA, con verifica di motivazione, fascicolo e sorveglianza.

## Capitolo 5
1. L'ACN, autorità di vigilanza del mercato (art. 85 AI Act; L. 132/2025, art. 20).
2. L'art. 99, par. 8, lascia la scelta agli Stati; il d.lgs. 179/2026 non detta una disciplina specifica per le PA, quindi serve un parere legale sul caso. Restano comunque le misure correttive, la dichiarazione pubblica e le responsabilità individuali.
3. Il fascicolo del sistema: classificazione, documenti del fornitore, registrazione, FRIA e sua notifica, DPIA, nomine e formazione dei sorveglianti, procedura d'uso, log, report di monitoraggio, segnalazioni.

## Capitolo 6
1. Legittimità degli atti; civile; amministrativa-contabile; disciplinare.
2. Per esempio: difetto di motivazione; difetto di istruttoria; decisione unicamente automatizzata; disparità di trattamento; violazione dell'AI Act.
3. Perché indica una conferma acritica delle proposte: la decisione appare sostanzialmente automatizzata, con violazione della non esclusività, dell'art. 14 L. 132/2025 e potenzialmente dell'art. 22 GDPR.
4. Sospendere l'uso per i casi interessati, informare fornitore e, se si tratta di rischio, l'autorità; analizzare il bias; riesaminare d'ufficio le decisioni interessate; aggiornare FRIA e procedura; valutare la rivalsa.

## Capitolo 7
1. Per evitare di penalizzare l'assistenza economica in base a comportamenti scollegati (rischio di punteggio sociale) e per minimizzare i dati; i dati tributari restano usabili per i soli controlli previsti dalla legge.
2. Perché la media può nascondere errori molto più alti per sottogruppi specifici, proprio quelli più vulnerabili.
3. Per esempio: rischi delegati al fornitore (fare un'analisi propria per sottogruppi); sorveglianza ridotta alla firma (sorveglianti formati, autorità, indicatori); "sostituisce la DPIA" (la FRIA integra, non sostituisce); notifica omessa (va notificata all'ACN).

## Capitolo 8
1. Perché il fornitore ha interesse a escludere l'alto rischio e i controlli delle autorità sono successivi: il Comune deve verificare da sé.
2. Sul confine tra decisione assistita e decisione unicamente automatizzata, che dipende dal peso effettivo dell'output nella decisione.
3. Su EUR-Lex.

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
- **D.lgs. 9 settembre 2026, n. 160**, adeguamento al regolamento (UE) 2024/1689 in materia di IA nelle attività di polizia e di responsabilità civile e penale (GU n. 214 del 15 settembre 2026): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-09-09;160).
- **D.lgs. 31 marzo 2023, n. 36** (Codice dei contratti pubblici), art. 30: [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2023-03-31;36~art30).
- **Legge 7 agosto 1990, n. 241** (procedimento amministrativo): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241).
- **D.lgs. 26 maggio 1997, n. 152**, art. 1-bis (informazione sui sistemi automatizzati): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-05-26;152).
- **D.lgs. 30 giugno 2003, n. 196** (Codice privacy), artt. 2-ter e 2-sexies: [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-06-30;196).
- **D.lgs. 7 marzo 2005, n. 82** (CAD), art. 71: [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82).
- **D.lgs. 18 agosto 2000, n. 267** (TUEL), art. 147-bis: [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2000-08-18;267).
- **D.l. 8 ottobre 2021, n. 139**, art. 9, commi 9-12 (sospensione del riconoscimento facciale fino al 31 dicembre 2027): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2021-10-08;139~art9).
- **Legge 7 gennaio 2026, n. 1** (funzioni della Corte dei conti e responsabilità amministrativa; nuova definizione di colpa grave): [Normattiva](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2026-01-07;1).

## Giurisprudenza

- **Consiglio di Stato, sez. VI, sentenza n. 2270 dell'8 aprile 2019** (algoritmo come atto amministrativo informatico; piena conoscibilità) e **sentenza n. 8472 del 13 dicembre 2019** (conoscibilità, non esclusività, non discriminazione, anche per l'attività discrezionale): [giustizia-amministrativa.it](https://www.giustizia-amministrativa.it), ricerca per sezione e numero.
- **Corte di giustizia UE, 7 dicembre 2023, C-634/21** (SCHUFA, ECLI:EU:C:2023:957), su art. 22 GDPR: [curia.europa.eu](https://curia.europa.eu/juris/liste.jsf?num=C-634/21); **27 febbraio 2025, C-203/22** (Dun & Bradstreet Austria), su art. 15, par. 1, lett. h), GDPR: [curia.europa.eu](https://curia.europa.eu/juris/liste.jsf?num=C-203/22).

## Linee guida

- **AgID, Linee guida per l'adozione dell'IA nella pubblica amministrazione**, Determinazione n. 169 del 9 novembre 2026: [agid.gov.it](https://www.agid.gov.it/it/linee-guida), sezione Intelligenza artificiale.
- **Commissione europea, linee guida sulle pratiche di IA vietate** (4 febbraio 2025) e **sulla definizione di sistema di IA** (6 febbraio 2025), non vincolanti: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai).
