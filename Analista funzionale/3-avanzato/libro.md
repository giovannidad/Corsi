---
titolo: Analista funzionale
sottotitolo: Dal buon analista al senior
livello: Livello avanzato
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo è il terzo e ultimo livello del corso. Presuppone la padronanza dei livelli base e medio: requisiti verificabili, elicitazione con più stakeholder, BPMN e UML, tabelle decisionali, requisiti non funzionali misurabili, specifiche di integrazione e migrazione, tracciabilità, collaudo e revisione. Qui non si impara «un altro strumento»: si impara a ragionare da senior, cioè a decidere con informazioni incomplete, a valutare compromessi, a evitare gli errori sottili che commettono anche i professionisti esperti.

## Che cosa saprai fare alla fine
Al termine del livello avanzato sarai in grado di:

1. valutare un progetto in termini di valore (obiettivi, indicatori, business case di massima) e collegare i requisiti a esso;
2. progettare un linguaggio condiviso di dominio e individuare contesti delimitati con un event storming;
3. valutare l'effetto di vincoli architetturali (eventi, consistenza, idempotenza, saghe) sulla specifica funzionale;
4. condurre il reverse engineering funzionale di un sistema legacy e definire una strategia di sostituzione;
5. integrare nell'analisi sicurezza, privacy by design, valutazione d'impatto e accessibilità;
6. valutare criticamente un capitolato pubblico e redigere i requisiti di un'acquisizione;
7. diagnosticare requisiti ambigui o contraddittori e progettare una strategia di negoziazione;
8. impostare un processo di qualità dell'analisi e guidare un team di analisti.

