---
titolo: Analista funzionale
sottotitolo: Le basi per trasformare i bisogni in specifiche
livello: Livello base
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo libro è il primo di tre livelli del corso per diventare analista funzionale. Si rivolge a chi ha una laurea triennale in informatica (o una formazione equivalente), sa programmare e conosce le basi dei database, ma non ha mai fatto analisi dei requisiti. Non servono conoscenze del lavoro in azienda o nella Pubblica Amministrazione: le spieghiamo man mano.

## Che cosa saprai fare alla fine
Al termine del livello base sarai in grado di:

1. distinguere analisi funzionale, analisi tecnica e business analysis, e descrivere il ruolo dell'analista;
2. classificare un'affermazione di un utente come bisogno, requisito o soluzione imposta;
3. scrivere requisiti funzionali e non funzionali verificabili;
4. condurre una breve intervista e riportarne gli esiti in requisiti e punti aperti;
5. rappresentare un processo semplice in BPMN;
6. redigere un caso d'uso con scenario principale e alternative;
7. scrivere user story conformi a INVEST con criteri di accettazione Given-When-Then;
8. costruire un modello del dominio con glossario e assemblare un documento di analisi.

## Come è organizzato
Il libro ha nove capitoli (dallo 0 all'8). Ogni capitolo si apre con gli obiettivi e con una situazione concreta, spiega i concetti, li applica in esempi svolti e si chiude con un riepilogo e alcune domande di autoverifica. Le soluzioni delle domande sono in fondo al libro. Alla fine trovi un glossario e un elenco di letture per approfondire.

Il filo conduttore è un caso fittizio: il Comune di Borgovalle vuole offrire alle famiglie un servizio online per iscrivere i figli alla mensa scolastica e pagare i pasti. Lo seguiremo dal primo colloquio al documento finale. Il Comune, le persone e i dati sono inventati, scelti per essere realistici. Qua e là confronteremo il caso con situazioni aziendali, per ricordare che il metodo è lo stesso.

## Quanto tempo serve
Circa una giornata (6-7 ore) con il docente; da soli, tra le 8 e le 10 ore comprese le autoverifiche. Il livello medio riprende da dove finisce questo.

> **In pratica.** L'analisi funzionale si impara facendo. Per ogni capitolo prova a ripetere gli esempi sul tuo lavoro, o su un servizio che usi ogni giorno (una banca online, un negozio, un'app comunale).

# 0. Prerequisiti

## In questo capitolo
- Richiami i tre concetti di informatica che useremo di continuo.
- Vedi dove si colloca l'analisi nel ciclo di vita del software.

## Perché ci interessa
Un'analisi funzionale parla a due pubblici: chi ha il problema e chi costruirà la soluzione. Per farlo bene bisogna conoscere il linguaggio di chi costruisce. Qui fissiamo il minimo.

## Il ciclo di vita del software
Un software nasce, viene usato e cambia nel tempo. Le attività tipiche sono sempre le stesse, anche se i metodi le organizzano in modo diverso:

| Attività | Domanda a cui risponde | Prodotto tipico |
|---|---|---|
| Analisi | Che cosa serve e perché? | Requisiti, modelli, documento di analisi |
| Progettazione | Come lo costruiamo? | Architettura, schemi, interfacce tecniche |
| Realizzazione | Costruiamolo | Codice |
| Verifica (test) | Funziona come richiesto? | Casi di test, esiti |
| Rilascio ed esercizio | Mettiamolo in uso | Software in produzione |
| Manutenzione | Come lo correggiamo e lo evolviamo? | Correzioni, nuove versioni |

Nei metodi tradizionali (a cascata) queste attività si susseguono in blocchi; nei metodi agili si ripetono in cicli brevi su piccole parti del prodotto. Nel livello medio confronteremo i metodi; per ora basta sapere che **l'analisi non sparisce mai**: cambia solo il momento e la quantità in cui si fa.

> **Attenzione.** Un errore trovato in fase di analisi costa poco; lo stesso errore trovato in produzione costa molto di più, perché va corretto in tutti i prodotti successivi (progetto, codice, test) e magari ha già prodotto danni. Per questo vale la pena investire nell'analisi.

## Il modello relazionale in due righe
Un database relazionale organizza i dati in tabelle. Una **entità** è un tipo di cosa su cui conserviamo dati (per esempio *Alunno*); una **chiave primaria** identifica una riga in modo univoco; una **chiave esterna** collega una riga di una tabella a una riga di un'altra. Le associazioni tra entità possono essere uno-a-uno, uno-a-molti o molti-a-molti. Nel capitolo 7 useremo questi concetti per descrivere i dati dal punto di vista del dominio, senza ancora pensare alle tabelle.

## UML in due pagine
**UML** (Unified Modeling Language) è un linguaggio grafico standard per descrivere sistemi software. Contiene molti tipi di diagramma; in questo livello ne usiamo due:

- il **diagramma dei casi d'uso** (capitolo 5), che mostra chi usa il sistema e per fare che cosa;
- il **diagramma delle classi** (capitolo 7), che mostra i concetti del dominio e le loro relazioni.

Lo standard è mantenuto dall'OMG (Object Management Group). Qui interessa solo saper leggere i simboli base: un rettangolo è una classe, un omino stilizzato è un attore, una linea è un'associazione.

## Riepilogo
- Il software ha un ciclo di vita; l'analisi serve a decidere *che cosa* costruire.
- Un errore di analisi scoperto tardi costa molto più che scoperto subito.
- Entità, chiavi e associazioni descrivono i dati; UML è il linguaggio grafico standard dei modelli.

## Domande di autoverifica
1. In quale attività del ciclo di vita si decide *che cosa* deve fare il sistema?
2. Perché un errore di analisi scoperto in produzione costa di più di uno scoperto nell'analisi?
3. A che cosa serve una chiave esterna?

# 1. Il ruolo dell'analista funzionale

## In questo capitolo
- Distingui analisi funzionale, analisi tecnica e business analysis.
- Descrivi che cosa produce un analista e con chi lavora.

## Perché ci interessa
Il Comune di Borgovalle ha deciso che le famiglie devono poter iscrivere i figli alla mensa online. L'ufficio scuola sa come funziona oggi il servizio; gli sviluppatori sanno scrivere un'applicazione web. Ma nessuno dei due sa dire all'altro, con precisione, che cosa l'applicazione deve fare. Quel "che cosa" è il lavoro dell'analista funzionale.

## Che cosa fa l'analista funzionale
L'**analista funzionale** è la persona che traduce le esigenze di un'organizzazione in una descrizione precisa di ciò che un sistema software deve fare, in modo che gli sviluppatori possano realizzarlo e i tester verificarlo. Il suo prodotto principale non è codice ma **conoscenza condivisa e scritta**: requisiti, modelli, regole.

Un'immagine utile, con il suo limite: l'analista è come un architetto che parla con la famiglia prima di disegnare la casa. Come l'architetto, ascolta bisogni e vincoli, propone, controlla che il progetto risponda alla richiesta. A differenza dell'architetto, però, in un progetto software i bisogni cambiano più spesso e il "cantiere" (lo sviluppo) parte spesso prima che tutto sia definito.

## Analisi funzionale, analisi tecnica, business analysis
Tre espressioni vicine, che nelle aziende si sovrappongono e sono usate in modo diverso da un posto all'altro. Come regola di orientamento:

| Figura | Domanda principale | Si occupa di |
|---|---|---|
| Business analyst | Perché e con quale valore? | Obiettivi, processi, business case, opportunità di miglioramento |
| Analista funzionale | Che cosa deve fare il sistema? | Requisiti, regole, flussi, dati di dominio, criteri di accettazione |
| Analista tecnico (o architetto) | Come lo realizziamo? | Architettura, tecnologie, strutture dati fisiche, prestazioni |

Dove un'azienda ha un solo "analista", quella persona copre di fatto una parte di ciascun ruolo. Quando leggi un annuncio di lavoro, guarda le attività richieste, più che il titolo.

> **Attenzione.** "Funzionale" non significa "semplice" né "senza tecnologia". Significa che si descrive ciò che il sistema fa e per chi, senza imporre come sarà costruito, tranne quando una scelta tecnica è un vincolo dichiarato (per esempio "deve usare il sistema di identità già in uso").

## Con chi lavora
- **Utenti e committenti**: chi ha il bisogno e chi paga. Sono gli *stakeholder* (capitolo 2).
- **Sviluppatori**: leggono la specifica per costruire. Se la trovano ambigua, perdono tempo o costruiscono la cosa sbagliata.
- **Tester**: usano i criteri di accettazione per verificare.
- **Product owner**: nei team agili è chi decide le priorità del prodotto; l'analista lo aiuta a preparare e dettagliare ciò che entra nel lavoro.
- **Project manager**: coordina tempi, costi, rischi. L'analista gli segnala le ambiguità e l'impatto delle modifiche.

## Che cosa produce
Il livello base ti porta a produrre questi artefatti, che ritroveremo nel documento finale:

- elenco di requisiti con priorità;
- modello dei processi (BPMN);
- casi d'uso e/o user story;
- modello del dominio e glossario;
- assunzioni e punti aperti;
- scenari di collaudo di alto livello.

## Le competenze che servono
Le competenze tecniche contano, ma una buona parte del mestiere è altro:

1. **Ascoltare e fare domande**, anche quelle che sembrano ingenue.
2. **Scrivere in modo preciso**: una frase ambigua, in un'analisi, diventa un difetto del software.
3. **Modellare**: ridurre una situazione complessa in diagrammi leggibili.
4. **Costruire accordo**: far convergere persone che vogliono cose diverse.
5. **Rimanere curiosi sul dominio**: chi fa analisi per un Comune deve imparare come funziona un Comune.

> **In pratica.** Un buon analista non dice "è impossibile" né "va bene" senza aver capito. Dice "ho capito questo, correggimi" e poi mette per iscritto.

## Riepilogo
- L'analista funzionale traduce esigenze in specifiche verificabili: il suo prodotto è conoscenza scritta e condivisa.
- Analisi funzionale (che cosa), tecnica (come) e business analysis (perché) sono diverse ma spesso si sovrappongono.
- Lavora con utenti, sviluppatori, tester, product owner e project manager.
- Le competenze relazionali e di scrittura contano quanto quelle tecniche.

## Domande di autoverifica
1. Qual è la differenza tra analisi funzionale e analisi tecnica?
2. Perché il prodotto principale dell'analista non è il codice?
3. Che cosa fa il tester con i criteri di accettazione?

# 2. Dal problema al requisito

## In questo capitolo
- Distingui stakeholder, bisogno, requisito e soluzione.
- Scrivi requisiti funzionali e non funzionali verificabili.
- Applichi i criteri di qualità e assegni una priorità.

## Perché ci interessa
La dirigente scolastica di Borgovalle dice: "Ci serve un'app con un grande pulsante rosso per iscrivere i bambini". È un requisito? No: è una soluzione già scelta, che nasconde un bisogno. Se la realizziamo alla lettera, forse non risolviamo nulla. Imparare a risalire dal pulsante al bisogno è il primo salto di qualità.

## Gli stakeholder
Uno **stakeholder** è una persona o un gruppo che influenza il progetto o ne è influenzato: chi lo usa, chi lo paga, chi lo gestisce, chi deve rispettarne le regole. Nel caso Borgovalle:

| Stakeholder | Interesse |
|---|---|
| Genitori | Iscrivere i figli e pagare senza andare allo sportello |
| Ufficio scuola | Avere i dati corretti e meno lavoro manuale |
| Ufficio ragioneria | Incassi riconciliati con i pagamenti |
| Dirigente scolastica | Sapere quanti pasti preparare ogni giorno |
| Ditta di ristorazione | Ricevere un elenco affidabile dei pasti |
| Responsabile privacy dell'ente | Trattare i dati dei minori in modo lecito |

> **Attenzione.** Dimenticare uno stakeholder è l'errore più comune e più costoso. Chiediti sempre: "chi altro usa questo dato? chi viene toccato da questo processo?"

## Bisogno, requisito, soluzione
Tre livelli che vanno tenuti separati.

- Un **bisogno** è ciò di cui qualcuno ha davvero necessità, espresso senza dire come soddisfarlo: "Le famiglie devono poter comunicare che il figlio mangerà a scuola, senza recarsi allo sportello".
- Un **requisito** è una condizione o capacità che il sistema deve soddisfare per rispondere a un bisogno, formulata in modo verificabile: "Il sistema deve permettere al genitore autenticato di iscrivere un figlio al servizio mensa per un anno scolastico".
- Una **soluzione** è un modo specifico di realizzarlo: "Un pulsante rosso nella home dell'app".

La soluzione imposta non è vietata, ma va riconosciuta: se è un vincolo vero (per esempio "dev'essere un'app perché il Comune ha già un'app dei servizi"), va scritta come vincolo con la sua fonte; se è solo un'idea, si torna al bisogno e si lasciano al team le alternative.

> **Esempio.** "Voglio che gli utenti scarichino un file Excel" è una soluzione. Domandando "che cosa ci fai con il file?" si scopre il bisogno: "Devo mandare l'elenco alla ditta di ristorazione ogni mattina". Il requisito potrebbe essere un invio automatico: più comodo per tutti, e nessun Excel.

Un trucco semplice per far emergere il bisogno è chiedere "perché?" più volte, finché si arriva a un obiettivo dell'organizzazione (la tecnica dei cinque perché).

## Requisiti funzionali e non funzionali
- Un **requisito funzionale** descrive *che cosa il sistema fa*: una funzione, un comportamento, una regola. Esempio: "Il sistema deve calcolare la tariffa del pasto in base alla fascia ISEE dichiarata".
- Un **requisito non funzionale** descrive *come bene lo fa* o in quali condizioni: prestazioni, sicurezza, usabilità, disponibilità, accessibilità. Esempio: "Il sistema deve rispondere a una ricerca in meno di 2 secondi per il 95% delle richieste in orario di punta".
- Un **vincolo** limita le scelte: normativo, tecnico, di budget o di tempo. Esempio: "Il pagamento deve avvenire tramite la piattaforma nazionale dei pagamenti verso la PA".

I requisiti non funzionali si dimenticano facilmente e causano molti fallimenti: un'applicazione perfetta dal punto di vista delle funzioni ma lenta, o inaccessibile a chi usa un lettore di schermo, è un'applicazione sbagliata.

## Quando un requisito è "buono"
La norma internazionale ISO/IEC/IEEE 29148:2018 sull'ingegneria dei requisiti elenca le caratteristiche di un buon requisito. Le più utili nel lavoro quotidiano:

| Caratteristica | Domanda di controllo |
|---|---|
| Necessario | Se lo togliessi, mancherebbe qualcosa di reale? |
| Singolare | Dice una sola cosa? (Se c'è una "e", forse sono due) |
| Non ambiguo | Può essere letto in un solo modo? |
| Completo | Contiene tutto ciò che serve per realizzarlo e provarlo? |
| Fattibile | Si può realizzare con tempi e mezzi dati? |
| Verificabile | Esiste un modo oggettivo per provare che è soddisfatto? |

Per scriverli conviene una forma regolare: "**Il sistema deve** + verbo + oggetto + condizione/soglia". Alcune parole sono segnali di rischio, perché non si possono verificare: *veloce, semplice, intuitivo, adeguato, facilmente, ecc., il più possibile, user-friendly*. Vanno sostituite con una soglia misurabile o, se la soglia non è nota, trasformate in un punto aperto da chiudere con il committente.

## Esempio svolto: riscrivere un requisito debole
Requisito iniziale: *"Il sistema deve essere veloce e permettere ai genitori di iscrivere e pagare facilmente."*

1. **Singolare?** No: contiene due funzioni (iscrivere, pagare) e una qualità (veloce). Separiamo.
2. **Verificabile?** "veloce" e "facilmente" non sono misurabili. Chiediamo al committente: "Quanto tempo è accettabile per completare l'iscrizione?". Risposta: "Un genitore deve riuscire in meno di 10 minuti al primo tentativo".
3. **Risultato**:
   - RF-001: Il sistema deve permettere al genitore autenticato di iscrivere un figlio al servizio mensa per un anno scolastico.
   - RF-002: Il sistema deve permettere al genitore autenticato di pagare i pasti.
   - RNF-001: Un genitore che non ha mai usato il servizio deve poter completare l'iscrizione in meno di 10 minuti (verifica: prova con 5 genitori campione, almeno 4 riescono).
   - RNF-002: Il sistema deve rispondere a ogni operazione in meno di 3 secondi per il 95% delle richieste (verifica: misura con strumento di test di carico).

> **Attenzione.** I numeri di questo esempio (10 minuti, 3 secondi, 95%) sono invenzioni didattiche. Nella realtà la soglia si concorda con il committente, sulla base di dati e obiettivi.

## Le priorità: MoSCoW
Non tutto si può fare subito. **MoSCoW** è una classificazione molto usata:

| Categoria | Significato |
|---|---|
| Must | Indispensabile: senza, il sistema non è accettabile |
| Should | Importante, ma esiste un'alternativa temporanea |
| Could | Utile se c'è tempo e budget |
| Won't (this time) | Escluso da questa consegna, si valuta in futuro |

Il "Won't" non significa "mai": serve a dichiarare onestamente che cosa è fuori dal perimetro, evitando fraintendimenti.

## Riepilogo
- Gli stakeholder sono tutti coloro che influenzano o subiscono il progetto: censirli presto.
- Bisogno, requisito e soluzione sono tre cose diverse: dalla soluzione si risale al bisogno chiedendo "perché".
- Requisiti funzionali (che cosa), non funzionali (come bene), vincoli (limiti).
- Un buon requisito è singolare, non ambiguo, verificabile; le parole vaghe vanno misurate o aperte come punti aperti.
- MoSCoW ordina i requisiti per importanza e dichiara cosa resta fuori.

## Domande di autoverifica
1. "Il sistema deve usare un database PostgreSQL": è un bisogno, un requisito o un vincolo? Che cosa chiedi per capirlo?
2. Perché "Il sistema deve essere intuitivo" non è un buon requisito?
3. Riscrivi "Il sistema deve inviare una mail e un SMS di conferma" in modo che sia singolare.
4. A che cosa serve la categoria "Won't (this time)"?

# 3. Elicitazione dei requisiti

## In questo capitolo
- Scegli una tecnica di raccolta adatta alla situazione.
- Prepari, conduci e verbalizzi una breve intervista.
- Registri assunzioni e punti aperti.

## Perché ci interessa
I requisiti non si "trovano" già pronti: vanno fatti emergere. Molta conoscenza è tacita: chi lavora da anni con il servizio mensa non pensa a dirti che a settembre le iscrizioni arrivano a ondate, o che i bambini con allergie hanno un menù speciale. L'**elicitazione** è l'insieme delle attività per far emergere, capire e confermare ciò che serve.

## Le tecniche principali

| Tecnica | Quando usarla | Limite |
|---|---|---|
| Intervista | Per capire un singolo ruolo in profondità | Dipende da cosa l'intervistato ricorda e vuole dire |
| Osservazione | Per vedere come si lavora davvero | Richiede tempo; l'osservato può comportarsi diversamente |
| Analisi dei documenti | Per moduli, regolamenti, report, vecchie specifiche | I documenti possono essere superati |
| Workshop | Per far convergere più stakeholder | Richiede facilitazione, può essere dominato dai più loquaci |
| Questionario | Per raccogliere opinioni da molte persone | Domande fisse, poca profondità |
| Prototipo | Per far reagire gli utenti a qualcosa di visibile | Rischio di discutere dettagli grafici anziché bisogni |

Nel livello base ci concentriamo su intervista, osservazione e analisi dei documenti; workshop e prototipi saranno approfonditi nel livello medio.

> **In pratica.** Combina sempre almeno due tecniche. Ciò che le persone *dicono* di fare e ciò che *fanno* spesso differiscono: un modulo cartaceo compilato a margine e le sue correzioni a penna raccontano molto più di un'intervista.

## Preparare un'intervista
1. **Obiettivo**: che cosa voglio capire? (esempio: come l'ufficio scuola gestisce oggi le iscrizioni)
2. **Interlocutore**: chi è, che ruolo ha, che cosa può sapere.
3. **Materiale**: moduli, regolamento, elenchi, schermate dei sistemi attuali.
4. **Scaletta**: 6-10 domande, dalle più generali alle più specifiche.
5. **Tempo**: 45-60 minuti; un secondo incontro è meglio di un colloquio troppo lungo.

## Condurre l'intervista
Le domande **aperte** ("Mi racconta come funziona l'iscrizione?") fanno raccontare; le **chiuse** ("L'iscrizione è annuale?") confermano un fatto. Alterna le due: aperte per scoprire, chiuse per precisare. Alcune domande utili in quasi ogni intervista:

- "Mi racconti l'ultima volta che è successo, passo per passo."
- "Che cosa succede quando qualcosa va storto?" (eccezioni)
- "Chi altro vede o usa questa informazione?" (stakeholder)
- "Quali numeri devo avere in mente? Quante iscrizioni, quando, quanti operatori?" (volumi)
- "Come capite che il lavoro è fatto bene?" (criteri di successo)
- "Che cosa c'è di obbligatorio per legge o per regolamento?" (vincoli)
- "C'è qualcosa che non ti ho chiesto e che dovrei sapere?"

> **Attenzione.** Evita le domande che suggeriscono la risposta ("Vi serve una dashboard, vero?"). Evita anche di proporre soluzioni troppo presto: ascolta, poi proponi.

## Esempio svolto: estratto di intervista
Intervista all'ufficio scuola di Borgovalle (fittizia).

- **Analista:** Mi racconta come funziona oggi l'iscrizione alla mensa?
- **Sig.ra Rossi (ufficio scuola):** I genitori vengono allo sportello a settembre con il modulo. Io inserisco i dati in un foglio di calcolo e do loro il bollettino per il pagamento.
- **Analista:** E se un genitore non ha l'attestazione ISEE?
- **Sig.ra Rossi:** Applico la tariffa massima. Se la porta dopo, ricalcolo.
- **Analista:** Con che frequenza ricalcola?
- **Sig.ra Rossi:** Ogni volta che qualcuno la porta; non so dire quante volte.

Che cosa ricaviamo, scritto in forma ordinata:

| Tipo | Contenuto |
|---|---|
| Fatto | L'iscrizione avviene allo sportello a settembre con modulo cartaceo |
| Regola | Senza attestazione ISEE si applica la tariffa massima |
| Regola | Se l'attestazione arriva dopo, la tariffa va ricalcolata |
| Punto aperto PA-001 | Quante volte l'anno si ricalcola? Da quando decorre il ricalcolo? |
| Possibile requisito | Il sistema deve consentire di caricare o dichiarare l'ISEE anche dopo l'iscrizione |

## Assunzioni e punti aperti
Quando manca un'informazione hai tre scelte: chiedere subito, fare un'**assunzione** (ipotesi ragionevole, dichiarata come tale) o aprire un **punto aperto** (domanda a cui qualcuno deve rispondere). In ogni caso, scrivilo. Un registro semplice:

| ID | Tipo | Testo | Chi risponde | Stato |
|---|---|---|---|---|
| A-001 | Assunzione | Il servizio si ripete ogni anno scolastico | Ufficio scuola | Da confermare |
| PA-001 | Punto aperto | Da quando decorre il ricalcolo della tariffa? | Ufficio scuola | Aperto |

> **Attenzione.** Un'assunzione non confermata che finisce nel codice è un difetto in attesa di esplodere. Il registro serve a vederla e a chiuderla.

## Dopo l'intervista
Entro 24 ore invia un breve **verbale**: ciò che hai capito, punti aperti, prossimi passi. Chiedi di correggerlo. È il modo più economico per scoprire fraintendimenti.

## Riepilogo
- L'elicitazione fa emergere requisiti con più tecniche: intervista, osservazione, analisi dei documenti (poi workshop, prototipi).
- Si prepara con obiettivo, interlocutore, materiale e scaletta.
- Domande aperte per scoprire, chiuse per precisare; chiedere eccezioni, volumi e vincoli.
- Ogni lacuna diventa assunzione o punto aperto, registrata e assegnata.
- Un verbale inviato subito riduce i fraintendimenti.

## Domande di autoverifica
1. Perché è utile osservare il lavoro oltre a intervistare?
2. Trasforma questa domanda in una domanda aperta: "Il pagamento è mensile?"
3. Qual è la differenza tra assunzione e punto aperto?
4. Perché inviare il verbale subito dopo l'intervista?

# 4. Modellare i processi con BPMN

## In questo capitolo
- Leggi un diagramma BPMN con gli elementi essenziali.
- Disegni un processo semplice "as is" con corsie e gateway.

## Perché ci interessa
Un requisito dice che cosa serve; un processo mostra *in quale sequenza di attività, e da chi*, si arriva al risultato. Le parole in un documento lungo nascondono i buchi; un diagramma li mostra: un percorso senza uscita, un'attività senza responsabile, una decisione dimenticata.

## Che cos'è BPMN
**BPMN** (Business Process Model and Notation) è la notazione standard, mantenuta dall'OMG, per disegnare i processi di lavoro. L'ultima versione pubblicata dall'OMG è la 2.0.2; la norma ISO/IEC 19510:2013 ne è la pubblicazione internazionale (corrisponde alla versione 2.0.1). Un **processo** è una sequenza di attività che porta a un risultato per qualcuno. Un diagramma BPMN è leggibile da persone di business e da sviluppatori.

## Gli elementi essenziali

| Elemento | Simbolo | Significato |
|---|---|---|
| Evento di inizio | Cerchio con bordo sottile | Da qui parte il processo |
| Evento di fine | Cerchio con bordo spesso | Il processo termina |
| Attività (task) | Rettangolo con angoli arrotondati | Un lavoro da fare |
| Gateway esclusivo | Rombo (con X) | Si sceglie *un solo* percorso in base a una condizione |
| Gateway parallelo | Rombo con + | Si seguono *tutti* i percorsi insieme |
| Flusso di sequenza | Freccia piena | Ordine delle attività |
| Corsia (lane) | Fascia orizzontale | Chi esegue le attività |
| Pool | Contenitore delle corsie | Un partecipante (organizzazione) |

Alcune regole di buona pratica:

1. Dai a ogni attività un nome nella forma **verbo + oggetto** ("Verificare dichiarazione ISEE", non "Verifica").
2. Etichetta ogni uscita di un gateway con la condizione ("ISEE presente", "ISEE assente").
3. Fai in modo che ogni percorso arrivi a un evento di fine.
4. Un diagramma deve stare in una pagina: se è troppo grande, dividilo in sottoprocessi (livello medio).

## Esempio svolto: l'iscrizione alla mensa oggi ("as is")
Un diagramma "as is" descrive come funziona oggi il processo, quello "to be" come funzionerà dopo. Disegniamo l'"as is" di Borgovalle, con due corsie: *Genitore* e *Ufficio scuola*. In forma testuale (leggi le righe come frecce di sequenza):

```
Corsia Genitore
  (Inizio: inizio anno scolastico)
  → [Compilare modulo di iscrizione]
  → [Consegnare modulo allo sportello]

Corsia Ufficio scuola
  → [Verificare modulo]
  → <X Modulo completo?>
        sì → [Inserire dati nel foglio di calcolo]
             → <X ISEE presente?>
                   sì → [Calcolare tariffa agevolata]
                   no → [Applicare tariffa massima]
             → [Consegnare bollettino di pagamento]
        no → [Restituire modulo al genitore] → (Fine: iscrizione non completata)

Corsia Genitore
  → [Pagare il bollettino in banca o in posta]
  → (Fine: iscrizione completata)
```

Che cosa ci fa vedere il diagramma:

- c'è un percorso per modulo incompleto, ma **non** c'è una regola su che cosa succede se il genitore non paga: lo segniamo come punto aperto PA-002;
- la tariffa viene calcolata a mano: è un candidato a un requisito di calcolo automatico;
- il genitore deve venire di persona: il nostro "to be" potrà eliminare questo passaggio.

> **Attenzione.** Disegna prima il processo *com'è*, anche se ti sembra brutto: sulle cose che non hai compreso non puoi migliorare nulla. E non anticipare il sistema nel diagramma "as is": non scrivere "il sistema invia la mail" in un processo che oggi non ha un sistema.

## Gateway esclusivo e parallelo
Nell'esempio abbiamo usato solo gateway esclusivi (una scelta). Un gateway **parallelo** si usa quando due attività avvengono insieme: dopo l'iscrizione, per esempio, si potrebbe *contemporaneamente* avvisare la ditta di ristorazione e inviare la conferma al genitore. Un errore tipico è confondere i due: un gateway esclusivo dove serviva il parallelo "perde" un percorso, e viceversa.

## Riepilogo
- BPMN 2.0 è la notazione standard per i processi; un diagramma mostra sequenza, decisioni e responsabili.
- Elementi essenziali: eventi, attività, gateway, flussi, corsie, pool.
- Attività nominate con verbo + oggetto; uscite dei gateway etichettate; ogni percorso termina.
- Si disegna prima l'"as is" e poi il "to be".
- Un diagramma fa emergere lacune: percorsi mancanti, responsabili assenti, decisioni dimenticate.

## Domande di autoverifica
1. Qual è la differenza tra gateway esclusivo e gateway parallelo?
2. Che cosa rappresenta una corsia?
3. Nel processo "as is" di Borgovalle, quale lacuna emerge riguardo al pagamento?
4. Riscrivi in forma corretta il nome dell'attività "Verifica".

# 5. Casi d'uso e scenari

## In questo capitolo
- Identifichi gli attori e i casi d'uso di un sistema.
- Scrivi un caso d'uso con scenario principale e alternative.

## Perché ci interessa
Il processo mostra il lavoro dell'organizzazione; il **caso d'uso** descrive l'interazione tra una persona (o un altro sistema) e il sistema per raggiungere un obiettivo. È il ponte fra la domanda "che cosa vuole fare l'utente?" e la specifica di ciò che il sistema deve rispondere a ogni suo passo.

## Attori e casi d'uso
Un **attore** è chi o che cosa interagisce con il sistema dall'esterno: una persona, un ruolo, un altro sistema. Un **caso d'uso** è una sequenza di interazioni tra un attore e il sistema che produce un risultato di valore per l'attore. L'insieme dei casi d'uso mostra il perimetro del sistema.

Ricorda: l'attore è un *ruolo*, non una persona. Lo stesso individuo può essere genitore e dipendente comunale; sono due attori diversi in due momenti diversi.

## Il diagramma dei casi d'uso
In UML il diagramma disegna un rettangolo (il sistema) con ovali (casi d'uso) e omini (attori) collegati da linee. Per Borgovalle:

```
Attori:  Genitore · Operatore ufficio scuola · Ditta di ristorazione · Piattaforma pagamenti (sistema esterno)

Sistema "Mensa online"
  Genitore                  → Iscrivere un figlio
  Genitore                  → Pagare i pasti            ← Piattaforma pagamenti
  Genitore                  → Consultare saldo e pasti consumati
  Operatore ufficio scuola  → Verificare e approvare iscrizioni
  Operatore ufficio scuola  → Gestire tariffe
  Ditta di ristorazione     → Scaricare elenco giornaliero dei pasti
```

Il diagramma è utile per la visione d'insieme, ma da solo non basta: **il valore sta nel testo di ogni caso d'uso**.

## Come si scrive un caso d'uso
Un modello semplice e completo:

| Campo | Contenuto |
|---|---|
| Nome | Verbo + oggetto |
| Attore principale | Chi vuole raggiungere l'obiettivo |
| Obiettivo | Che cosa ottiene l'attore |
| Precondizioni | Che cosa deve essere vero prima di iniziare |
| Scenario principale | I passi del percorso di successo |
| Scenari alternativi ed eccezioni | Che cosa succede se qualcosa cambia o va storto |
| Postcondizioni | Che cosa è vero alla fine |
| Regole collegate | Regole di business che si applicano |

Lo scenario principale si scrive in passi numerati, alternando azione dell'attore e risposta del sistema, con una sola azione per passo.

## Esempio svolto: Iscrivere un figlio

**Nome**: Iscrivere un figlio al servizio mensa
**Attore principale**: Genitore
**Obiettivo**: Registrare il figlio per l'anno scolastico, ottenere la tariffa corretta e la conferma
**Precondizioni**: Il genitore è autenticato; le iscrizioni sono aperte
**Postcondizioni**: L'iscrizione è registrata nello stato "in attesa di verifica"; il genitore ha ricevuto la conferma

*Scenario principale*

1. Il genitore sceglie "Iscrivi un figlio".
2. Il sistema mostra l'elenco dei figli già noti e permette di aggiungerne uno nuovo.
3. Il genitore sceglie o inserisce i dati del figlio (nome, data di nascita, scuola, classe).
4. Il sistema chiede se il figlio ha intolleranze o allergie alimentari o esigenze di menù per motivi religiosi.
5. Il genitore compila le informazioni richieste.
6. Il sistema chiede la dichiarazione dell'ISEE.
7. Il genitore dichiara il valore ISEE.
8. Il sistema calcola la tariffa e mostra il riepilogo.
9. Il genitore conferma.
10. Il sistema registra l'iscrizione, invia la conferma e la mostra in "Le mie iscrizioni".

*Scenari alternativi ed eccezioni*

- 3a. Il figlio è già iscritto per quell'anno: il sistema lo segnala e ripropone la scelta (fine caso d'uso senza nuova iscrizione).
- 7a. Il genitore non dichiara l'ISEE: il sistema applica la tariffa massima e lo comunica nel riepilogo (prosegue al passo 8).
- 9a. Il genitore abbandona: nessuna iscrizione registrata.
- *a. In qualsiasi momento il servizio non è disponibile: i dati inseriti non vanno persi e il genitore può riprendere.

*Regole collegate*: RB-001 (calcolo della tariffa), RB-002 (iscrizione unica per anno e figlio).

> **Attenzione.** I dati sull'allergia sono dati sulla salute di un minore, trattati con particolare cautela dal GDPR. Nell'analisi vanno segnalati subito con un requisito di protezione e un punto aperto per il responsabile privacy: non si lasciano al progettista.

> **In pratica.** Gli scenari alternativi sono la parte più preziosa. Il percorso felice si scrive da solo; il tempo di un analista si spende sui "che cosa succede se…".

## Riepilogo
- L'attore è un ruolo esterno al sistema; il caso d'uso è un'interazione che dà valore all'attore.
- Il diagramma mostra il perimetro; il testo di ogni caso d'uso porta il valore.
- Un caso d'uso ha nome, attore, obiettivo, pre e postcondizioni, scenario principale e alternative.
- Gli scenari alternativi ed eccezioni sono dove si trovano i requisiti nascosti.

## Domande di autoverifica
1. Perché l'attore è un ruolo e non una persona?
2. Che cosa contengono le precondizioni?
3. Scrivi uno scenario alternativo per il caso d'uso "Pagare i pasti" quando il pagamento viene rifiutato.
4. Perché il diagramma dei casi d'uso da solo non basta?

# 6. User story e criteri di accettazione

## In questo capitolo
- Scrivi una user story nel formato standard.
- Verifichi la qualità di una storia con INVEST.
- Scrivi criteri di accettazione Given-When-Then.

## Perché ci interessa
Nei team agili il lavoro si organizza in piccole unità di valore, da pianificare e consegnare presto. La **user story** è lo strumento più diffuso. Non sostituisce il pensiero dell'analista: lo sposta nel dettaglio, che si completa quando la storia sta per essere realizzata.

## Il formato
Una **user story** descrive una funzione dal punto di vista di chi la usa, in una frase:

> **Come** *ruolo*, **voglio** *obiettivo*, **in modo da** *beneficio*.

Esempio: "Come genitore, voglio vedere il saldo del credito mensa, in modo da sapere quando ricaricare".

La frase è un *promemoria* per una conversazione, non una specifica completa: il dettaglio emerge parlando con gli stakeholder e si fissa nei **criteri di accettazione**.

## INVEST: le caratteristiche di una buona storia
La sigla INVEST (dall'esperto di agile Bill Wake) ricorda sei qualità:

| Lettera | Qualità | Domanda di controllo |
|---|---|---|
| I | Independent (indipendente) | Si può realizzare senza aspettare un'altra storia? |
| N | Negotiable (negoziabile) | Il "come" è ancora aperto al dialogo? |
| V | Valuable (di valore) | Dà valore a un utente o all'organizzazione? |
| E | Estimable (stimabile) | Il team capisce abbastanza per stimarla? |
| S | Small (piccola) | Sta in un ciclo di lavoro? |
| T | Testable (verificabile) | Si può provare che è finita? |

## Criteri di accettazione con Given-When-Then
I criteri di accettazione dicono quando la storia è finita. Una forma molto usata è **Given-When-Then** (Dato-Quando-Allora):

- **Given** (dato): la situazione di partenza;
- **When** (quando): l'azione o l'evento;
- **Then** (allora): il risultato osservabile.

Esempio per la storia "Come genitore, voglio vedere il saldo...":

```
Scenario: saldo visibile dopo un pagamento
  Dato che il genitore ha un saldo di 20,00 euro
  E ha pagato 10,00 euro
  Quando apre la pagina "Saldo"
  Allora vede un saldo di 30,00 euro
  E vede il pagamento nell'elenco dei movimenti
```

Ogni criterio deve essere osservabile da un tester, senza interpretazioni.

## Storie troppo grandi: come dividerle
"Come genitore voglio gestire l'iscrizione" è troppo grande (una *epica*). Si divide per valore, non per strati tecnici:

| Divisione | Esempio |
|---|---|
| Per passo del flusso | Iscrivere un figlio / Pagare / Ricevere conferma |
| Per variante di regola | Tariffa con ISEE / Tariffa senza ISEE |
| Per ruolo | Genitore / Operatore |
| Per caso felice ed eccezioni | Iscrizione riuscita / Figlio già iscritto |

> **Attenzione.** Dividere per strati ("la storia del database", "la storia dell'interfaccia") produce parti che non danno valore da sole: non sono storie ma compiti tecnici.

## Storia o caso d'uso?
Non sono alternative: sono strumenti con scopi diversi.

| | User story | Caso d'uso |
|---|---|---|
| Formato | Una frase + criteri | Documento con scenari |
| Dettaglio | Basso, rinviato | Alto, anticipato |
| Adatto a | Metodi agili, prodotti che evolvono | Sistemi con molti scenari, capitolati, specifiche contrattuali |
| Rischio | Dettaglio perso se non si documenta | Eccesso di documento |

In molti progetti reali si usano insieme: i casi d'uso per capire e documentare i flussi, le storie per pianificare il lavoro.

## Esempio svolto: dalla storia grande alle storie piccole
Storia grande: *"Come genitore, voglio iscrivere mio figlio alla mensa e pagare, così non vado allo sportello."*

Verifica INVEST: non è piccola (S) e non è facile da stimare (E). Dividiamo per passo:

1. *Come genitore, voglio iscrivere un figlio per l'anno scolastico, in modo da non andare allo sportello.*
   - Dato che sono autenticato e le iscrizioni sono aperte, quando inserisco i dati del figlio e confermo, allora ricevo la conferma e vedo l'iscrizione in elenco.
   - Dato che il figlio è già iscritto per l'anno, quando provo a iscriverlo di nuovo, allora il sistema mi avvisa e non crea un duplicato.
2. *Come genitore, voglio dichiarare l'ISEE, in modo da pagare la tariffa corretta.*
   - Dato che dichiaro un ISEE, quando confermo, allora la tariffa mostrata corrisponde alla fascia (regola RB-001).
   - Dato che non dichiaro l'ISEE, quando confermo, allora si applica la tariffa massima e il sistema lo segnala.
3. *Come genitore, voglio pagare i pasti online, in modo da non recarmi in banca.*

> **In pratica.** Non pretendere di specificare tutto subito: scrivi le storie vicine al momento in cui verranno realizzate e tieni le altre a un livello più grezzo. Ma i criteri di accettazione delle storie "pronte" devono essere completi.

## Riepilogo
- Una user story: "Come … voglio … in modo da …"; è un promemoria per una conversazione.
- INVEST controlla la qualità: indipendente, negoziabile, di valore, stimabile, piccola, verificabile.
- I criteri Given-When-Then dicono quando la storia è finita.
- Si divide per valore e per flusso, non per strati tecnici.
- Storie e casi d'uso sono strumenti complementari.

## Domande di autoverifica
1. Scrivi una storia per "l'operatore vuole approvare un'iscrizione" nel formato standard.
2. Quale lettera di INVEST viola la storia "Realizzare il database delle iscrizioni"?
3. Scrivi un criterio Given-When-Then per "il genitore non può iscrivere due volte lo stesso figlio".
4. In quale caso preferiresti i casi d'uso alle storie?

# 7. Il modello del dominio e il glossario

## In questo capitolo
- Costruisci un modello del dominio con classi, attributi e relazioni.
- Applichi cardinalità e scrivi un glossario.

## Perché ci interessa
I requisiti parlano di "iscrizione", "tariffa", "figlio", "pasto". Se ciascuno li intende in modo diverso, il sistema sarà incoerente. Il **modello del dominio** fissa i concetti del mondo reale che il sistema deve conoscere e come sono collegati. È la base per il database, ma ne è indipendente: non si parla ancora di tabelle.

## Classi, attributi e relazioni
Nel modello del dominio, UML usa il diagramma delle classi.

- Una **classe** rappresenta un concetto (*Alunno*, *Iscrizione*).
- Un **attributo** è una proprietà del concetto (nome, data di nascita).
- Un'**associazione** collega due classi; la **cardinalità** dice quante istanze partecipano: "1" esattamente una, "0..1" nessuna o una, "1..*" una o più, "0..*" zero o più.

## Esempio svolto: il dominio di Borgovalle
Partiamo dai sostantivi dei requisiti e dei casi d'uso: genitore, alunno, scuola, iscrizione, tariffa, pasto, pagamento. Poi poniamo la domanda per ciascuna coppia: "uno o molti?".

```
Genitore (nome, cognome, codice fiscale, email)
   1 ───── 0..*  Alunno (nome, cognome, data di nascita, classe)
Alunno
   * ───── 1     Scuola (nome, indirizzo)
Alunno
   1 ───── 0..*  Iscrizione (anno scolastico, stato, ISEE dichiarato)
Iscrizione
   * ───── 1     Tariffa (fascia, importo per pasto)
Iscrizione
   1 ───── 0..*  Pasto consumato (data)
Genitore
   1 ───── 0..*  Pagamento (data, importo, esito)
```

Alcune domande che il modello ha fatto nascere (da registrare come punti aperti):

- PA-003: un alunno può avere due genitori che pagano? La relazione Genitore–Alunno è "molti a molti"?
- PA-004: un pagamento si riferisce a un'iscrizione o a un credito generale del genitore?
- PA-005: lo stato dell'iscrizione ha quali valori? (bozza, in attesa di verifica, approvata, rifiutata, cessata)

> **Attenzione.** Non confondere modello del dominio e schema del database. Nel dominio *Genitore* e *Alunno* sono concetti con significato; nello schema fisico ci saranno tabelle di collegamento, chiavi, indici. Quando usi il linguaggio del database troppo presto, escludi dalla conversazione chi non lo conosce.

## Gli stati
Alcune classi hanno un ciclo di vita: l'iscrizione nasce in *bozza*, diventa *in attesa di verifica*, poi *approvata* o *rifiutata*, e infine *cessata*. Dare un nome agli stati e dire quali passaggi sono ammessi (e chi li può fare) elimina molte ambiguità. Nel livello medio impareremo il diagramma di stato.

## Il glossario
Il **glossario** elenca i termini del dominio con una definizione unica. Regola d'oro: **un solo termine per ogni concetto, un solo concetto per ogni termine**. Se l'ufficio dice "bambino" e il sistema "alunno" e il genitore "figlio", si sceglie un termine e gli altri si annotano come sinonimi da non usare.

| Termine | Definizione | Sinonimi non usati |
|---|---|---|
| Alunno | Minore iscritto a una scuola del Comune per cui si chiede il servizio mensa | Bambino, figlio |
| Iscrizione | Richiesta del genitore di fruire del servizio per un alunno e un anno scolastico | Domanda |
| Tariffa | Importo del singolo pasto, determinato dalla fascia ISEE | Retta |
| Pasto consumato | Pasto effettivamente fruito dall'alunno in una data | Presenza |

> **In pratica.** Il glossario è uno degli artefatti più sottovalutati e più utili. Quando due persone discutono animatamente e poi scoprono che usavano la stessa parola per due cose diverse, la causa è sempre un glossario assente.

## Riepilogo
- Il modello del dominio descrive concetti e relazioni, senza scegliere tabelle.
- Le cardinalità precisano quante istanze si associano; sono una fonte di domande utili.
- Gli stati e le loro transizioni vanno nominati.
- Il glossario fissa un termine per concetto e va rispettato in tutti i documenti.

## Domande di autoverifica
1. Qual è la differenza tra modello del dominio e schema del database?
2. Che cosa significa la cardinalità "0..*"?
3. Perché il glossario evita conflitti tra stakeholder?
4. Individua nel testo due punti aperti nati dal modello.

# 8. Il documento di analisi funzionale

## In questo capitolo
- Assembli i risultati in un documento di analisi con struttura standard.
- Colleghi requisiti, priorità, tracciabilità e collaudo.
- Conosci i primi riferimenti per i servizi della PA italiana.

## Perché ci interessa
Fin qui abbiamo prodotto pezzi: requisiti, processo, casi d'uso, storie, modello, glossario. Il **documento di analisi funzionale** li riunisce in un testo di riferimento, letto dagli sviluppatori, dai tester, dal committente. Nei progetti agili assume la forma più leggera di backlog e pagine di conoscenza, ma i contenuti sono gli stessi.

## La struttura
Una struttura di riferimento, che si adatta al progetto:

| Sezione | Contenuto |
|---|---|
| 1. Scopo e ambito | Perché il sistema, che cosa include e che cosa esclude |
| 2. Riferimenti e versioni | Documenti, norme, storia delle modifiche |
| 3. Glossario | Termini del dominio (capitolo 7) |
| 4. Attori e stakeholder | Ruoli e interessi |
| 5. Processi | Diagrammi BPMN "as is" e "to be" |
| 6. Requisiti funzionali | Elenco con ID, priorità, fonte, criterio di verifica |
| 7. Casi d'uso / storie | Dettaglio dei flussi |
| 8. Regole di business | Calcoli, controlli, condizioni |
| 9. Modello del dominio | Classi, relazioni, stati |
| 10. Requisiti non funzionali e vincoli | Prestazioni, sicurezza, accessibilità, ecc. |
| 11. Assunzioni e punti aperti | Registro (capitolo 3) |
| 12. Scenari di collaudo e criteri di accettazione | Come si verifica che è fatto |

## Ogni requisito: una scheda minima
Perché il documento sia utile, ogni requisito ha:

| Campo | Esempio |
|---|---|
| ID | RF-001 |
| Enunciato | Il sistema deve permettere al genitore autenticato di iscrivere un figlio al servizio mensa per un anno scolastico |
| Priorità (MoSCoW) | Must |
| Fonte | Intervista ufficio scuola del 12 novembre (data fittizia) |
| Criterio di verifica | Un genitore di prova completa l'iscrizione e la ritrova in elenco |
| Riferimenti | Caso d'uso "Iscrivere un figlio", RB-001, RB-002 |

La colonna **fonte** serve a sapere chi chiedere se qualcosa cambia; la colonna **riferimenti** crea la **tracciabilità**, cioè il legame fra obiettivo, requisito, caso d'uso, regola e test. Se un requisito non ha fonte, è un sospetto; se non ha criterio di verifica, non è un requisito.

## Le regole di business
Una **regola di business** è una condizione o un calcolo che discende da una norma o da una scelta dell'organizzazione. Vanno separate dai requisiti e numerate, perché cambiano spesso e vanno ritrovate con facilità:

- **RB-001 (tariffa)**: la tariffa del pasto dipende dalla fascia ISEE; senza ISEE si applica la fascia massima. *(Le fasce sono dati inventati: nella realtà le stabilisce il Comune.)*
- **RB-002 (unicità)**: per ogni alunno e anno scolastico può esistere una sola iscrizione non cessata.

## Collaudo di alto livello
Il documento comprende **scenari di collaudo** (test case di alto livello): descrivono in poche righe come si proverà che il requisito è soddisfatto. Esempio: "TC-001: un genitore autenticato con due figli iscrive il secondo; l'iscrizione appare in elenco; la tariffa corrisponde alla fascia dichiarata." I casi di test dettagliati, con dati e passi, sono compito del livello medio.

## Il contesto della Pubblica Amministrazione: i primi riferimenti
Chi lavora per un ente pubblico o per un fornitore della PA deve conoscere alcune regole e infrastrutture. In questo livello bastano le mappe; i dettagli sono nel livello medio e avanzato.

- Il **Codice dell'Amministrazione Digitale (CAD)**, D.Lgs. 82/2005, è la legge che disciplina l'amministrazione digitale.
- **SPID** e **CIE** sono i sistemi di identità digitale usati per accedere ai servizi online pubblici (art. 64 del CAD).
- **pagoPA** è la piattaforma nazionale per i pagamenti verso la PA (art. 5 del CAD).
- L'**app IO** è il canale con cui i cittadini ricevono messaggi e avvisi dagli enti; è collegata al punto di accesso telematico previsto dall'art. 64-bis del CAD.
- Il **GDPR** (Regolamento UE 2016/679) disciplina il trattamento dei dati personali, con attenzione particolare ai dati sulla salute e ai minori.
- L'**accessibilità** dei servizi pubblici online è regolata dalla legge 4/2004 e dalle linee guida dell'AgID.

> **Attenzione.** Questi riferimenti sono un elenco per orientarsi, non una consulenza giuridica. Prima di citare una norma in un documento di progetto, consulta il testo vigente e la versione aggiornata delle linee guida: le regole cambiano. Nel caso Borgovalle, i requisiti di identità, pagamento e privacy diventano punti da verificare con l'ente.

Nel caso Borgovalle, per esempio, i requisiti scritti riguardano l'autenticazione con SPID o CIE, il pagamento tramite pagoPA, la conferma per messaggio e il trattamento dei dati sulle allergie: ciascuno è un requisito o un vincolo con la sua fonte normativa da verificare.

## Controllo di qualità: una lista breve
Prima di consegnare un documento, verifica che:

1. ogni requisito abbia ID, priorità, fonte e criterio di verifica;
2. ogni termine usato sia nel glossario;
3. ogni caso d'uso abbia gli scenari alternativi;
4. nessuna parola vaga (veloce, facile, adeguato) sia rimasta senza soglia;
5. le assunzioni e i punti aperti siano visibili, con un responsabile;
6. il documento e i diagrammi non si contraddicano.

## Riepilogo
- Il documento di analisi riunisce scopo, glossario, processi, requisiti, casi d'uso, regole, dominio, vincoli, punti aperti e collaudo.
- Ogni requisito ha ID, priorità, fonte e criterio di verifica; la tracciabilità lega i pezzi tra loro.
- Le regole di business si separano dai requisiti e si numerano.
- Nella PA contano CAD, SPID/CIE, pagoPA, GDPR e accessibilità; i testi vigenti vanno sempre consultati.
- Una lista di controllo evita le mancanze più comuni.

## Domande di autoverifica
1. A che cosa serve la colonna "fonte" di un requisito?
2. Perché le regole di business si separano dai requisiti?
3. Che differenza c'è tra uno scenario di collaudo di alto livello e un caso di test dettagliato?
4. Per quale motivo, in un progetto per un Comune, un requisito normativo va registrato come "da verificare"?

# Glossario

**Analista funzionale**: chi traduce esigenze in specifiche di ciò che un sistema deve fare.

**As is / To be**: processo com'è oggi / come sarà dopo il cambiamento.

**Assunzione**: ipotesi ragionevole, dichiarata, in attesa di conferma.

**Attore**: ruolo esterno al sistema che interagisce con esso.

**Bisogno**: necessità reale di qualcuno, espressa senza indicare la soluzione.

**BPMN**: notazione standard per i processi (OMG; ISO/IEC 19510).

**Business analysis**: analisi di obiettivi, processi e valore di un'organizzazione.

**Caso d'uso**: interazione tra un attore e il sistema che porta a un risultato di valore.

**Cardinalità**: numero di istanze di una classe associate a un'istanza di un'altra.

**Criterio di accettazione**: condizione verificabile che dice quando una storia o un requisito è soddisfatto.

**Elicitazione**: attività per far emergere, capire e confermare i requisiti.

**Gateway**: elemento BPMN che rappresenta una decisione o un parallelismo.

**Given-When-Then**: formato per i criteri di accettazione (dato, quando, allora).

**Glossario**: elenco dei termini del dominio con definizione unica.

**INVEST**: criteri di qualità di una user story.

**MoSCoW**: classificazione delle priorità (Must, Should, Could, Won't).

**Modello del dominio**: descrizione dei concetti del mondo reale e delle loro relazioni.

**Punto aperto**: domanda senza risposta, assegnata a qualcuno.

**Regola di business**: condizione o calcolo derivato da una norma o da una scelta dell'organizzazione.

**Requisito**: condizione o capacità che il sistema deve soddisfare, verificabile.

**Requisito funzionale / non funzionale**: che cosa il sistema fa / quanto bene o a quali condizioni.

**Soluzione**: modo specifico di realizzare un requisito.

**Stakeholder**: persona o gruppo che influenza il progetto o ne è influenzato.

**Tracciabilità**: collegamento tra obiettivo, requisito, caso d'uso, regola e test.

**UML**: linguaggio grafico standard per modellare sistemi software.

**User story**: descrizione breve di una funzione dal punto di vista di chi la usa.

**Vincolo**: limite alle scelte (normativo, tecnico, economico, temporale).

# Soluzioni delle domande di autoverifica

## Capitolo 0
1. Nell'analisi.
2. Perché va corretto in tutte le attività successive (progetto, codice, test) e può aver già prodotto danni agli utenti.
3. A collegare una riga di una tabella a una riga di un'altra tabella.

## Capitolo 1
1. L'analisi funzionale dice *che cosa* il sistema deve fare; l'analisi tecnica dice *come* lo si realizza.
2. Perché il suo valore sta nel far capire e nel fissare per iscritto ciò che va realizzato, in modo che sviluppatori e tester lavorino sullo stesso significato.
3. Verifica che il sistema soddisfi ciò che è stato richiesto.

## Capitolo 2
1. Può essere un vincolo (se il committente ha già quel database) o una soluzione scelta troppo presto. Si chiede: "Perché PostgreSQL? È un'imposizione dell'ente o una preferenza?"
2. Non è misurabile: persone diverse la interpretano in modo diverso. Va sostituito con una soglia (per esempio un tempo di completamento con utenti campione).
3. Due requisiti: "Il sistema deve inviare una mail di conferma." e "Il sistema deve inviare un SMS di conferma."
4. A dichiarare ciò che resta fuori dalla consegna, evitando fraintendimenti, senza escludere che sia fatto in futuro.

## Capitolo 3
1. Perché ciò che le persone dicono di fare può differire da ciò che fanno; l'osservazione mostra pratiche tacite, eccezioni e strumenti non dichiarati.
2. Per esempio: "Come funziona il pagamento?"
3. L'assunzione è un'ipotesi che si adotta e si dichiara; il punto aperto è una domanda a cui qualcuno deve rispondere. In entrambi i casi si registra.
4. Per scoprire subito i fraintendimenti, quando correggerli costa poco.

## Capitolo 4
1. L'esclusivo sceglie un solo percorso in base a una condizione; il parallelo avvia tutti i percorsi insieme.
2. Chi esegue le attività (un ruolo o un'unità organizzativa).
3. Non è previsto che cosa succede se il genitore non paga il bollettino.
4. "Verificare modulo" (verbo + oggetto).

## Capitolo 5
1. Perché la stessa persona può avere ruoli diversi in momenti diversi, e ciò che conta è il ruolo.
2. Ciò che deve essere vero prima di iniziare (per esempio utente autenticato, iscrizioni aperte).
3. Per esempio: "Il pagamento è rifiutato dalla piattaforma: il sistema mostra l'esito, non registra il pagamento e propone di riprovare o scegliere un altro metodo."
4. Perché mostra il perimetro ma non i passi, le alternative e le regole, che stanno nel testo di ogni caso d'uso.

## Capitolo 6
1. "Come operatore dell'ufficio scuola, voglio approvare un'iscrizione, in modo da attivare il servizio per l'alunno."
2. "V" (Valuable): non porta valore a un utente, è un compito tecnico.
3. "Dato che l'alunno è già iscritto per l'anno, quando il genitore tenta di iscriverlo di nuovo, allora il sistema lo segnala e non crea una seconda iscrizione."
4. Quando servono scenari dettagliati e contrattualmente definiti, come in un capitolato, o quando il comportamento è complesso e ricco di alternative.

## Capitolo 7
1. Il modello del dominio descrive concetti e relazioni del mondo reale, senza scelte tecniche; lo schema del database è una realizzazione fisica (tabelle, chiavi, indici).
2. Zero o più istanze.
3. Fissa un significato unico per ogni termine, così le discussioni non nascono da parole usate in modi diversi.
4. Per esempio PA-003 (relazione genitore-alunno) e PA-004 (a che cosa si riferisce il pagamento).

## Capitolo 8
1. A sapere da chi proviene il requisito e a chi chiedere se cambia.
2. Perché cambiano più spesso, discendono da norme o scelte organizzative e vanno ritrovate e verificate facilmente.
3. Il primo descrive in poche righe che cosa si proverà; il secondo contiene dati, passi e risultati attesi dettagliati.
4. Perché le norme cambiano e la fonte non è stata consultata nel testo vigente: è un punto da verificare, non un fatto.

# Per approfondire

- IIBA, *A Guide to the Business Analysis Body of Knowledge (BABOK Guide)*, versione 3.
- ISO/IEC/IEEE 29148:2018, *Systems and software engineering – Life cycle processes – Requirements engineering*.
- Wiegers K., Beatty J., *Software Requirements*, 3ª ed., Microsoft Press, 2013.
- Cockburn A., *Writing Effective Use Cases*, Addison-Wesley, 2001.
- Cohn M., *User Stories Applied*, Addison-Wesley, 2004.
- OMG, specifiche *Business Process Model and Notation (BPMN)* 2.0 e *Unified Modeling Language (UML)* 2.5.1, disponibili sul sito dell'OMG (omg.org).
- Agenzia per l'Italia Digitale (AgID), linee guida e documentazione sui servizi digitali della PA (agid.gov.it); portale Developers Italia (developers.italia.it).
- Testo vigente del D.Lgs. 82/2005 (CAD), del Regolamento (UE) 2016/679 (GDPR) e della legge 4/2004, da consultare su Normattiva e su EUR-Lex.