## Come è organizzato
Nove capitoli (dallo 0 all'8). Rispetto ai livelli precedenti trovi meno procedure e più **casi difficili**, compromessi e riquadri di approfondimento. Le domande di autoverifica sono in gran parte aperte: nelle soluzioni trovi una risposta modello, ma spesso ne esistono altre valide, purché motivate.

Il caso conduttore evolve: cinque Comuni (fittizi) dell'Unione «Valli del Borgo», di cui Borgovalle è capofila, vogliono una piattaforma condivisa di servizi scolastici (mensa, trasporto, centri estivi) e sostituire il sistema contabile e il vecchio foglio di calcolo. Tutti i nomi, i numeri e le soglie sono inventati a scopo didattico.

## Quanto tempo serve
Una giornata (6-7 ore) con il docente; da soli, 12-15 ore. Non c'è un livello successivo: la «strada oltre» sta nel capitolo 8 e nelle letture finali.

> **Attenzione.** Il livello avanzato non è «più nozioni». Se salti le autoverifiche e le discussioni, otterrai un elenco di argomenti ma non il giudizio: quello si allena applicando e sbagliando su casi reali.

# 0. Ripasso mirato del livello medio

## In questo capitolo
- Richiami solo i punti che il livello avanzato usa di continuo.

## Tracciabilità e impatto
Ogni requisito ha ID, fonte, priorità, criterio di verifica e collegamenti in avanti (casi d'uso, regole, test) e all'indietro (obiettivo). Una richiesta di modifica segue cinque passi: registrare, analizzare l'impatto, decidere, aggiornare, verificare. L'impatto si valuta su requisiti, processi, dati, interfacce, requisiti non funzionali, test, persone e tempi.

## Regole e requisiti non funzionali
Le regole di business si separano dai requisiti, si numerano e si esprimono, quando possibile, con tabelle decisionali, controllando completezza, coerenza e valori limite. Un requisito non funzionale misurabile ha scala, condizioni, soglia e metodo di verifica, e usa percentili invece delle medie.

## Integrazioni e migrazioni
Per ogni integrazione si specificano scopo, modalità (API, file, eventi), volumi, mappatura, regole, errori, sicurezza e responsabilità. Un'operazione è idempotente se ripetuta produce lo stesso effetto di una sola esecuzione. Una migrazione ha profilazione, mappatura, prove, riconciliazione e cutover.

## Il metodo
Il metodo (cascata, agile, ibrido) si sceglie sul contesto: stabilità dei requisiti, contratto, rischio, stakeholder, dimensione, consegne parziali.

## Domande di autoverifica
1. Quali sono i quattro elementi di un requisito non funzionale misurabile?
2. Che cosa significa idempotenza e perché conta per i pagamenti?
3. Quali aree guarda un'analisi di impatto?

# 1. Dall'analisi al valore

## In questo capitolo
- Formuli obiettivi e indicatori misurabili.
- Costruisci un business case di massima.
- Colleghi i requisiti agli obiettivi con l'impact mapping.

## Perché ci interessa
Un analista junior si chiede «che cosa deve fare il sistema». Un senior si chiede prima: «perché lo facciamo, e come sapremo che è servito?». Un sistema che implementa perfettamente tutti i requisiti ma non muove nessun indicatore che interessa all'organizzazione è un fallimento ben documentato. E molte richieste, appena si ricostruisce l'obiettivo, si rivelano superflue o sostituibili da soluzioni più economiche.

## Obiettivi e indicatori
Un **obiettivo** è un risultato desiderato dell'organizzazione, non una funzione del sistema. Un buon obiettivo è specifico, misurabile, assegnato, realistico e datato (formula SMART; il significato esatto delle lettere varia da una fonte all'altra). Per misurarlo servono **indicatori** (KPI, Key Performance Indicator) definiti con precisione:

| Elemento | Esempio |
|---|---|
| Obiettivo | Ridurre il carico dello sportello per le iscrizioni alla mensa |
| Indicatore | Numero di iscrizioni gestite allo sportello nel mese di settembre |
| Valore di partenza (baseline) | 1.200 (misurato lo scorso anno) |
| Valore obiettivo | ≤ 360 (cioè -70%) entro settembre del primo anno di esercizio |
| Fonte e frequenza | Registro dello sportello, mensile |
| Responsabile | Responsabile ufficio scuola |

> **Attenzione.** Senza una *baseline* misurata prima, l'obiettivo non si potrà mai verificare. Una delle prime azioni di un analista senior, spesso, è far misurare lo stato attuale.

Distingui indicatori di **risultato** (che cosa è cambiato: meno accessi allo sportello) da indicatori di **attività** (quante funzioni sono state consegnate). I secondi misurano l'impegno, non il valore.

## Un business case di massima
Un **business case** confronta costi e benefici di un'iniziativa. L'analista non è l'esperto finanziario, ma deve saperne costruire una versione di massima per discutere con chi decide.

Esempio (tutti i dati sono inventati):

| Voce | Importo |
|---|---|
| Costo di realizzazione (una tantum) | 120.000 € |
| Costo annuo di manutenzione e canoni | 15.000 € |
| Beneficio: ore di operatore risparmiate (1.500 ore × 25 €/ora) | 37.500 €/anno |
| Beneficio: riduzione dei pagamenti insoluti | 8.000 €/anno |
| **Beneficio netto annuo** | 37.500 + 8.000 − 15.000 = 30.500 €/anno |
| **Tempo di ritorno** (payback) | 120.000 / 30.500 ≈ 3,9 anni |

Che cosa dice questa tabella? Che, solo con benefici monetari, l'investimento si ripaga in quasi quattro anni. Se l'ente ritiene la soglia accettabile di tre anni, il progetto «non passa» così com'è. A questo punto l'analista ha tre leve oneste:

1. **ridurre il perimetro** (togliere funzioni «Could» e «Won't» che pesano sui costi);
2. **aumentare i benefici misurabili** (per esempio estendendo il servizio ad altri Comuni che dividono i costi);
3. **dichiarare i benefici non monetari** (qualità del servizio, tempi per il cittadino, conformità normativa) lasciando a chi decide il compito di valutarli, senza trasformarli in numeri inventati.

> **Attenzione.** L'errore professionale è «far quadrare» il business case gonfiando i benefici. I numeri che ti danno vanno verificati («da dove viene l'ipotesi di 1.500 ore?»); se non sono verificabili, vanno dichiarati assunzioni, con un intervallo e non con un valore unico.

## Impact mapping
L'**impact mapping** (Gojko Adzic) è una tecnica per collegare obiettivi, persone e funzioni. È una mappa ad albero con quattro livelli, che si costruisce con una sola domanda per livello:

| Livello | Domanda | Esempio |
|---|---|---|
| Obiettivo (*Why*) | Perché lo facciamo? | Ridurre del 70% le iscrizioni allo sportello |
| Attori (*Who*) | Chi può influenzare il risultato? | Genitori; ufficio scuola |
| Impatti (*How*) | Quale comportamento deve cambiare? | I genitori si iscrivono da soli online, senza chiamare l'ufficio |
| Consegne (*What*) | Che cosa possiamo fornire per produrre l'impatto? | Iscrizione online con identità digitale; promemoria; assistenza guidata |

Dall'albero si sceglie la **consegna più piccola che produce l'impatto**. Una funzione che non porta a nessun impatto sull'obiettivo è candidata a «Won't». È anche un ottimo antidoto alle richieste di funzioni «perché le altre città ce l'hanno».

## Roadmap e valore a fette
Un'**roadmap** ordina le consegne nel tempo secondo valore e rischio. Il criterio non è «che cosa è più facile» ma «che cosa riduce prima l'incertezza e porta valore»: spesso conviene consegnare presto la parte più rischiosa (l'integrazione con la piattaforma dei pagamenti), per scoprire i problemi quando correggerli costa poco.

## Esempio svolto: la richiesta del cruscotto
Il sindaco chiede un «cruscotto con tutti i dati delle iscrizioni». Invece di partire dalle funzioni, l'analista chiede: «Quale decisione prenderebbe guardandolo?». La risposta: «Capire a luglio se serve un secondo turno in mensa». Allora l'obiettivo è decidere il numero di turni; l'impatto è avere a luglio una previsione affidabile; la consegna minima è un report mensile con numero di iscritti per scuola e stima dei pasti. Il cruscotto costoso, con venti grafici, diventa una consegna rinviata («Won't this time»): meno costi, stesso valore.

## Riepilogo
- Un obiettivo è un risultato dell'organizzazione e si misura con indicatori con baseline, target, fonte e responsabile.
- Un business case di massima confronta costi e benefici (payback, benefici netti); i benefici non monetari si dichiarano come tali.
- L'impact mapping lega obiettivo, attori, impatti e consegne; si sceglie la consegna più piccola che produce l'impatto.
- La roadmap affronta presto i rischi maggiori.

## Domande di autoverifica
1. Perché una baseline è indispensabile?
2. Se il payback calcolato è di 3,9 anni e l'ente accetta 3, che cosa puoi proporre?
3. Distingui un indicatore di risultato da uno di attività, con un esempio.
4. Come trasformeresti la richiesta «voglio un cruscotto» in una richiesta basata sul valore?

# 2. Domain-driven design per analisti

## In questo capitolo
- Costruisci un linguaggio condiviso con gli esperti di dominio.
- Individui contesti delimitati e li metti in relazione.
- Usi l'event storming per scoprire il dominio.

## Perché ci interessa
Nel livello base ci eravamo imposti un glossario con «un solo termine per concetto». Funziona in un progetto piccolo. In un progetto con cinque Comuni, un ufficio contabile, una ditta di ristorazione e una scuola, la parola «iscrizione» significa cose diverse: per la scuola è l'ammissione dell'alunno, per il Comune è l'adesione al servizio mensa, per la ragioneria è un debito da incassare. Imporre un solo significato globale è un errore: le persone semplicemente non lo useranno. Serve un metodo per gestire i significati diversi senza perdere coerenza.

## Linguaggio ubiquo e contesto delimitato
Il **domain-driven design** (DDD), proposto da Eric Evans, è un approccio che parte dal dominio e dal suo linguaggio. Due idee ci servono:

- Il **linguaggio ubiquo** (*ubiquitous language*): un linguaggio comune a esperti di dominio, analisti e sviluppatori, usato nei discorsi, nei documenti e nel codice, dentro un certo ambito.
- Il **contesto delimitato** (*bounded context*): il confine entro cui un modello e il suo linguaggio hanno un significato preciso. Fuori dal confine lo stesso termine può significare altro.

La conseguenza pratica: invece di un unico glossario aziendale, si mantengono glossari per contesto e una **mappa dei contesti** che dice come si traducono.

| Termine | Contesto «Servizio mensa» | Contesto «Scuola» | Contesto «Contabilità» |
|---|---|---|---|
| Iscrizione | Adesione dell'alunno al servizio per un anno | Ammissione dell'alunno alla scuola | (non usato; si parla di «posizione») |
| Alunno | Persona che consuma i pasti | Studente con classe e sezione | Intestatario di debito: il genitore |
| Pagamento | Credito del genitore o saldo di un periodo | (non pertinente) | Incasso registrato in contabilità, con riferimento al capitolo |

> **Attenzione.** Non risolvere i conflitti di significato con una parola «tecnica» astratta («entità», «soggetto», «elemento»). Sembra neutra e non è di nessuno. Meglio mantenere i termini degli esperti, ciascuno nel suo contesto, e rendere esplicita la traduzione fra contesti.

## La mappa dei contesti
La **mappa dei contesti** mostra i contesti e il tipo di relazione. Alcune relazioni tipiche, descritte da Evans e dalla letteratura successiva:

| Relazione | Significato | Esempio |
|---|---|---|
| Cliente-fornitore | Un contesto a monte serve uno a valle; il valle può chiedere modifiche | La mensa dipende dai dati degli alunni della scuola |
| Conformista | Il valle accetta il modello del monte senza poterlo cambiare | La mensa si adatta al formato dei dati della piattaforma pagamenti |
| Strato anticorruzione | Il valle traduce il modello del monte per proteggere il proprio | Un traduttore tra il sistema contabile esistente e il nuovo servizio |
| Kernel condiviso | Due contesti condividono una parte piccola del modello, con accordo stretto | Anagrafica dei genitori usata da mensa e trasporto |

Per l'analista la mappa risponde a domande molto concrete: chi decide quando un dato cambia? chi paga la traduzione? quale squadra è responsabile di che cosa?

## Event storming
L'**event storming** (Alberto Brandolini) è un workshop per scoprire il dominio mettendo insieme esperti e sviluppatori davanti a una parete. Si lavora con foglietti adesivi di colori diversi (le convenzioni variano; quelle abituali sono):

| Elemento | Domanda | Colore tipico |
|---|---|---|
| Evento di dominio | Che cosa è successo? (verbo al passato: «Iscrizione approvata») | Arancione |
| Comando | Che cosa ha causato l'evento? («Approvare iscrizione») | Blu |
| Aggregato | Chi riceve il comando e ne garantisce le regole? («Iscrizione») | Giallo |
| Regola o politica | «Quando succede X, allora Y» | Lilla (viola chiaro) |
| Sistema esterno | Chi o che cosa partecipa da fuori? | Rosa |
| Punto dolente (*hot spot*) | Dubbio, conflitto, domanda aperta | Rosa fluo |

I colori sono una convenzione e variano da un facilitatore all'altro; nel glossario dell'event storming curato dalla comunità ddd-crew, ad esempio, il termine «aggregato» è considerato superato e sostituito da «vincolo» (*constraint*), sempre su foglietto giallo pallido.

La sequenza di lavoro tipica: prima si scrivono, in ordine cronologico, **tutti gli eventi** (anche in disordine); poi si ordinano; poi si cercano i punti dolenti; infine si raggruppano gli eventi in contesti e si cercano comandi, aggregati e politiche.

### Esempio svolto: pagamento
Eventi emersi in una sessione (frammento): *Posizione di debito creata*, *Pagamento avviato*, *Pagamento riuscito*, *Pagamento rifiutato*, *Ricevuta emessa*, *Saldo aggiornato*, *Insoluto segnalato*.

Politiche: «quando *Pagamento riuscito* allora emettere *Ricevuta* e aggiornare *Saldo*»; «quando passano 30 giorni dalla *Posizione di debito creata* senza pagamento, allora segnalare *Insoluto*».

Punti dolenti: l'esito del pagamento può arrivare in ritardo o due volte (cap. 3); chi può annullare un pagamento già riuscito? La contabilità e la mensa non concordano su quando un incasso è «definitivo».

Il valore non sono i foglietti ma ciò che emerge: **conflitti di significato** tra persone (la contabilità dice «incassato», la mensa «pagato»), **politiche nascoste** nella testa di qualcuno e **dipendenze** tra contesti.

> **Approfondimento.** Il DDD è nato per la progettazione del software, non per l'analisi funzionale in senso stretto. Per l'analista è utile come disciplina del linguaggio e come strumento di scoperta, ma non obbliga a usarne il vocabolario di progetto (aggregati, repository) con il committente. Con gli esperti di dominio si parla il loro linguaggio; i termini di DDD servono al dialogo con i progettisti.

## Controesempio: quando il DDD è eccessivo
Un'applicazione che registra pochi dati con regole semplici (per esempio un elenco di eventi comunali) non ha bisogno di contesti delimitati: il costo di mantenere più glossari supera il beneficio. Il segnale per usare questi strumenti è la presenza di significati in conflitto, di più gruppi con linguaggi propri, di regole complesse.

## Riepilogo
- Il linguaggio ubiquo vale entro un contesto delimitato; fuori, gli stessi termini possono avere altri significati.
- Si mantengono glossari per contesto e una mappa dei contesti con relazioni (cliente-fornitore, conformista, strato anticorruzione, kernel condiviso).
- L'event storming fa emergere eventi, comandi, regole e punti dolenti; il valore sta nei conflitti scoperti.
- Gli strumenti vanno usati dove c'è complessità di dominio, non per default.

## Domande di autoverifica
1. Perché imporre un glossario unico a tutti è rischioso in un progetto con più uffici?
2. Che cosa fa uno strato anticorruzione, e quando lo useresti?
3. Quali sono i primi due passi di un event storming?
4. Dai un esempio di segnale che il DDD è eccessivo per un progetto.

# 3. Architettura e funzione

## In questo capitolo
- Capisci come i vincoli architetturali influenzano ciò che si può specificare.
- Specifichi comportamenti con eventi, consistenza ritardata, ripetizioni e fallimenti parziali.

## Perché ci interessa
L'analista funzionale non progetta l'architettura, ma può scrivere requisiti che l'architettura non può soddisfare, o ignorare vincoli che cambiano il comportamento visibile. Esempio: «Il saldo del genitore deve sempre riflettere in tempo reale tutti i pagamenti». Se i pagamenti arrivano da una piattaforma esterna con notifica asincrona, «tempo reale» è impossibile da garantire; si può garantire un ritardo massimo. Un senior capisce abbastanza di architettura da *non specificare l'impossibile* e da esplicitare ciò che l'utente vedrà.

## Chiamate sincrone e asincrone
In una **chiamata sincrona** chi chiede aspetta la risposta; in una **asincrona** invia la richiesta (o un messaggio) e riceve l'esito dopo, attraverso una notifica o interrogando di nuovo. L'asincrono è tipico di integrazioni con sistemi esterni, di operazioni lunghe e di architetture a eventi, in cui i componenti si scambiano **eventi** («pagamento riuscito») senza chiamarsi direttamente.

Che cosa cambia per la specifica:

| Domanda | Perché conta |
|---|---|
| Che cosa vede l'utente mentre aspetta? | Serve uno stato intermedio («pagamento in elaborazione») nell'interfaccia e nel modello |
| Che cosa succede se l'esito non arriva? | Servono timer, interrogazioni di verifica, una procedura manuale |
| Che cosa succede se l'esito arriva due volte, o in ordine diverso? | Servono regole di deduplica e di ordinamento |
| Chi è la fonte di verità per lo stato? | Evita due sistemi che affermano cose diverse |

## Consistenza immediata e finale
In un sistema con più componenti (per esempio un servizio per le iscrizioni e uno per i pagamenti) i dati non si aggiornano necessariamente nello stesso istante. Si parla di **consistenza immediata** quando ogni lettura vede l'ultimo dato scritto, di **consistenza finale** (*eventual consistency*) quando, in assenza di nuove modifiche, tutti i componenti convergono allo stesso valore dopo un certo tempo.

La conseguenza per l'analista: dove il ritardo è tollerabile, si specifica **quanto** e **che cosa vede l'utente nel frattempo**; dove non lo è (per esempio non incassare due volte la stessa posizione), si specifica una regola che lo impedisca.

> **Esempio.** «Il saldo mostrato al genitore deve essere aggiornato entro 60 secondi dalla ricezione dell'esito del pagamento per il 95% dei pagamenti; nel frattempo la pagina mostra "pagamento in elaborazione"». Questo requisito dice all'architetto quanto può essere lento, e all'utente che cosa deve aspettarsi.

## Idempotenza e ripetizioni
Nei sistemi distribuiti, un messaggio può arrivare più volte (la rete ritrasmette, il mittente riprova). Un'operazione **idempotente** può essere ripetuta senza cambiare l'effetto: «imposta lo stato a Pagato» lo è; «aggiungi 10 euro al saldo» non lo è. Un modo per rendere sicura un'operazione non idempotente è associare a ogni richiesta un **identificativo univoco** (chiave di idempotenza): il ricevente ricorda gli identificativi già elaborati e ignora i duplicati.

Specifica funzionale corrispondente: «Ogni esito di pagamento è identificato da un codice univoco della piattaforma. Se un esito con lo stesso codice è già stato registrato, il sistema lo ignora e risponde positivamente senza modificare il saldo». E un criterio di accettazione: dato che l'esito del pagamento P-100 è già registrato, quando arriva di nuovo lo stesso esito, allora il saldo non cambia e l'evento è registrato nell'audit come duplicato.

## Fallimenti parziali e saghe
Un processo che attraversa più sistemi (registrare l'iscrizione, creare il debito, inviare l'avviso al genitore) può fallire a metà. Non c'è una «transazione» unica che copra tutto. Si usa allora una **saga**: una sequenza di passi locali, ciascuno con una **azione di compensazione** che annulla gli effetti se i passi successivi falliscono.

Esempio per l'iscrizione:

| Passo | Se riesce | Compensazione se un passo successivo fallisce |
|---|---|---|
| 1. Registrare l'iscrizione | Stato «in attesa» | Marcare l'iscrizione «non completata» |
| 2. Creare la posizione di debito | Debito creato | Annullare la posizione di debito |
| 3. Inviare l'avviso al genitore | Avviso inviato | (nessuna: l'avviso non si ritira; si invia un secondo avviso di correzione) |

L'analista deve decidere con gli stakeholder *che cosa significa «annullare»* in ciascun caso, perché è una decisione di dominio, non tecnica: un avviso inviato non si cancella; un'esigenza di privacy può richiedere di cancellare dati; una scrittura contabile spesso non si cancella ma si storna con un'altra scrittura.

## Che cosa serve sapere (e che cosa no)
Non devi saper progettare un sistema a microservizi. Devi saper chiedere agli architetti:

1. quali operazioni sono sincrone e quali no, e che ritardi sono realistici;
2. se i messaggi possono duplicarsi o arrivare in ordine diverso;
3. come si ripristina il sistema dopo un guasto (RTO e RPO già visti);
4. quali componenti sono la fonte di verità per quali dati;
5. quali sono i limiti (volumi, tempi di risposta) delle integrazioni esterne.

E devi tradurre le risposte in comportamenti visibili e in criteri di accettazione.

> **Attenzione.** L'errore opposto è specificare soluzioni tecniche («il sistema deve usare una coda di messaggi») dove serve il comportamento («l'esito deve essere registrato anche se il sistema è temporaneamente non disponibile, senza perdite»). Il requisito dichiara il comportamento; la tecnica spetta al progetto. Fa eccezione un vincolo dichiarato (per esempio l'obbligo di usare un'infrastruttura esistente).

## Riepilogo
- Le integrazioni asincrone richiedono stati intermedi, gestione di esiti mancanti, duplicati e fuori ordine.
- La consistenza finale si specifica con un ritardo massimo e con ciò che l'utente vede nel frattempo.
- L'idempotenza (chiave univoca) evita effetti doppi; le saghe gestiscono i fallimenti parziali con compensazioni decise dal dominio.
- L'analista specifica il comportamento, non la tecnica, e sa quali domande porre agli architetti.

## Domande di autoverifica
1. Perché «il saldo deve essere sempre aggiornato in tempo reale» è un requisito problematico?
2. Perché «aggiungi 10 euro al saldo» non è idempotente? Come si rende sicuro?
3. Che cos'è un'azione di compensazione e perché la sua definizione è una decisione di dominio?
4. Riscrivi «il sistema deve usare una coda di messaggi per i pagamenti» come requisito di comportamento.

# 4. Sistemi legacy: reverse engineering funzionale e migrazione

## In questo capitolo
- Ricostruisci il comportamento di un sistema esistente.
- Scegli una strategia di sostituzione e di coesistenza.

## Perché ci interessa
Quasi nessun progetto parte da zero. L'Unione «Valli del Borgo» ha un sistema gestionale degli anni Duemila, scritto da un fornitore che non c'è più, con poca documentazione. Nessuno sa esattamente che cosa fa. Quando lo si sostituisce, i requisiti scritti dagli utenti descrivono ciò che *credono* faccia, mentre il sistema fa anche cose che nessuno ricorda e da cui altri processi dipendono.

## Il reverse engineering funzionale
Il **reverse engineering funzionale** ricostruisce *che cosa* un sistema esistente fa, non *come* è scritto. Le fonti, da incrociare:

| Fonte | Che cosa dà | Limite |
|---|---|---|
| Utenti | Come lo usano, che cosa lo scontenta | Dicono ciò che ricordano; non conoscono ciò che avviene in automatico |
| Osservazione del sistema in uso | Flussi reali, scorciatoie, aggiramenti | Copre i casi comuni, meno quelli rari |
| Documentazione e manuali | Intenzioni originali | Spesso superata |
| Dati (database, esportazioni) | Strutture reali, valori usati, anomalie | Richiede interpretazione |
| Report, stampe, file prodotti | Output da cui altri dipendono | Si scoprono usando il sistema |
| Log e tracciamenti | Che cosa viene davvero eseguito | Servono accessi tecnici |
| Codice (con uno sviluppatore) | Regole nascoste, calcoli | Costoso; la regola può essere sbagliata o obsoleta |

Un metodo pratico:

1. **Inventario degli output**: quali file, report, stampe, messaggi produce? Chi li usa? Ogni output è un potenziale requisito.
2. **Inventario degli ingressi e delle integrazioni**: chi lo alimenta? (caricamenti notturni, importazioni periodiche).
3. **Riproduzione dei calcoli**: per le regole importanti, rifare i calcoli a mano su un campione e confrontare con il sistema («test caratterizzanti»).
4. **Cercare le regole nascoste** nei campi vuoti, nei codici speciali, negli «usi creativi» dei campi liberi.
5. **Classificare** ciò che si scopre: da replicare, da migliorare, da eliminare.

> **Attenzione.** Il legacy contiene regole che sono *difetti consolidati*: se un calcolo era sbagliato da anni e nessuno se n'è accorto, rifarlo uguale è un errore; correggerlo senza dirlo, però, cambia gli importi che le famiglie pagano. Ogni difformità tra «vecchio» e «nuovo» va segnalata e decisa da chi ne ha l'autorità.

### Esempio svolto: la regola che nessuno aveva scritto
Nel vecchio foglio di calcolo, le tariffe «arrotondano all'ingiù» il totale mensile di ciascuna famiglia al multiplo di 0,50 euro. Nessun regolamento lo prevede, ma l'ufficio scuola non se ne era accorto: la formula lo faceva e i totali «sembravano giusti». Scoperto confrontando 40 famiglie a campione con un calcolo corretto (differenze fra 0,00 e 0,49 euro). Decisione da prendere: mantenere (effetto: leggero favore alle famiglie, ma incassi inferiori), correggere (aumenta gli importi pagati), o formalizzare un arrotondamento per regolamento. È una decisione politica e contabile, non dell'analista: il compito dell'analista è scoprire la regola, quantificare l'effetto (differenza media × numero di famiglie) e portarla a chi decide.

## Strategie di sostituzione

| Strategia | Descrizione | Pro | Contro |
|---|---|---|---|
| Big bang | Si spegne il vecchio e si accende il nuovo in un giorno | Un solo passaggio | Rischio altissimo; difficile tornare indietro |
| Per fasi | Si sostituisce un modulo per volta | Rischio distribuito | Coesistenza lunga; integrazioni provvisorie |
| Parallelo | I due sistemi lavorano insieme per un periodo e si confrontano i risultati | Verifica sui dati reali | Doppio lavoro per gli utenti |
| Strangler (soffocamento graduale) | Il nuovo sistema intercetta funzioni una alla volta e il vecchio si riduce fino a sparire | Rischio basso; valore precoce | Richiede un punto di intercettazione e disciplina |

La metafora dello **strangler** (descritta da Martin Fowler) è quella di una pianta che cresce attorno a un albero finché lo sostituisce. In pratica: si sceglie una funzione (per esempio l'iscrizione), si realizza nel nuovo sistema, si instradano le richieste verso il nuovo e si lascia al vecchio il resto; si ripete.

La scelta dipende da rischio, contratto, dati e dalla possibilità di far convivere i sistemi. L'analista contribuisce con la mappa delle dipendenze (chi consuma gli output del vecchio sistema) e con il piano dei dati.

## Coesistenza: i problemi nascosti
Durante la transizione dati e regole vivono in due posti. Domande da porre:

1. Qual è la **fonte di verità** di ciascun dato in ogni fase?
2. Come si sincronizzano? Con che ritardo?
3. Che cosa succede quando una modifica avviene nel sistema sbagliato?
4. Come si **verifica la parità**: gli stessi dati di ingresso producono gli stessi risultati (o differenze note e approvate)?
5. Qual è il **piano di ritorno** (rollback) e fino a quando è praticabile?

> **In pratica.** La **prova in parallelo** (*parity testing*) è uno degli strumenti più efficaci: si eseguono i due sistemi con gli stessi dati per un periodo e si analizza ogni differenza. Ogni differenza è o un errore del nuovo, o un difetto del vecchio, o una regola nascosta. In tutti e tre i casi ne hai imparato qualcosa che nessun intervistato ti avrebbe detto.

## Riepilogo
- Il reverse engineering funzionale incrocia utenti, osservazione, dati, output, log e codice; parte dall'inventario degli output.
- Le regole nascoste e i difetti consolidati vanno scoperti, quantificati e decisi da chi ne ha l'autorità.
- Strategie: big bang, per fasi, parallelo, strangler; scelta secondo rischio e possibilità di coesistenza.
- Nella coesistenza si definiscono fonte di verità, sincronizzazione, verifica di parità e rollback.

## Domande di autoverifica
1. Perché l'inventario degli output è il primo passo?
2. Che cosa fai se scopri che il vecchio sistema calcola un importo in modo sbagliato da anni?
3. Perché il big bang è rischioso e quando potrebbe essere comunque adeguato?
4. Che cos'è la prova in parallelo e che cosa ti insegna ogni differenza?

# 5. Sicurezza, privacy e accessibilità by design

## In questo capitolo
- Integri sicurezza e privacy nell'analisi, non alla fine.
- Riconosci quando serve una valutazione d'impatto sulla protezione dei dati.
- Specifichi requisiti di accessibilità verificabili.

## Perché ci interessa
Sicurezza, privacy e accessibilità aggiunte a posteriori costano molto di più e funzionano meno bene. L'analista è nel punto giusto per farle entrare presto: decide quali dati servono, chi li vede, per quanto tempo li si conserva, chi può usare il servizio. In un servizio che tratta dati di minori e dati sulla salute (le allergie alimentari), un errore non è un difetto: è un danno a persone.

> **Attenzione.** Questo capitolo indica le domande che l'analista deve porre e dove cercare le risposte. Non è consulenza legale. I riferimenti normativi vanno controllati nel testo vigente e, per le questioni di diritto, con chi ne risponde nell'ente (responsabile della protezione dei dati, responsabile per la transizione al digitale, ufficio legale).

## La privacy nell'analisi

### Che cosa cambia nella specifica
Il Regolamento (UE) 2016/679 (GDPR) all'art. 25 chiede di integrare la protezione dei dati nella fase di progettazione e per impostazione predefinita (*data protection by design and by default*). L'analista traduce questo principio in scelte concrete:

| Principio | Domanda | Esempio nel caso Borgovalle |
|---|---|---|
| Minimizzazione | Serve davvero questo dato? | Il codice fiscale dell'alunno serve? La data di nascita completa o solo la fascia d'età? |
| Limitazione della finalità | Per quale scopo è raccolto? Può essere riusato? | I dati sulle allergie servono solo alla preparazione dei pasti, non alla contabilità |
| Limitazione della conservazione | Per quanto tempo? Che cosa succede dopo? | Cancellazione o anonimizzazione dopo il periodo di conservazione stabilito (da definire con il titolare) |
| Accesso minimo | Chi vede che cosa? | La ditta di ristorazione vede il menù speciale, non il nome completo dei genitori |
| Impostazioni predefinite | Che cosa vede e condivide l'utente di default? | Nessun dato visibile ad altri genitori; consensi non pre-selezionati |
| Diritti degli interessati | Come si esercitano accesso, rettifica, cancellazione? | Funzioni o procedure per rispondere alle richieste, con tempi |

Il **titolare del trattamento** (qui l'ente) decide finalità e mezzi; il **responsabile del trattamento** (qui, per esempio, il fornitore del servizio) tratta i dati per conto del titolare. L'analista aiuta a individuare i ruoli, che hanno conseguenze contrattuali.

### Categorie particolari e minori
I dati sulla salute appartengono alle **categorie particolari di dati**, per le quali il GDPR (art. 9) prevede divieti di principio e deroghe specifiche. I dati sui minori richiedono attenzione ulteriore. In pratica, un requisito come «il sistema registra le allergie dell'alunno» genera subito un elenco di domande da girare al responsabile della protezione dei dati: su quale base giuridica si trattano? chi può vederle? per quanto tempo? come si proteggono (cifratura, accessi registrati)? Non si decide in autonomia: si registra come punto aperto con responsabile.

### La valutazione d'impatto (DPIA)
L'art. 35 GDPR prevede che quando un trattamento può presentare un **rischio elevato** per i diritti e le libertà delle persone, il titolare faccia prima una **valutazione d'impatto sulla protezione dei dati** (DPIA). Il testo indica casi in cui è sempre richiesta (tra cui il trattamento su larga scala di categorie particolari di dati e la sorveglianza sistematica di zone accessibili al pubblico, oltre alla profilazione con effetti significativi); l'autorità di controllo nazionale pubblica elenchi ulteriori, e il Gruppo di lavoro «Articolo 29» ha pubblicato criteri (linee guida WP 248) per riconoscere i trattamenti ad alto rischio. Per il nostro servizio, se il trattamento di dati sulla salute dei minori risultasse «su larga scala» (cinque Comuni, migliaia di alunni) la DPIA va valutata seriamente.

Per l'analista la DPIA è utile in due modi: *ricevere* i suoi esiti come requisiti (misure da implementare) e *alimentarla* con i flussi di dati, i ruoli e le integrazioni che solo l'analisi conosce. Una DPIA fatta senza i flussi reali è un documento vuoto.

> **Approfondimento.** Le linee guida del Comitato europeo per la protezione dei dati (EDPB) 4/2019 trattano la protezione dei dati fin dalla progettazione e per impostazione predefinita. Sono un riferimento da consultare insieme al testo del GDPR.

## Sicurezza: pensare come un avversario
Oltre ai requisiti di ruoli e audit (livello medio), un analista senior usa un po' di **modellazione delle minacce**: si chiede come qualcuno potrebbe abusare del sistema. Una lista di controllo semplice è STRIDE (da *Spoofing*, *Tampering*, *Repudiation*, *Information disclosure*, *Denial of service*, *Elevation of privilege*), nata alla Microsoft: impersonare un utente, alterare dati, negare di aver fatto un'azione, divulgare informazioni, bloccare il servizio, ottenere permessi non spettanti.

Un trucco efficace per l'analisi: scrivere **casi d'abuso** accanto ai casi d'uso. Esempio: «Un genitore modifica l'identificativo nella richiesta per vedere le allergie di un alunno non suo». Da qui nasce un requisito: «Ogni richiesta di dati di un alunno è consentita solo se l'utente è genitore o delegato dell'alunno; altrimenti è negata e registrata nell'audit» (con test: tentare l'accesso a identificativi altrui).

## Accessibilità
L'**accessibilità** è la capacità di un servizio di essere usato da persone con disabilità o limitazioni (vista, udito, movimento, cognitive) e con tecnologie assistive (lettori di schermo, navigazione da tastiera). Per i servizi digitali pubblici italiani il quadro comprende la legge 4/2004 e le linee guida dell'Agenzia per l'Italia Digitale (AgID) che fanno riferimento alla norma europea EN 301 549, la quale a sua volta rimanda alle Linee guida per l'accessibilità dei contenuti web (WCAG) del W3C. La versione 3.2.1 della EN 301 549 si basa su WCAG 2.1 (livelli A e AA); nel 2026 è stata pubblicata la versione 4.1.1, basata su WCAG 2.2. Quale versione sia richiamata dalla normativa e dalle linee guida AgID in vigore, i livelli di conformità e gli obblighi di dichiarazione vanno verificati sui testi vigenti, perché cambiano; l'AgID tiene una pagina dedicata.

L'analista dovrebbe scrivere requisiti **verificabili**:

- «Tutte le funzioni sono utilizzabili con la sola tastiera» (verifica: test manuale su un campione di percorsi);
- «Ogni campo del modulo ha un'etichetta associata e i messaggi di errore indicano il campo e come correggerlo» (verifica: audit automatico e manuale);
- «Il servizio è conforme ai requisiti di accessibilità applicabili ai servizi pubblici; viene pubblicata la dichiarazione di accessibilità» (verifica: audit con esito documentato; la dichiarazione è pubblicata da chi ne ha la responsabilità nell'ente).

> **Attenzione.** I controlli automatici individuano solo una parte dei problemi di accessibilità; servono prove manuali, con utenti reali se possibile. Un servizio che «passa il verificatore» non è per questo accessibile.

## Riepilogo
- Privacy e sicurezza si integrano nell'analisi: minimizzazione, finalità, conservazione, accesso minimo, impostazioni predefinite, diritti.
- Categorie particolari e dati di minori richiedono attenzione e confronto con chi ne risponde; la DPIA va valutata quando il rischio è elevato e va alimentata dai flussi reali.
- I casi d'abuso e STRIDE aiutano a individuare requisiti di sicurezza.
- I requisiti di accessibilità sono verificabili e si basano sulle norme e linee guida vigenti, verificate.

## Domande di autoverifica
1. Quali domande poni sul requisito «il sistema registra le allergie dell'alunno»?
2. Chi è titolare e chi è responsabile del trattamento nel caso Borgovalle?
3. Scrivi un caso d'abuso e il requisito che ne deriva.
4. Perché un audit automatico di accessibilità non basta?

# 6. Appalti e capitolati pubblici

## In questo capitolo
- Leggi e valuti un capitolato tecnico.
- Scrivi requisiti adatti a un'acquisizione pubblica.
- Conosci i vincoli di riuso e valutazione comparativa.

## Perché ci interessa
Per un fornitore della PA, il capitolato è il contratto: ciò che c'è scritto si deve consegnare, ciò che manca è una variante a pagamento. Per un ente, un capitolato debole produce offerte incomparabili, contenziosi e un sistema che non serve. L'analista funzionale senior è spesso chiamato a **scrivere** il capitolato per l'ente o a **leggerlo** per il fornitore, e in entrambi i casi deve vedere dove stanno i rischi.

> **Attenzione.** Il diritto dei contratti pubblici è un campo specialistico. Questo capitolo spiega come l'analista deve scrivere e valutare i requisiti, non sostituisce il responsabile unico del progetto, l'ufficio gare o il legale. Gli articoli citati vanno controllati nel testo vigente.

## Il quadro essenziale
- Il **Codice dei contratti pubblici** (D.Lgs. 36/2023) disciplina le procedure di acquisto. Tra i principi, l'art. 1 enuncia il *principio del risultato*: l'affidamento deve perseguire il miglior risultato in modo tempestivo e con il miglior rapporto qualità/prezzo. L'art. 108 prevede che i contratti siano aggiudicati con il criterio dell'offerta economicamente più vantaggiosa, individuata sulla base del miglior rapporto qualità/prezzo oppure, in alternativa, del solo prezzo o costo (anche del ciclo di vita); per alcune categorie di contratti, elencate nel comma 2, il criterio qualità/prezzo è obbligatorio. Il codice è stato modificato dal D.Lgs. 209/2024 (il cosiddetto correttivo) e da interventi successivi, anche sull'art. 108: il testo vigente va consultato prima di citarlo.
- Il **Codice dell'Amministrazione Digitale** (D.Lgs. 82/2005) all'art. 68 impone alle amministrazioni, prima di acquisire software, una **valutazione comparativa** delle soluzioni disponibili: sviluppo su misura, riuso di soluzioni di altre PA, software libero o a codice sorgente aperto, soluzioni in cloud, software proprietario in licenza o una combinazione di queste; il ricorso a software proprietario richiede una motivazione. L'art. 69 prevede che le amministrazioni titolari di software sviluppato su specifiche del committente pubblico lo rilascino con licenza aperta, con il codice sorgente in un repository pubblico, a disposizione per il riuso gratuito di altre amministrazioni, salvo eccezioni (per esempio ragioni di sicurezza); gli appalti devono garantire che l'amministrazione committente detenga i diritti necessari. L'AgID ha adottato le *Linee guida sull'acquisizione e il riuso di software per le pubbliche amministrazioni* (determinazione n. 115 del 9 maggio 2019; verificare eventuali aggiornamenti); su Developers Italia è disponibile un catalogo del software riusabile sviluppato dalle PA.

Per l'analista le conseguenze pratiche sono: prima di scrivere requisiti per sviluppare «su misura», chiedersi se esista una soluzione riusabile (e documentarlo); scrivere i requisiti in modo **neutrale rispetto alla tecnologia**; preparare la documentazione in modo che possa essere resa disponibile al riuso.

## Che cosa c'è in un capitolato tecnico
Un capitolato tecnico dettagliato (struttura tipica):

| Sezione | Contenuto | Rischio se scritto male |
|---|---|---|
| Contesto e obiettivi | Perché si acquista, risultati attesi | Offerte non allineate al bisogno |
| Perimetro | Che cosa è incluso ed escluso | Discussioni su «varianti» a lavori in corso |
| Requisiti funzionali | Che cosa deve fare il sistema | Requisiti vaghi interpretati a favore del fornitore |
| Requisiti non funzionali e livelli di servizio | Prestazioni, disponibilità, assistenza (SLA) | Penali non applicabili perché non misurabili |
| Integrazioni e dati | Sistemi e flussi, migrazione | Costi nascosti scoperti dopo |
| Sicurezza, privacy, accessibilità | Vincoli normativi | Non conformità dopo l'acquisto |
| Collaudo e accettazione | Come e quando si accetta | Contenzioso sul «finito» |
| Criteri di valutazione | Come si confrontano le offerte | Scelte contestabili |
| Condizioni contrattuali | Tempi, penali, proprietà, riuso, manutenzione | Dipendenza dal fornitore |

## Scrivere requisiti per una gara
Alcune regole specifiche, oltre a quelle viste:

1. **Requisiti minimi e migliorie.** I *requisiti minimi* sono condizione di ammissibilità; le *migliorie* sono elementi valutati con punteggio. Confonderli porta a offerte escluse ingiustamente o a punteggi arbitrari.
2. **Neutralità.** Non indicare marchi, prodotti o tecnologie specifiche, salvo vincoli motivati. Un requisito che solo un fornitore può soddisfare è un vizio.
3. **Verificabilità in gara.** Ogni requisito ha un modo per essere valutato: dichiarazione, documentazione, dimostrazione (*proof of concept*), test.
4. **Livelli di servizio misurabili.** Gli SLA devono avere definizione, metodo di misura, soglia e penale collegata (con il legale). Un SLA senza metodo di misura non è applicabile.
5. **Criteri di valutazione collegati agli obiettivi.** Se l'obiettivo è ridurre i tempi di iscrizione, il criterio premia la semplicità dimostrata, non l'elenco di funzioni.
6. **Proprietà e riuso.** Codice, documentazione e dati: chi ne è titolare, in che formati si restituiscono a fine contratto (*exit strategy*, portabilità dei dati).

### Esempio svolto: leggere un requisito di capitolato
Estratto: *«Il sistema dovrà essere altamente performante e di facile utilizzo, con un'interfaccia moderna, e integrarsi con i principali sistemi di pagamento.»*

| Problema | Rischio | Riscrittura proposta |
|---|---|---|
| «altamente performante» | Non misurabile; nessuna penale applicabile | Soglie con percentile e condizioni di carico (cap. 5 del livello medio) |
| «facile utilizzo» | Non verificabile; criterio soggettivo | Prova con utenti: almeno 4 su 5 completano l'iscrizione senza assistenza in meno di 10 minuti |
| «interfaccia moderna» | Gusto, non requisito | Eliminare, o sostituire con requisiti di accessibilità e di design di servizio (da riferimenti verificati) |
| «principali sistemi di pagamento» | Quali? Chi decide quali sono principali? | Elenco chiuso e vincolo: integrazione con la piattaforma nazionale dei pagamenti verso la PA, secondo le specifiche vigenti |

Per il fornitore che legge: ogni voce vaga è rischio. Si può chiedere un chiarimento nei termini previsti dalla procedura (scritto, che diventa parte degli atti di gara), oppure offrire in modo che la propria interpretazione sia esplicita.

## Fondi e vincoli di finanziamento
Alcuni progetti nascono da finanziamenti con condizioni proprie (per esempio i fondi del PNRR): traguardi e obiettivi con scadenze, rendicontazione, indicatori. L'analista deve capire quali parti del progetto sono **vincolate al finanziamento** (che cosa si deve consegnare entro quando) e quali sono libere, e inserire nel piano i punti di controllo. I dettagli di ciascun bando sono nelle regole del bando stesso: da leggere nel testo ufficiale.

## Riepilogo
- Il capitolato è il contratto: ciò che manca costa, ciò che è vago è rischio.
- Il CAD (artt. 68-69) impone valutazione comparativa e riuso; il Codice dei contratti pubblici (D.Lgs. 36/2023) disciplina le procedure; i testi vigenti vanno consultati.
- Requisiti minimi e migliorie vanno distinti; i requisiti sono neutrali, verificabili in gara e misurabili; gli SLA hanno metodo di misura.
- I vincoli di finanziamento diventano scadenze e controlli nel piano.

## Domande di autoverifica
1. Perché un SLA senza metodo di misura non è applicabile?
2. Qual è la differenza tra requisito minimo e miglioria?
3. Quali domande poni, da analista, prima di scrivere un capitolato per sviluppo su misura?
4. Riscrivi in modo verificabile: «Il fornitore deve garantire assistenza rapida e qualificata».

# 7. Ambiguità, conflitto e negoziazione

## In questo capitolo
- Diagnostichi requisiti ambigui o contraddittori.
- Gestisci conflitti con una strategia di negoziazione.
- Comunichi in modo efficace con il management.

## Perché ci interessa
Un senior non è chi non incontra conflitti, ma chi li riconosce presto e li tratta con metodo. La maggior parte dei «problemi tecnici» di un progetto è in realtà un conflitto non risolto tra persone che non sanno di non essere d'accordo: ciascuna crede di aver chiesto la stessa cosa.

## Diagnosi: che tipo di problema è?

| Sintomo | Possibile causa | Prima mossa |
|---|---|---|
| Due persone usano la stessa parola in modo diverso | Contesti con significati diversi | Glossario per contesto; esempio concreto |
| Richieste incompatibili | Interessi diversi su una risorsa | Distinguere posizioni e interessi (vedi sotto) |
| Requisiti che cambiano ogni settimana | Obiettivo non chiaro o stakeholder non allineati | Tornare all'obiettivo; fissare chi decide |
| Nessuno risponde ai punti aperti | Nessuno ne è proprietario, o non è loro priorità | Assegnare un responsabile e una data; farlo vedere ai superiori |
| Il committente chiede una soluzione («fai così») | Bisogno non esplicitato | Cinque perché; riportare al bisogno |
| La specifica dice una cosa, il diagramma un'altra | Documenti non sincronizzati | Una sola fonte di verità; revisione |

Un test utile sui requisiti contraddittori: prova a scrivere un **caso di test** per ciascuno. Se due requisiti non possono essere soddisfatti dallo stesso test, sono in conflitto.

## Posizioni e interessi
Il metodo della negoziazione basata sugli interessi (Fisher e Ury, *Getting to Yes*) separa le **posizioni** (ciò che qualcuno chiede: «voglio il pagamento anticipato») dagli **interessi** (ciò che gli serve davvero: «non voglio insoluti»). Due posizioni opposte spesso hanno interessi compatibili. Nell'esempio già visto: la ragioneria (interesse: incassi certi) e i genitori (interesse: non anticipare grandi somme) possono trovare un accordo su un credito minimo anticipato più un pagamento a consumo, o su pagamento mensile con blocco dopo un certo ritardo.

Strumenti pratici:

1. Chiedere «perché è importante per te?» finché emerge l'interesse.
2. Generare **più opzioni** prima di scegliere.
3. Usare **criteri oggettivi** (norme, dati, benchmark, esperienza di altri enti).
4. Conoscere la propria **alternativa migliore se non si trova accordo** (BATNA) e quella degli altri.

Il ruolo dell'analista, in genere, non è decidere ma **facilitare**: rendere visibili i conflitti, chiarire le opzioni e i loro costi, portare la scelta a chi ne ha l'autorità, e registrarla.

## Registrare le decisioni
Un **registro delle decisioni** (*decision log*) contiene, per ciascuna decisione: contesto, opzioni considerate, scelta, motivazione, chi ha deciso, data, impatto. Evita di rifare discussioni già chiuse e protegge l'analista dal «non l'avevamo detto».

| ID | Decisione | Opzioni | Chi | Data | Motivazione |
|---|---|---|---|---|---|
| D-012 | Pagamento a credito anticipato con soglia minima di 20 € | A. anticipato totale; B. posticipato mensile; C. credito con soglia | Dirigente area servizi | (data) | Riduce insoluti senza obbligare a grandi anticipi; parere ragioneria acquisito |

## Gestire l'incertezza
Non tutto si risolve discutendo. Quando manca un'informazione, un senior sceglie fra:

- **chiedere** (se qualcuno la sa);
- **sperimentare** (una prova o un prototipo che risponda alla domanda, limitata nel tempo);
- **assumere** e proteggersi: dichiarare l'assunzione, stimare l'impatto se è sbagliata, e predisporre un punto di controllo;
- **ridurre il perimetro** se l'incertezza riguarda funzioni non essenziali.

Una **mappa delle assunzioni** ordina le assunzioni per impatto se sbagliate e per incertezza: si affrontano per prime quelle con alto impatto e alta incertezza.

## Parlare al management
I dirigenti hanno poco tempo e decidono sulla base di rischi, costi e tempi. Una comunicazione efficace:

1. **Parte dalla conclusione** («Chiedo la decisione su X entro il giorno Y») e poi dà le ragioni (il «principio della piramide» di Barbara Minto).
2. **Mostra le opzioni**, con costi, rischi e una raccomandazione motivata.
3. **Distingue fatti, assunzioni e opinioni.**
4. **Quantifica** quando può, e dichiara l'incertezza quando non può.
5. **Dice «non so» con un piano** («non so ancora; lo saprò dopo la prova di giovedì»).

> **Attenzione.** Dire sempre di sì è l'errore più pericoloso di un analista: porta a promettere consegne irrealistiche e a nascondere i rischi. Un senior sa dire «sì, se…» e «no, perché…, ma possiamo…».

### Esempio svolto: richiesta urgente
Il vicesindaco chiede una modifica urgente: gli sconti per famiglie numerose devono valere già dal prossimo mese, per un annuncio in conferenza stampa. Analisi rapida: serve nuova regola (RB-001), nuovo dato (nucleo familiare, già punto aperto PA-010), ricalcolo per iscrizioni già attive, comunicazioni ai genitori; il sistema attuale (foglio di calcolo) calcola a mano.

Risposta dell'analista in forma di opzioni:
- **A. Sì dal mese prossimo**, ma solo per le iscrizioni nuove e con verifica manuale del nucleo: fattibile, rischio medio di errori; costo: circa 10 ore di lavoro dell'ufficio (stima da confermare).
- **B. Dal primo giorno del mese dopo**, con regola e verifica automatica: fattibile, rischio basso; richiede la decisione su PA-010 entro una settimana.
- **C. Dal mese prossimo per tutti**: non raccomandato, perché richiede ricalcoli su dati non verificati e rischia errori sugli importi addebitati.

Raccomandazione: B, con annuncio che indica la decorrenza. Decisione richiesta: scelta tra A e B entro giovedì. È una risposta con dati, opzioni, rischi e decisione richiesta.

## Riepilogo
- Si diagnostica il tipo di problema (linguaggio, interessi, obiettivo, proprietà) prima di agire.
- La negoziazione basata sugli interessi distingue posizioni e interessi, genera opzioni, usa criteri oggettivi.
- Le decisioni si registrano con motivazione e responsabile.
- L'incertezza si affronta chiedendo, sperimentando, assumendo con controllo o riducendo il perimetro.
- Con il management: conclusione prima, opzioni, fatti distinti dalle opinioni, «sì se» e «no perché».

## Domande di autoverifica
1. Qual è la differenza tra posizione e interesse? Fai un esempio.
2. Come usi un caso di test per scoprire due requisiti in conflitto?
3. Quali informazioni contiene un registro delle decisioni?
4. Come rispondi a una richiesta urgente che non è realistica?

# 8. Essere senior

## In questo capitolo
- Imposti un processo di qualità dell'analisi.
- Riconosci gli antipattern più comuni.
- Guidi altri analisti e pianifichi la tua crescita.

## Perché ci interessa
Fino a qui abbiamo parlato di tecniche. Ciò che distingue un senior non è conoscerle tutte, ma l'**affidabilità del giudizio** e la capacità di rendere migliore il lavoro degli altri. Un senior produce analisi che reggono alla prova dello sviluppo e del collaudo, e fa crescere chi gli sta intorno.

## La qualità dell'analisi
### Revisioni tra pari
La **revisione tra pari** (*peer review*) è il modo più economico di trovare difetti prima che costino. Una buona pratica:

1. **Prepara**: il revisore riceve il documento con almeno due giorni di anticipo, con la lista di controllo del livello medio (ambiguità, completezza, coerenza, verificabilità, tracciabilità, fattibilità, terminologia).
2. **Commenta in modo specifico**: non «poco chiaro» ma «il requisito RF-014 non dice che cosa succede se l'ISEE è assente: propongo di aggiungere lo scenario».
3. **Separa gravità**: bloccanti (impediscono di realizzare), importanti, di forma.
4. **Chiudi il ciclo**: ogni commento ha una risposta e una decisione.
5. **Alterna i revisori**: chi non ha partecipato all'analisi vede ciò che gli autori non vedono più.

### Metriche (da usare con giudizio)
Le metriche aiutano a vedere tendenze, non a valutare le persone. Alcune utili:

| Metrica | Che cosa dice | Cautela |
|---|---|---|
| % di requisiti con test collegato | Verificabilità e tracciabilità | Non dice se i test sono buoni |
| Requisiti modificati dopo l'approvazione (volatilità) | Stabilità o immaturità dell'analisi | Il cambiamento può essere legittimo |
| Difetti trovati nel collaudo attribuibili all'analisi (requisito mancante o ambiguo) | Qualità dell'analisi | Richiede classificare onestamente i difetti |
| Punti aperti scaduti | Governo delle decisioni | Può indicare problemi nell'organizzazione, non dell'analista |
| Tempo medio di risposta ai punti aperti | Reattività degli stakeholder | Dipende dal contesto |

> **Attenzione.** Quando una metrica diventa un obiettivo («riduci i requisiti modificati»), si inizia a ottimizzare la metrica e non la qualità (si rifiutano modifiche legittime). Le metriche si usano per fare domande, non per giudicare.

## Gli antipattern
Errori ricorrenti, che anche professionisti esperti commettono:

| Antipattern | Sintomo | Rimedio |
|---|---|---|
| Analisi-paralisi | Mesi di documenti, nessuna consegna | Fissare il livello di dettaglio per fasi; consegnare a fette |
| Specifica-soluzione | Il documento descrive come, non cosa | Tornare ai bisogni; spostare le scelte tecniche al progetto |
| Requisito orfano | Nessuna fonte, nessun test | Tracciabilità; eliminare o giustificare |
| Il tuttologo | L'analista decide per gli esperti di dominio | Portare le decisioni a chi spettano |
| Documento cimitero | Documenti che nessuno aggiorna né legge | Pochi documenti, una sola fonte di verità, revisione |
| Dettaglio uniforme | Stessa profondità su tutto | Più dettaglio dove il rischio è alto |
| Il sì ai committenti | Accettare tutto senza analisi di impatto | Analisi di impatto e opzioni (cap. 7) |
| Ignorare l'eccezione | Solo percorso felice | Scenari alternativi sistematici |
| Linguaggio privato | Sigle e termini non spiegati | Glossario, termini degli esperti |

## Guidare altri analisti
Un senior moltiplica la sua efficacia con gli altri:

- **Delega con chiarezza**: obiettivo, ambito, criteri di qualità, scadenza, quando chiedere aiuto.
- **Insegna a fare le domande**: durante un'intervista fatta da un collega, ascolta e poi discuti insieme: quali domande hanno aperto? quali hanno chiuso?
- **Dà feedback tempestivo e specifico**: su un fatto, su un'abitudine che si può cambiare, con un esempio.
- **Crea standard leggeri**: modelli di documento, liste di controllo, convenzioni di nome (ID dei requisiti, numerazione di regole), condivisi dal team.
- **Condivide il contesto**: spiega perché si fa una cosa, non solo come.
- **Accetta che gli altri facciano diversamente**, purché la qualità sia verificabile.

## Crescere oltre
Un percorso di crescita ha tre direzioni, che si possono alternare:

1. **Profondità tecnica**: modellazione, dati, architetture, sicurezza.
2. **Profondità di dominio**: la PA, la finanza, la sanità, la produzione. Un senior vale molto di più in un dominio che conosce davvero.
3. **Ampiezza di influenza**: facilitazione, negoziazione, guida di team, rapporto con il management, strategia di prodotto.

Per strutturare lo sviluppo esistono riferimenti e certificazioni, utili ma non indispensabili: il BABOK Guide dell'IIBA con la certificazione CBAP, o la certificazione IREB per l'ingegneria dei requisiti (CPRE). Contano di più i progetti reali, la lettura di analisi altrui e la revisione periodica del proprio lavoro.

> **In pratica.** Tieni un diario degli errori di analisi (i tuoi): per ciascun difetto scoperto tardi, che cosa avrebbe permesso di vederlo prima. Dopo un anno avrai la tua lista di controllo personale, più utile di qualsiasi modello.

## Un piano di sviluppo in sei mesi (esempio)
| Mese | Obiettivo | Come |
|---|---|---|
| 1 | Misurare la propria qualità | Raccogliere esiti di collaudo degli ultimi progetti; classificare i difetti da analisi |
| 2 | Migliorare l'elicitazione | Registrare (con permesso) un'intervista e riascoltarla; contare domande aperte e chiuse |
| 3 | Migliorare i modelli | Rifare un diagramma BPMN con eccezioni e timer; chiedere una revisione |
| 4 | Dominio | Leggere norme e linee guida del proprio settore; scrivere una nota di sintesi con punti da verificare |
| 5 | Facilitazione | Condurre un workshop con un facilitatore esperto come osservatore |
| 6 | Guida | Fare da mentore a un collega su una piccola analisi; raccogliere feedback |

## Riepilogo
- La qualità dell'analisi si costruisce con revisioni tra pari, liste di controllo e metriche usate con giudizio.
- Gli antipattern si riconoscono dai sintomi e si correggono con rimedi precisi.
- Guidare significa delegare con chiarezza, insegnare a fare domande, dare feedback specifico, creare standard leggeri.
- La crescita ha tre direzioni: tecnica, dominio, influenza; un diario degli errori vale più di qualsiasi modello.

## Domande di autoverifica
1. Perché alternare i revisori migliora la revisione?
2. Perché una metrica diventata obiettivo smette di funzionare?
3. Riconosci l'antipattern: «Il documento è di 300 pagine e il team di sviluppo ha cominciato senza leggerlo».
4. Scrivi tre obiettivi del tuo piano di sviluppo per i prossimi sei mesi.

# Glossario

**Aggregato**: nel DDD, gruppo di oggetti trattato come unità coerente rispetto alle regole.

**Azione di compensazione**: passo che annulla gli effetti di un passo precedente di una saga.

**Baseline (di indicatore)**: valore di partenza di un indicatore, misurato prima dell'intervento.

**BATNA**: migliore alternativa a un accordo negoziato.

**Business case**: confronto di costi e benefici di un'iniziativa.

**Casi d'abuso**: scenari in cui qualcuno usa il sistema in modo malevolo.

**Consistenza finale (eventual consistency)**: proprietà per cui, in assenza di nuove modifiche, i componenti convergono allo stesso valore dopo un certo tempo.

**Contesto delimitato (bounded context)**: confine entro cui un modello e il suo linguaggio hanno significato preciso.

**DPIA**: valutazione d'impatto sulla protezione dei dati (GDPR, art. 35).

**Event storming**: workshop per scoprire un dominio a partire dagli eventi.

**Impact mapping**: tecnica che collega obiettivo, attori, impatti e consegne.

**Kernel condiviso**: parte del modello condivisa da due contesti con accordo stretto.

**KPI**: indicatore chiave di prestazione.

**Linguaggio ubiquo**: linguaggio comune a esperti, analisti e sviluppatori entro un contesto.

**Minimizzazione**: principio per cui si trattano solo i dati necessari.

**Parity testing**: prova in parallelo di vecchio e nuovo sistema con gli stessi dati.

**Payback**: tempo di ritorno dell'investimento.

**Reverse engineering funzionale**: ricostruzione di ciò che un sistema esistente fa.

**Saga**: sequenza di passi locali con compensazioni per gestire fallimenti parziali.

**SLA**: accordo sui livelli di servizio, con metodo di misura e soglie.

**Strangler**: strategia di sostituzione graduale del vecchio sistema.

**Strato anticorruzione**: traduttore che protegge un contesto dal modello di un altro.

**STRIDE**: classificazione delle minacce (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege).

**Titolare / responsabile del trattamento**: chi decide finalità e mezzi / chi tratta i dati per conto del titolare.

# Soluzioni delle domande di autoverifica

## Capitolo 0
1. Scala, condizioni, soglia, metodo di verifica.
2. Un'operazione ripetuta ha lo stesso effetto di una sola esecuzione; evita doppi addebiti.
3. Requisiti, processi e modelli, dati, interfacce, requisiti non funzionali, test, persone e tempi.

## Capitolo 1
1. Senza un valore di partenza misurato non si può dimostrare che l'obiettivo è stato raggiunto.
2. Ridurre il perimetro, aumentare i benefici misurabili (per esempio condividendo il sistema con altri enti), dichiarare i benefici non monetari lasciando la valutazione a chi decide; senza gonfiare i numeri.
3. Risultato: «iscrizioni allo sportello a settembre»; attività: «numero di funzioni consegnate».
4. Chiedendo quale decisione si prenderebbe con il cruscotto; poi definendo l'impatto e la consegna minima che lo produce (per esempio un report mensile).

## Capitolo 2
1. Perché i significati variano tra uffici; l'imposizione non viene seguita e nasconde i conflitti.
2. Traduce il modello di un altro contesto per proteggere il proprio; si usa verso sistemi esistenti con modelli diversi (per esempio il sistema contabile).
3. Scrivere tutti gli eventi di dominio, poi ordinarli cronologicamente.
4. Un'applicazione con dati semplici, un solo gruppo di utenti, pochi termini in conflitto.

## Capitolo 3
1. In presenza di integrazioni asincrone è impossibile garantire il tempo reale; si può garantire un ritardo massimo (per esempio 60 secondi al 95%).
2. L'effetto dipende da quante volte viene eseguita; si usa un identificativo univoco per ignorare i duplicati.
3. Un passo che annulla un passo precedente; che cosa significa «annullare» (stornare, notificare, cancellare) dipende da regole di dominio, contabili e legali.
4. «L'esito di ogni pagamento deve essere registrato anche se il sistema è temporaneamente non disponibile, senza perdite e senza duplicazioni.»

## Capitolo 4
1. Perché gli output sono ciò da cui dipendono altri processi e persone; sono i requisiti più sicuri.
2. Lo segnali, ne quantifichi l'effetto e porti la decisione (correggere, mantenere, formalizzare) a chi ne ha l'autorità.
3. Un unico passaggio, senza possibilità di tornare indietro facilmente; può essere adeguato per sistemi piccoli, senza dipendenze, con dati limitati e rollback semplice.
4. Eseguire i due sistemi con gli stessi dati e confrontare; ogni differenza è un errore del nuovo, un difetto del vecchio o una regola nascosta.

## Capitolo 5
1. Base giuridica, finalità, chi può vedere, per quanto tempo, come si protegge, se serve una DPIA, parere del responsabile della protezione dei dati.
2. Titolare: l'ente (che decide finalità e mezzi); responsabile: il fornitore che tratta i dati per conto dell'ente (da confermare con i contratti).
3. Esempio: «Un genitore modifica l'identificativo nella richiesta per leggere i dati di un alunno non suo»; requisito: accesso consentito solo a genitore o delegato; altrimenti negato e registrato.
4. Perché individua solo una parte dei problemi; servono prove manuali e, se possibile, utenti reali.

## Capitolo 6
1. Perché senza metodo di misura non si può dimostrare il mancato rispetto della soglia e quindi applicare la penale.
2. Il requisito minimo è condizione di ammissibilità; la miglioria è valutata con punteggio.
3. Esiste una soluzione riusabile o libera? Quali alternative (art. 68 CAD)? Quali requisiti sono neutrali? Chi sarà titolare del codice e come si garantirà il riuso? Come si valuta l'offerta?
4. Per esempio: «Il fornitore deve rispondere alle richieste di assistenza di tipo bloccante entro 2 ore lavorative nel 95% dei casi, misurato mensilmente con il registro delle richieste; la qualifica del personale di assistenza è dichiarata e documentata in offerta» (valori da concordare).

## Capitolo 7
1. La posizione è ciò che si chiede; l'interesse è ciò che serve davvero. Esempio: «pagamento anticipato» (posizione) contro «evitare insoluti» (interesse).
2. Provando a scrivere un caso di test per ciascuno: se non può esistere un unico sistema che li soddisfi entrambi, sono in conflitto.
3. Contesto, opzioni, scelta, motivazione, chi ha deciso, data, impatto.
4. Con opzioni, rischi, costi e una raccomandazione, e chiedendo una decisione entro una data: «sì se…», «no perché…, ma possiamo…».

## Capitolo 8
1. Perché chi non ha partecipato vede ciò che gli autori non vedono più.
2. Perché si ottimizza la metrica anziché la qualità.
3. Documento cimitero (e probabilmente analisi-paralisi): conviene un quadro breve e dettagli per fette.
4. Risposta personale: per esempio misurare i propri difetti da analisi, condurre un workshop, fare da mentore.

# Per approfondire

- IIBA, *A Guide to the Business Analysis Body of Knowledge (BABOK Guide)*, versione 3.
- Adzic G., *Impact Mapping*, Provoking Thoughts, 2012; Patton J., *User Story Mapping*, O'Reilly, 2014.
- Evans E., *Domain-Driven Design*, Addison-Wesley, 2003; Brandolini A., *Introducing EventStorming*.
- Fowler M., articolo «StranglerFigApplication» (martinfowler.com).
- Fisher R., Ury W., Patton B., *Getting to Yes*, Penguin, 3ª ed., 2011 (prima edizione 1981); Minto B., *The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving* (l'opera è pubblicata in edizioni con titoli leggermente diversi, tra cui *The Pyramid Principle*).
- Wiegers K., Beatty J., *Software Requirements*, 3ª ed., Microsoft Press, 2013.
- ISO/IEC/IEEE 29148:2018; ISO/IEC 25010:2023.
- Linee guida EDPB 4/2019 su protezione dei dati fin dalla progettazione e per impostazione predefinita; Gruppo di lavoro «Articolo 29», Linee guida sulla DPIA (WP 248).
- AgID, *Linee guida sull'acquisizione e il riuso di software per le pubbliche amministrazioni* (determinazione n. 115 del 9 maggio 2019); Linee guida sull'accessibilità degli strumenti informatici; Developers Italia (developers.italia.it).
- Testi vigenti del D.Lgs. 82/2005 (CAD), del D.Lgs. 36/2023, del Regolamento (UE) 2016/679 e della legge 4/2004, su Normattiva ed EUR-Lex.
