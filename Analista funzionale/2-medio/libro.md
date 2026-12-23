---
titolo: Analista funzionale
sottotitolo: Metodi e modelli per progetti di media complessità
livello: Livello medio
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo è il secondo livello del corso. Si rivolge a chi ha già completato il livello base o possiede le stesse competenze: sa distinguere bisogno, requisito e soluzione, scrivere requisiti verificabili, condurre un'intervista, leggere un diagramma BPMN semplice, scrivere casi d'uso e user story con criteri di accettazione, e costruire un modello del dominio con glossario.

## Che cosa saprai fare alla fine
Al termine del livello medio sarai in grado di:

1. confrontare cascata, agile e ibrido e motivare la scelta per un progetto dato;
2. pianificare un'elicitazione con più stakeholder e gestire requisiti in conflitto con una prioritizzazione motivata;
3. modellare processi con eccezioni e sottoprocessi in BPMN e il comportamento con diagrammi UML di attività, sequenza e stato;
4. formalizzare regole di business con tabelle decisionali e verificarne completezza e coerenza;
5. trasformare requisiti non funzionali generici in requisiti misurabili;
6. specificare a livello funzionale un'integrazione e una migrazione di dati;
7. mantenere la tracciabilità e valutare l'impatto di una modifica;
8. derivare casi di test dalla specifica e rivederla criticamente.

## Come è organizzato
Nove capitoli (dallo 0 all'8), ciascuno con obiettivi, situazione di partenza, spiegazione, esempi svolti, riepilogo e domande di autoverifica (soluzioni in fondo). Proseguiamo con il caso del Comune (fittizio) di Borgovalle e del suo servizio di mensa online, che ora si allarga: tariffe con regole più complesse, integrazione con la piattaforma dei pagamenti, importazione dei dati dal vecchio foglio di calcolo. Tutti i numeri, i nomi e le soglie sono inventati a scopo didattico.

## Quanto tempo serve
Circa una giornata (6-7 ore) con il docente; da soli, 10-12 ore con le autoverifiche. Il livello avanzato riprende da dove finisce questo.

> **In pratica.** In questo livello si passa dal «capire» al «fare con rigore». Dopo ogni capitolo prova a produrre lo stesso artefatto su un sistema reale che conosci: un processo, una tabella decisionale, una specifica di integrazione.

# 0. Ripasso del livello base

## In questo capitolo
- Richiami solo ciò che serve per il livello medio.

## Requisiti, bisogni, soluzioni
Un **bisogno** è ciò di cui qualcuno ha davvero necessità; un **requisito** è una condizione o capacità verificabile che il sistema deve soddisfare; una **soluzione** è un modo specifico di realizzarla. Un buon requisito è singolare, non ambiguo, verificabile e ha una fonte (norma ISO/IEC/IEEE 29148). Le priorità si esprimono con MoSCoW (Must, Should, Could, Won't this time).

## Le notazioni viste
- **BPMN**: eventi di inizio e fine, attività nominate verbo + oggetto, gateway esclusivi e paralleli, corsie.
- **Caso d'uso**: attore, obiettivo, precondizioni, scenario principale, alternative ed eccezioni, postcondizioni.
- **User story**: «Come… voglio… in modo da…», verificata con INVEST e completata con criteri Given-When-Then.
- **Modello del dominio**: classi, attributi, associazioni con cardinalità, stati; glossario con un solo termine per concetto.

## Il documento di analisi
Il documento riunisce scopo, glossario, attori, processi, requisiti (con ID, priorità, fonte, criterio di verifica), casi d'uso, regole di business, modello del dominio, requisiti non funzionali, assunzioni e punti aperti, scenari di collaudo. La **tracciabilità** lega obiettivo, requisito, caso d'uso, regola e test.

## Il caso Borgovalle: dove eravamo
Il Comune ha un processo «as is» in cui il genitore consegna un modulo e l'ufficio scuola inserisce i dati in un foglio di calcolo, calcola la tariffa a mano e consegna un bollettino. Il livello base ha prodotto il caso d'uso «Iscrivere un figlio», alcune storie, un modello del dominio (Genitore, Alunno, Scuola, Iscrizione, Tariffa, Pasto consumato, Pagamento) e un registro di punti aperti. In questo livello portiamo il caso a un livello di dettaglio sufficiente per realizzarlo.

## Domande di autoverifica
1. Che cosa distingue un requisito da una soluzione?
2. A che cosa serve la colonna «fonte» di un requisito?
3. Che differenza c'è tra un gateway esclusivo e uno parallelo?

# 1. Scegliere il metodo: cascata, agile, ibrido

## In questo capitolo
- Confronti i metodi di sviluppo dal punto di vista dell'analista.
- Scegli un metodo per un progetto dato e motivi la scelta.

## Perché ci interessa
Borgovalle ha un finanziamento con scadenza fissa e deve scegliere come far realizzare il servizio: con un capitolato di gara dettagliato o con un team che consegna a piccoli passi? La scelta cambia il lavoro dell'analista: quanto documento scrivere, quando, con quale granularità.

## I tre modelli
**Cascata (tradizionale, a fasi).** Le attività si susseguono: analisi, progetto, realizzazione, test, rilascio. Ogni fase termina con documenti approvati. Pro: pianificazione e costi prevedibili, contratti chiari. Contro: gli errori di analisi emergono tardi; il cambiamento è costoso.

**Agile.** Si lavora in cicli brevi (iterazioni, sprint) producendo ogni volta un incremento funzionante. Le idee fondanti sono nel *Manifesto per lo sviluppo agile del software* (2001): tra l'altro, valore alle persone e alle interazioni, al software funzionante, alla collaborazione con il cliente, alla risposta al cambiamento. Il framework più diffuso è **Scrum**, descritto nella *Scrum Guide* (Schwaber e Sutherland): ruoli (Product Owner, Scrum Master, Sviluppatori), eventi (sprint, pianificazione, riunione giornaliera, revisione, retrospettiva) e artefatti (backlog di prodotto, backlog dello sprint, incremento). Un'alternativa è **Kanban**: flusso continuo con limite di lavori in corso.

**Ibrido.** Combina un inquadramento stabile (obiettivi, perimetro, vincoli, architettura di massima, contratto) con un dettaglio che si definisce per iterazioni. È di fatto la scelta più frequente in progetti con vincoli contrattuali e requisiti in parte incerti.

## Che cosa cambia per l'analista

| Aspetto | Cascata | Agile | Ibrido |
|---|---|---|---|
| Documento principale | Analisi funzionale completa e approvata | Backlog, storie, pagine di conoscenza | Quadro d'insieme + backlog di dettaglio |
| Quando si dettaglia | Prima dello sviluppo | Poco prima della realizzazione (refinement) | Il quadro prima, il dettaglio per iterazione |
| Gestione del cambiamento | Richiesta di modifica formale | Il backlog si riordina a ogni ciclo | Modifiche al quadro formali; al dettaglio fluide |
| Ruolo dell'analista | Autore della specifica | Supporta il Product Owner, prepara e chiarisce le storie | Cura il quadro e il backlog |
| Collaudo | Alla fine, sulla specifica | A ogni ciclo, sui criteri di accettazione | A ogni ciclo e a un collaudo finale |

> **Attenzione.** «Agile» non significa «senza analisi»: significa analisi continua, distribuita nel tempo e in piccole dosi. Un backlog di storie scritte male è un'analisi mancata, solo più veloce.

## Come scegliere
Nessun metodo è migliore in assoluto. Alcune domande guida:

1. **Stabilità dei requisiti**: sono noti e stabili (favorisce la cascata) o incerti e in evoluzione (favorisce l'agile)?
2. **Contratto e vincoli normativi**: c'è un capitolato a prezzo e perimetro fissi, o un obbligo di documentazione? (spinge verso quadro formale)
3. **Rischio**: un errore ha conseguenze gravi (sicurezza, salute, denaro)? Servono più controlli formali.
4. **Disponibilità degli stakeholder**: possono partecipare con frequenza? Senza di loro l'agile perde efficacia.
5. **Dimensione e distribuzione del team**: team piccolo e vicino favorisce l'informalità.
6. **Possibilità di consegne parziali**: il valore può arrivare a pezzi?

## Esempio svolto: Borgovalle
Fatti: finanziamento con scadenza fissa (vincolo), requisiti in parte noti (calcolo tariffe, pagamenti) e in parte da scoprire (esperienza d'uso dei genitori), utenti disponibili per workshop, obbligo di acquisire il servizio con una procedura di gara (vincolo contrattuale), rischio medio (dati di minori, pagamenti).

Valutazione: il perimetro e i vincoli sono stabili → quadro formale; l'usabilità è incerta → prototipi e iterazioni; consegne parziali possibili (iscrizione prima, pagamento poi). **Scelta: ibrido.** Nella pratica: un documento di analisi di quadro (obiettivi, processi, regole di business, modello del dominio, requisiti non funzionali, integrazioni) approvato a inizio progetto; poi un backlog di storie rifinito iterazione per iterazione, con criteri di accettazione collegati ai requisiti del quadro.

> **Approfondimento.** Esistono approcci di scala per più team agili (per esempio SAFe, LeSS), non trattati qui. Nel livello avanzato vedremo come l'analista può adattare il proprio metodo al contesto.

## Riepilogo
- Cascata: fasi con documenti approvati; agile: cicli brevi con incrementi; ibrido: quadro stabile e dettaglio iterativo.
- L'analisi non scompare in agile: si distribuisce.
- La scelta dipende da stabilità dei requisiti, contratto, rischio, stakeholder, dimensione e consegne parziali.
- Il metodo scelto va motivato per iscritto.

## Domande di autoverifica
1. Perché un capitolato a perimetro fisso spinge verso un quadro formale?
2. Quando il backlog agile si dettaglia?
3. In quale caso l'ibrido è più adatto della cascata pura?
4. Quali sono due rischi di un'analisi «agile» fatta male?

# 2. Elicitazione avanzata e gestione degli stakeholder

## In questo capitolo
- Pianifichi un'elicitazione con più stakeholder.
- Usi workshop, prototipi e story mapping.
- Gestisci conflitti e prioritizzi con criteri espliciti.

## Perché ci interessa
Con un solo intervistato basta una buona conversazione. Con dieci stakeholder (genitori, ufficio scuola, ragioneria, scuola, ditta di ristorazione, privacy) emergono interessi diversi e spesso opposti: l'ufficio scuola vuole il controllo di ogni iscrizione, i genitori vogliono la massima semplicità, la ragioneria vuole incassi tracciabili. L'analista deve far convergere.

## Analizzare gli stakeholder
Un primo strumento è la **griglia potere-interesse**: ogni stakeholder si colloca secondo il potere di influenzare il progetto e l'interesse per il suo esito.

| | Interesse basso | Interesse alto |
|---|---|---|
| Potere alto | Tenere soddisfatti (per esempio il segretario comunale) | Coinvolgere strettamente (dirigente scolastica, ufficio scuola) |
| Potere basso | Monitorare | Tenere informati e ascoltare (genitori, ditta di ristorazione) |

Attenzione: potere basso non significa irrilevante. I genitori hanno poco potere formale ma sono gli utenti: se non usano il servizio, il progetto fallisce. Per loro servono tecniche che li raggiungano: osservazione, questionari, prove con prototipi.

## Il workshop
Un **workshop** riunisce più stakeholder per far emergere e decidere insieme. Perché funzioni:

1. **Obiettivo chiaro** e dichiarato (esempio: «Concordare il flusso di iscrizione e le eccezioni»).
2. **Partecipanti giusti**: chi decide e chi conosce; 6-10 persone.
3. **Agenda a tempo** con attività visive (processo su un muro, post-it, bozza di schermate).
4. **Facilitatore**: guida senza imporre, dà la parola a tutti, riporta al tema, registra decisioni e punti aperti.
5. **Esito scritto** subito: decisioni, punti aperti con responsabile e data.

> **Attenzione.** Un workshop dominato dalla persona con più potere produce il suo punto di vista, non quello dell'organizzazione. Il facilitatore deve proteggere le voci deboli (per esempio con un giro di tavolo o con un momento di scrittura individuale prima della discussione).

## Prototipi
Un **prototipo** è una rappresentazione di una parte del sistema, usata per far reagire gli utenti prima di costruirlo. Può essere a bassa fedeltà (schizzi su carta, schermate disegnate a mano) o ad alta fedeltà (schermate cliccabili realistiche). Regola pratica: più si è all'inizio e più il dubbio riguarda *che cosa* serve, più il prototipo deve essere povero, per far discutere di funzioni e non di colori.

> **In pratica.** Mostra il prototipo a persone vere con un compito vero («iscrivi questo bambino») e osserva senza aiutare. Dove esitano è dove manca un requisito o un controllo.

## Story mapping
La **user story map** (Jeff Patton) organizza le storie secondo il percorso dell'utente. In orizzontale, in ordine di tempo, le grandi attività (la «spina dorsale»); sotto ciascuna, i passi e le storie, con le più importanti in alto. Tagliando orizzontalmente la mappa si ottengono le **release**: la prima contiene il percorso minimo completo.

Per Borgovalle:

```
Attività:    Iscriversi        Pagare            Seguire i pasti        Gestire (ufficio)
Passi:       Accedere          Vedere importo    Vedere saldo           Approvare iscrizioni
             Inserire figlio   Pagare online     Vedere pasti           Gestire tariffe
             Dichiarare ISEE   Ricevere ricevuta Segnalare assenza      Esportare elenco pasti
  ----- Release 1 (percorso minimo): accedere, inserire figlio, dichiarare ISEE, pagare, approvare
  ----- Release 2: saldo, pasti consumati, assenze, esportazione elenco
```

La mappa evita un backlog piatto, in cui storie utili ma non indispensabili si mescolano a quelle fondamentali, e rende visibile il «minimo completo».

## Prioritizzare e gestire i conflitti
Quando due stakeholder vogliono cose incompatibili, non si sceglie «il più forte»: si porta il conflitto su criteri espliciti.

- **MoSCoW** (già visto) per dividere ciò che è indispensabile.
- **Valore contro sforzo**: si stima valore per l'organizzazione e costo per ogni requisito, e si danno la precedenza ai requisiti di alto valore e basso costo.
- **Modello di Kano**: distingue caratteristiche *di base* (attese: la loro assenza scontenta, la presenza non entusiasma), *prestazionali* (più è meglio, più soddisfa) e *attrattive* (non attese, deliziano). Aiuta a non investire sulle attrattive prima di avere le basi.

> **Esempio.** Conflitto: la ragioneria vuole il pagamento sempre anticipato; i genitori vogliono pagare dopo aver consumato i pasti. L'analista non decide: espone i vincoli (norme contabili da verificare con la ragioneria), propone alternative (credito anticipato con soglia minima, pagamento posticipato mensile), ne mostra costi e rischi (insoluti), e porta la scelta a chi ha l'autorità. La decisione e chi l'ha presa si scrivono nel documento.

## Dalle storie al backlog
Nei metodi agili le storie confluiscono in un **backlog**, ordinato per priorità. Il **refinement** è l'attività di dettagliare le prime storie del backlog prima dello sprint. Una storia è **pronta** (*definition of ready*) quando è chiara, piccola, con criteri di accettazione e dipendenze note; è **finita** (*definition of done*) quando soddisfa i criteri e le condizioni di qualità concordate dal team (test, revisione, documentazione).

## Riepilogo
- La griglia potere-interesse guida come coinvolgere ciascuno stakeholder.
- Un workshop richiede obiettivo, partecipanti, agenda, facilitatore, esito scritto.
- I prototipi poveri fanno discutere di funzioni; si provano con compiti reali.
- La story map mostra il percorso dell'utente e definisce le release.
- I conflitti si portano su criteri espliciti (MoSCoW, valore/sforzo, Kano) e la decisione si registra.

## Domande di autoverifica
1. Perché un utente con potere basso può essere decisivo per il successo?
2. Che cosa fa il facilitatore di un workshop?
3. Quando conviene un prototipo a bassa fedeltà?
4. Che cosa distingue una caratteristica «di base» da una «attrattiva» nel modello di Kano?
5. In che cosa una story map è diversa da un backlog piatto?

# 3. Modellare il comportamento: BPMN completo e UML

## In questo capitolo
- Modelli processi con eventi, messaggi, eccezioni e sottoprocessi in BPMN.
- Usi diagrammi UML di attività, sequenza e stato.
- Scegli la notazione adatta alla domanda.

## Perché ci interessa
Il livello base ha mostrato il percorso «felice» e qualche alternativa. Ma un sistema reale fa i conti con scadenze, errori, comunicazioni tra organizzazioni e stati che cambiano nel tempo. Servono modelli più espressivi, e va scelto lo strumento giusto per ogni domanda.

## Quale diagramma per quale domanda

| Domanda | Strumento |
|---|---|
| Come lavora l'organizzazione, chi fa che cosa, in quale ordine? | BPMN (processo) |
| Come si compone un'attività complessa, con rami e sincronizzazioni? | UML diagramma di attività |
| Come si scambiano messaggi nel tempo utente, sistema e sistemi esterni? | UML diagramma di sequenza |
| Quali stati assume un oggetto e che cosa fa cambiare stato? | UML diagramma di stato |
| Quali concetti e relazioni? | Modello del dominio (classi) |

## BPMN oltre le basi
**Eventi intermedi e di confine.** Un evento intermedio avviene a metà processo (per esempio «attendere la conferma di pagamento»). Un **evento di confine** è agganciato a un'attività e la interrompe o la affianca quando accade: tipicamente un **timer** («dopo 7 giorni senza pagamento…») o un **errore**.

**Messaggi e pool.** Quando due organizzazioni collaborano (Comune e piattaforma di pagamento), ciascuna è un **pool** e le comunicazioni sono **flussi di messaggio** (linee tratteggiate) tra pool, mentre i flussi di sequenza restano dentro il pool.

**Sottoprocessi.** Un sottoprocesso raggruppa un blocco di attività in un'unica attività «espandibile». Serve a mantenere leggibile il diagramma: un diagramma di alto livello con i blocchi principali, e un diagramma di dettaglio per ciascun blocco.

**Eccezioni.** Un buon diagramma prevede i percorsi di errore: l'analista deve chiedersi per ogni attività «che cosa succede se non riesce? se non si completa in tempo? se il dato manca?».

### Esempio svolto: l'iscrizione «to be»
Disegniamo il processo futuro con tre pool: *Genitore*, *Sistema mensa online*, *Piattaforma pagamenti*, più la corsia *Ufficio scuola* nel sistema.

```
Pool Genitore
  (Inizio: apertura iscrizioni) → [Compilare iscrizione online]  ═msg═▶ Sistema
Pool Sistema (corsie: Automatica, Ufficio scuola)
  Automatica: [Validare dati] → <X Dati validi?>
       no → [Segnalare errori al genitore]  (torna a Compilare iscrizione)
       sì → [Calcolare tariffa] → [Registrare iscrizione "in attesa"]
  Ufficio scuola: [Verificare iscrizione] → <X Approvata?>
       no → [Comunicare rifiuto con motivo] → (Fine: rifiutata)
       sì → [Attivare iscrizione] → ═msg═▶ Genitore: conferma
  Sottoprocesso [Gestire pagamento] (dettagliato a parte)
     evento di confine timer su [Attendere pagamento]: dopo 15 giorni → [Inviare sollecito]
     evento di confine timer: dopo 30 giorni → [Sospendere servizio] → (Fine: sospesa)
```

Che cosa è cambiato rispetto all'«as is»: ora ci sono i percorsi per errori di validazione, il rifiuto con motivo, e il caso del mancato pagamento (che al livello base era la lacuna PA-002). I termini 15 e 30 giorni sono dati inventati, da concordare con l'ente (PA-006).

> **Attenzione.** I diagrammi crescono in fretta. Se un diagramma ha più di una dozzina di attività, spostane il dettaglio in sottoprocessi. Un diagramma che non entra su una pagina non viene letto da nessuno.

## UML: diagramma di attività
Il **diagramma di attività** descrive il flusso di azioni di un'operazione, con decisioni (rombi), biforcazioni e unioni per attività parallele, e partizioni (corsie) per i responsabili. Rispetto al BPMN si usa più spesso per descrivere il flusso interno di una funzione del sistema (come si comporta il sistema) che l'organizzazione che lo circonda. Nei requisiti serve per un algoritmo funzionale non banale, per esempio «Chiusura mensile dei pasti».

## UML: diagramma di sequenza
Il **diagramma di sequenza** mostra come attori e sistemi si scambiano messaggi nel tempo. Le **linee di vita** scendono dall'alto verso il basso; le frecce sono messaggi (sincroni, asincroni, risposte). I **frammenti** (`alt` per alternative, `opt` per opzionali, `loop` per ripetizioni) rappresentano scelte e cicli.

Esempio: il pagamento di un importo.

```
Genitore            Mensa online            Piattaforma pagamenti
   │ chiede di pagare   │                          │
   │──────────────────▶│                          │
   │                    │ crea posizione di debito │
   │                    │─────────────────────────▶│
   │                    │◀─────────── riferimento ─│
   │◀── pagina di pagamento ─│                     │
   │ paga               │                          │
   │──────────────────────────────────────────────▶│
   │                    │◀── esito del pagamento ──│
   │  alt [esito positivo]                         │
   │                    │ registra pagamento, aggiorna saldo
   │◀── conferma e ricevuta ─│                     │
   │  [esito negativo]  │ nessuna registrazione    │
   │◀── avviso: pagamento non riuscito ─│          │
```

Il diagramma risponde a domande che il testo nasconde: chi chiama chi, che cosa succede se l'esito arriva in ritardo o non arriva (nuovo punto aperto PA-007: come si gestisce un esito mancante?), quali dati si scambiano i sistemi. Le notazioni precise dei messaggi dipendono dalle specifiche tecniche della piattaforma, da verificare nella documentazione ufficiale.

## UML: diagramma di stato
Il **diagramma di stato** (o macchina a stati) descrive gli stati di un oggetto e le **transizioni** tra stati, ciascuna scatenata da un evento, con eventuale **condizione di guardia** e **azione**. Notazione abituale: *evento [guardia] / azione*.

Stati dell'iscrizione:

| Da | Evento [guardia] | A | Azione |
|---|---|---|---|
| (inizio) | invia iscrizione [dati validi] | In attesa di verifica | calcola tariffa, avvisa ufficio |
| In attesa di verifica | approva [operatore autorizzato] | Attiva | invia conferma |
| In attesa di verifica | rifiuta [motivo indicato] | Rifiutata | comunica motivo |
| Attiva | pagamento scaduto da 30 giorni | Sospesa | avvisa genitore |
| Sospesa | pagamento ricevuto | Attiva | riattiva servizio |
| Attiva o Sospesa | fine anno scolastico | Cessata | archivia |

Il diagramma (o la tabella) mostra subito ciò che manca: ci sono transizioni che nessuno ha previsto? (per esempio da «Rifiutata» a «Attiva» dopo un ricorso). Si controlla che da ogni stato non finale parta almeno una transizione, e che nessuna transizione sia ambigua (due transizioni con lo stesso evento e guardie sovrapposte).

## Riepilogo
- Il modello giusto dipende dalla domanda: processo, attività, scambio di messaggi, stati, concetti.
- BPMN completo aggiunge eventi (intermedi, di confine, timer, errore), messaggi tra pool e sottoprocessi.
- Il diagramma di attività descrive il flusso interno di una funzione; quello di sequenza i messaggi nel tempo; quello di stato il ciclo di vita di un oggetto.
- Ogni modello fa emergere punti aperti: segnarli.

## Domande di autoverifica
1. Quale diagramma useresti per capire che cosa succede se la piattaforma non invia l'esito del pagamento?
2. A che cosa serve un evento di confine di tipo timer?
3. Come controlli che una macchina a stati non abbia transizioni mancanti?
4. Perché dividere un diagramma BPMN grande in sottoprocessi?

# 4. Regole di business e tabelle decisionali

## In questo capitolo
- Distingui requisiti e regole di business.
- Formalizzi una regola con una tabella decisionale.
- Controlli completezza e coerenza.

## Perché ci interessa
Il calcolo della tariffa è la regola più importante del caso Borgovalle: se è sbagliata, si addebita il pagamento errato a centinaia di famiglie. Le regole di questo tipo sono spesso scritte in prosa («dipende dall'ISEE, con sconti per i fratelli…») e contengono ambiguità. Una tabella le rende esatte e controllabili.

## Requisito o regola?
Un **requisito** dice che il sistema deve fare qualcosa («calcolare la tariffa»). Una **regola di business** dice come: la condizione e il risultato («se ISEE tra 6.000 e 12.000 euro, tariffa 2,00»). Le regole:

- derivano da norme, regolamenti o decisioni dell'organizzazione;
- cambiano più spesso dei requisiti;
- vanno numerate (RB-xxx), con fonte e data di decorrenza.

Una buona prassi è separare la regola dal requisito che la usa: il requisito rimane stabile, la regola è aggiornabile senza riscrivere tutto.

## La tabella decisionale
Una **tabella decisionale** elenca, per ogni combinazione di condizioni, il risultato. È standardizzata dalla notazione **DMN** (Decision Model and Notation) dell'OMG. Una tabella ha colonne di *condizioni* (ingressi), colonne di *risultati* (uscite) e una **politica di applicazione** (*hit policy*), che dice che cosa fare se più righe sono vere. La più comune è la «unica» (U): per ogni combinazione di ingressi deve essere vera al più una riga.

### Esempio svolto: la tariffa del pasto
Testo originale (come lo scrive l'ufficio scuola): «Fino a 6.000 euro di ISEE il pasto costa 0,50 euro, da 6.000 a 12.000 costa 2,00, da 12.000 a 20.000 costa 3,50, oltre 20.000 o senza ISEE 5,00. Il secondo figlio paga il 25% in meno.»

Primo controllo: il testo ha ambiguità. «Da 6.000 a 12.000» include 6.000? E 12.000? Con 6.000 esatto, due fasce potrebbero applicarsi. Chiediamo e fissiamo la convenzione (assunzione A-002, da confermare): la soglia superiore è inclusa nella fascia inferiore.

| Regola | ISEE dichiarato | Importo (€ per pasto) |
|---|---|---|
| 1 | ≤ 6.000 | 0,50 |
| 2 | > 6.000 e ≤ 12.000 | 2,00 |
| 3 | > 12.000 e ≤ 20.000 | 3,50 |
| 4 | > 20.000 oppure non dichiarato | 5,00 |

Politica: Unica. Poi una seconda tabella per lo sconto:

| Regola | Posizione del figlio | Sconto |
|---|---|---|
| 1 | Primo | 0% |
| 2 | Secondo | 25% |
| 3 | Terzo o successivo | **da definire (PA-008)** |

La seconda tabella mostra il valore di scriverle: il testo non diceva nulla del terzo figlio. La tabella lo rende evidente e lo trasforma in un punto aperto.

### Verificare completezza e coerenza
- **Completezza**: ogni combinazione possibile di ingressi ha una riga. I «buchi» sono situazioni non previste. Controllo semplice: per le fasce, le righe coprono tutti i valori da 0 a infinito, più il caso «non dichiarato»? Sì. Per lo sconto: il terzo figlio non è coperto.
- **Coerenza**: nessuna combinazione ha due righe in conflitto. Con soglie incluse in modo uniforme, 6.000 è coperto solo dalla riga 1.
- **Valori limite**: si controlla sempre il comportamento sulle soglie (5.999, 6.000, 6.001), perché è lì che nascono i difetti.

### Calcoli di esempio
Con ISEE di 12.000 euro (fascia 2, 2,00 euro) il primo figlio paga 2,00 euro per pasto. Con ISEE di 15.000 euro (fascia 3, 3,50 euro) il secondo figlio paga 3,50 × 0,75 = 2,625 euro: va deciso come arrotondare. Se si arrotonda l'importo per pasto al centesimo (2,63) e il figlio consuma 18 pasti, il totale è 18 × 2,63 = 47,34 euro; se invece si arrotonda solo il totale (18 × 2,625 = 47,25) il risultato è 47,25 euro. La differenza è di 9 centesimi per bambino: banale per una famiglia, rilevante per la ragioneria che deve far quadrare i conti. **Arrotondamento** (quando e come) è una regola da specificare (RB-003, punto aperto PA-009: ragioneria).

> **Attenzione.** I calcoli monetari vanno sempre specificati con precisione: quando si arrotonda, con quale regola (per esempio «al centesimo, per eccesso da 5 in su») e su quale valore. Non lasciarlo allo sviluppatore.

## Dove mettere le regole
Nel documento di analisi le regole stanno in una sezione dedicata, numerate e collegate ai requisiti che le usano. Nelle storie, il criterio di accettazione le richiama («secondo RB-001»). Un registro delle regole, con data di decorrenza, evita che dopo un anno nessuno sappia quale tariffa valeva quando.

## Riepilogo
- Il requisito dice che cosa; la regola di business dice come e con quali condizioni; le regole si numerano e si separano.
- Una tabella decisionale rende esatta una regola in prosa e ne fa emergere lacune.
- Si verificano completezza, coerenza e valori limite; la politica di applicazione dice che cosa succede con più righe vere.
- Arrotondamenti e soglie vanno specificati.

## Domande di autoverifica
1. Perché separare la regola dal requisito che la usa?
2. Trova le due ambiguità del testo originale sulle tariffe.
3. Che cosa significa «politica unica» (U) in una tabella decisionale?
4. Calcola il totale per un secondo figlio con ISEE di 8.000 euro, 10 pasti, arrotondando l'importo per pasto al centesimo (usa le tabelle di questo capitolo).

# 5. Requisiti non funzionali misurabili

## In questo capitolo
- Usi un modello di qualità per trovare i requisiti non funzionali.
- Scrivi requisiti non funzionali misurabili con metodo di verifica.
- Specifichi ruoli e permessi, audit e gestione degli errori.

## Perché ci interessa
Un servizio che funziona ma è lento nel giorno di apertura delle iscrizioni, o che mostra i dati di un bambino a un altro genitore, è fallito, anche se tutte le funzioni sono presenti. I requisiti non funzionali (RNF) sono la parte dell'analisi più spesso dimenticata e più costosa da rimediare dopo.

## Un modello di qualità come lista di controllo
Per non dimenticare nulla si usa un modello di qualità del software. Il più noto è la famiglia **ISO/IEC 25010**, che nell'edizione del 2023 organizza la qualità del prodotto in nove caratteristiche (nomi tradotti in italiano da noi; rispetto all'edizione 2011 la «usabilità» diventa «capacità di interazione» e la «portabilità» diventa «flessibilità», ed è aggiunta la «sicurezza funzionale», in inglese *safety*; il modello della «qualità in uso» è stato spostato in un'altra norma, la ISO/IEC 25019):

| Caratteristica | Che cosa chiede al sistema |
|---|---|
| Adeguatezza funzionale | Che le funzioni siano complete, corrette, appropriate |
| Efficienza prestazionale | Tempi di risposta, uso di risorse, capacità |
| Compatibilità | Convivere e scambiare dati con altri sistemi |
| Capacità di interazione (usabilità) | Facilità d'uso, accessibilità, protezione dagli errori dell'utente |
| Affidabilità | Disponibilità, tolleranza ai guasti, recuperabilità |
| Sicurezza | Riservatezza, integrità, tracciabilità delle azioni |
| Manutenibilità | Modificabilità, testabilità |
| Flessibilità (portabilità) | Adattabilità, installabilità |
| Sicurezza funzionale (safety) | Assenza di danni a persone e cose (poco rilevante per Borgovalle) |

La tabella non è un elenco da copiare: è una lista di domande da porre agli stakeholder per ciascuna caratteristica.

## Rendere misurabile un requisito
Un RNF misurabile ha tre elementi: **che cosa si misura** (scala), **come si misura** (metodo) e **soglia** da raggiungere. Un modello molto usato è quello di Tom Gilb (Planguage), che separa scala, misura e obiettivi. Una forma semplice:

| Elemento | Esempio (efficienza prestazionale) |
|---|---|
| Scala | Tempo di risposta alla richiesta «Conferma iscrizione» |
| Condizioni | Fino a 500 utenti connessi, in orario di apertura iscrizioni |
| Soglia | 95° percentile ≤ 3 secondi; massimo 8 secondi |
| Metodo di verifica | Test di carico con 500 utenti simulati |
| Priorità | Must |

Il **95° percentile** significa che il 95% delle richieste è più veloce della soglia; si preferisce alla media perché la media nasconde i casi lenti.

### Esempi (numeri inventati, da concordare)
- **Disponibilità**: «Il servizio deve essere disponibile il 99,5% del tempo, misurato su base mensile, escluse le manutenzioni programmate comunicate con 5 giorni di anticipo.» Il 99,5% su un mese di 30 giorni (720 ore) tollera 0,5% × 720 = 3,6 ore di fermo: va dichiarato, e verificato che sia accettabile nei giorni critici.
- **Recuperabilità**: «In caso di guasto, il servizio deve essere ripristinato entro 4 ore (RTO) e la perdita di dati non deve superare 1 ora (RPO).» RTO e RPO sono due misure classiche: tempo di ripristino e perdita massima di dati.
- **Usabilità**: «Almeno 4 genitori su 5 devono completare l'iscrizione senza assistenza, al primo tentativo, in meno di 10 minuti» (prova con prototipo).
- **Accessibilità**: il servizio deve essere accessibile secondo i requisiti applicabili ai servizi pubblici (norma europea EN 301 549 e linee guida AgID; versioni e livelli da verificare, vedi capitolo 8). Verifica: audit di accessibilità e prove con tecnologie assistive.

## Ruoli e permessi
Chi può fare che cosa è un requisito, e va specificato con una **matrice ruoli-funzioni**.

| Funzione | Genitore | Operatore ufficio | Responsabile ufficio | Ditta ristorazione | Amministratore |
|---|---|---|---|---|---|
| Iscrivere figlio proprio | Sì | No | No | No | No |
| Vedere iscrizioni del proprio figlio | Sì | Sì (tutte) | Sì (tutte) | No | No |
| Approvare iscrizione | No | Sì | Sì | No | No |
| Modificare tariffe | No | No | Sì | No | No |
| Scaricare elenco pasti | No | Sì | Sì | Sì | No |
| Gestire utenti e configurazione | No | No | No | No | Sì |

La matrice fa emergere domande: un operatore può approvare l'iscrizione di un figlio con cui ha una parentela? Può un amministratore vedere dati personali? È il principio del **minimo privilegio**: ogni ruolo vede e fa solo ciò che gli serve.

## Audit
L'**audit** (registro delle operazioni) risponde a «chi ha fatto che cosa e quando». Va specificato: quali azioni si registrano (accessi, approvazioni, modifiche di tariffe, consultazioni di dati sensibili), con quali dati (utente, data e ora, azione, oggetto, esito), per quanto tempo si conservano (da definire con il responsabile privacy), chi può consultarli.

## Gestione degli errori
Un sistema ben specificato descrive ciò che accade quando qualcosa non va. Conviene distinguere:

| Tipo di errore | Esempio | Comportamento atteso |
|---|---|---|
| Di validazione | Codice fiscale non valido | Messaggio che indica il campo e come correggerlo; i dati già inseriti restano |
| Di regola di business | Alunno già iscritto per l'anno | Messaggio con motivo; nessun duplicato |
| Di sistema | Piattaforma pagamenti non raggiungibile | Messaggio comprensibile; nessun addebito; l'operazione si può riprendere |
| Di sicurezza | Accesso a dati altrui | Accesso negato; evento registrato nell'audit |

I messaggi si specificano (testo, tono, azione suggerita) e non si lasciano scrivere al caso.

> **In pratica.** Un trucco per scoprire gli RNF mancanti: per ogni funzione chiedi «quante volte al giorno? con quanti utenti insieme? che cosa succede se si ferma per un'ora? chi non deve poterla usare?».

## Riepilogo
- Un modello di qualità (ISO/IEC 25010) è una lista di domande per non dimenticare gli RNF.
- Un RNF misurabile ha scala, condizioni, soglia e metodo di verifica; si usano percentili, non solo medie.
- Ruoli e permessi si specificano con una matrice, secondo il minimo privilegio.
- L'audit registra chi fa che cosa; gli errori si distinguono per tipo e si specificano.

## Domande di autoverifica
1. Perché si usa il 95° percentile invece della media?
2. Quante ore di fermo al mese tollera una disponibilità del 99,9% (mese di 30 giorni)?
3. Che differenza c'è tra RTO e RPO?
4. Scrivi un RNF misurabile per la sicurezza dell'accesso ai dati di un alunno.

# 6. Interfacce, integrazioni e migrazione dei dati

## In questo capitolo
- Specifichi a livello funzionale un'integrazione (API, file, flusso batch).
- Costruisci una mappatura dei dati.
- Pianifichi una migrazione con verifica.

## Perché ci interessa
Quasi nessun sistema vive da solo. Il servizio di Borgovalle deve parlare con la piattaforma dei pagamenti, fornire l'elenco giornaliero dei pasti alla ditta di ristorazione e importare i dati storici dal vecchio foglio di calcolo. Questi punti di contatto sono fra le principali fonti di errore: se non sono specificati con precisione, ciascuna parte li interpreta a modo suo.

## Che cosa specifica l'analista funzionale
L'analista non progetta l'API, ma specifica *che cosa* le due parti si scambiano e *quando*, con regole e casi d'errore. Il dettaglio tecnico (protocolli, formati) lo fissa il progetto tecnico, spesso sulla base della documentazione del sistema esterno.

Per ogni integrazione conviene documentare:

| Aspetto | Domanda |
|---|---|
| Scopo e direzione | Chi manda che cosa a chi, e per quale processo? |
| Modalità | In tempo reale (API), a lotti (file), a eventi (notifiche)? |
| Frequenza e volumi | Quante volte, quanti dati? |
| Contenuto | Quali dati, con quale significato (mappatura)? |
| Regole | Che cosa si valida, chi è la fonte di verità per ciascun dato? |
| Errori | Che cosa succede se l'altra parte non risponde, risponde male, risponde in ritardo? |
| Sicurezza | Chi può chiamare, con quale autenticazione, che dati sono protetti? |
| Responsabilità | Chi gestisce l'integrazione e chi si contatta in caso di problema? |

## Le API a livello funzionale
Un'**API** (Application Programming Interface) è l'interfaccia con cui un sistema offre funzioni a un altro. Molte sono di tipo **REST**: risorse identificate da indirizzi, su cui si eseguono operazioni (lettura, creazione, modifica, cancellazione). Una specifica funzionale elenca per ogni operazione: scopo, dati in ingresso (obbligatori e facoltativi), dati in uscita, regole, esiti possibili (successo, errori di validazione, non autorizzato, non trovato, errore del servizio). Il formato di riferimento per descriverle è **OpenAPI**: un file che elenca risorse, operazioni e strutture dati e che gli sviluppatori e i tester usano direttamente.

Una scheda funzionale per l'operazione «Elenco pasti del giorno»:

| Campo | Contenuto |
|---|---|
| Scopo | La ditta ottiene l'elenco dei pasti da preparare per una data |
| Ingressi | Data (obbligatoria, non nel passato per più di 1 giorno), scuola (facoltativa) |
| Uscite | Per ogni scuola: numero pasti, elenco alunni con eventuali allergie e menù speciale |
| Regole | Include solo iscrizioni attive e non segnalate assenti; l'elenco della giornata si chiude alle 9:00 |
| Errori | Data non valida (errore di validazione); utente non autorizzato; elenco non ancora disponibile |
| Sicurezza | Solo il ruolo «Ditta ristorazione»; i dati sulle allergie sono dati sulla salute: accesso registrato nell'audit |

> **Attenzione.** Il termine **idempotenza** descrive un'operazione che, ripetuta più volte, produce lo stesso effetto di una sola. Chiedersi «che cosa succede se questa richiesta arriva due volte?» è fondamentale per i pagamenti: un doppio invio non deve produrre un doppio addebito. Lo approfondiremo nel livello avanzato.

## File e flussi batch
Quando lo scambio avviene con un file (per esempio un CSV inviato ogni mattina), la specifica deve stabilire: nome e posizione del file, frequenza e orario, formato (separatore, codifica dei caratteri, intestazioni, formato di date e importi), significato di ogni campo, dimensione massima, che cosa fare in caso di riga errata (scartare solo la riga o rifiutare tutto?), come si segnala l'esito, come si riconciliano i totali (per esempio un conteggio di righe e un totale di controllo).

## La mappatura dei dati
La **mappatura** (data mapping) collega i campi di una sorgente ai campi di una destinazione, con le trasformazioni. È l'artefatto centrale di ogni migrazione e di molte integrazioni. Esempio: dal foglio di calcolo del Comune al nuovo sistema.

| Campo sorgente (foglio) | Campo destinazione | Trasformazione / regola | Se mancante o errato |
|---|---|---|---|
| «Cognome Nome» (testo unico) | Alunno.cognome, Alunno.nome | Separare al primo spazio; casi con cognomi composti da rivedere a mano | Segnalare riga per verifica |
| «Nato il» (testo gg/mm/aaaa) | Alunno.dataNascita | Convertire in data; controllare plausibilità (età 3-14) | Scartare e segnalare |
| «Tariffa» (numero) | Iscrizione.tariffaApplicata | Ricalcolare con RB-001 e confrontare con il valore storico | Segnalare differenze |
| «ISEE» (numero, spesso vuoto) | Iscrizione.iseeDichiarato | Vuoto → non dichiarato | - |
| «Genitore» (testo libero) | Genitore (da collegare) | Non importabile automaticamente senza codice fiscale | Richiedere dati al genitore |

L'ultima riga mostra una verità frequente: i dati storici sono sporchi e incompleti. La mappatura rende visibile ciò che non si può importare.

## La migrazione dei dati
Una **migrazione** sposta dati da un sistema a un altro. Le fasi tipiche, che nel linguaggio tecnico si chiamano ETL (estrazione, trasformazione, caricamento):

1. **Analisi dei dati sorgente**: quanti record, quali campi, quanto sono puliti (profilazione).
2. **Mappatura e regole** di trasformazione (tabella sopra).
3. **Pulizia**: correzioni a monte o regole di correzione automatica.
4. **Prove di caricamento** in un ambiente di test, con confronto dei risultati.
5. **Riconciliazione**: confrontare conteggi e totali tra sorgente e destinazione (per esempio numero di iscrizioni, somma degli importi), più un campione verificato a mano.
6. **Passaggio in produzione** (*cutover*): quando e come si spegne il vecchio sistema; piano di ritorno indietro se qualcosa va storto.

> **In pratica.** Il criterio di successo di una migrazione è un requisito: «Tutte le iscrizioni dell'anno in corso risultano importate o in un elenco di eccezioni da trattare; la somma delle tariffe annuali coincide con il foglio entro 1 centesimo».

## Riepilogo
- L'analista specifica che cosa si scambia, quando e con quali regole ed errori; il «come tecnico» lo fissa il progetto.
- Per ogni integrazione: scopo, modalità, volumi, contenuto, regole, errori, sicurezza, responsabilità.
- API: scheda funzionale per operazione; file: formato, orari, gestione delle righe errate, riconciliazione.
- La mappatura dei dati e le prove con riconciliazione sono il cuore della migrazione.

## Domande di autoverifica
1. Quali sono i tre errori da specificare per un'API di pagamento?
2. Che cosa significa operazione idempotente? Perché conta per i pagamenti?
3. Che differenza c'è tra scartare una riga errata e rifiutare l'intero file? Quando preferisci l'una o l'altra?
4. Che cos'è la riconciliazione in una migrazione?

# 7. Tracciabilità, gestione dei cambiamenti e analisi di impatto

## In questo capitolo
- Mantieni la tracciabilità tra obiettivi, requisiti, modelli e test.
- Gestisci una richiesta di modifica.
- Valuti l'impatto di un cambiamento.

## Perché ci interessa
I requisiti cambiano: una nuova norma, un errore scoperto, un'idea del committente. A metà progetto qualcuno chiede: «Possiamo applicare uno sconto anche per il terzo figlio?». Senza tracciabilità nessuno sa quanto lavoro significhi; con la tracciabilità l'analista risponde in poche ore con un'analisi.

## Che cosa si tiene tracciato
La **tracciabilità** è il collegamento verificabile fra elementi dell'analisi:

```
Obiettivo → Requisito → Caso d'uso / storia → Regola di business → Elemento di modello → Caso di test
```

Si distingue la tracciabilità *in avanti* (da un requisito a ciò che lo realizza e lo verifica) e *all'indietro* (da un test o un elemento a un requisito e al suo obiettivo). Serve a tre cose:

1. **Copertura**: ogni requisito ha almeno un test? (se no, non si sa come verificarlo)
2. **Giustificazione**: ogni elemento serve a un requisito? (se no, forse è lavoro superfluo)
3. **Impatto**: se questo cambia, che cosa va rivisto?

Una **matrice di tracciabilità** è una tabella, anche semplice:

| Requisito | Obiettivo | Caso d'uso / storia | Regola | Test |
|---|---|---|---|---|
| RF-001 Iscrivere un figlio | OB-1 Ridurre lo sportello | UC-01 | RB-002 | TC-001, TC-002 |
| RF-004 Calcolare la tariffa | OB-2 Tariffe corrette | US-03 | RB-001, RB-003 | TC-010...TC-016 |
| RNF-001 Tempo di risposta | OB-1 | - | - | TC-040 (carico) |

> **Attenzione.** La matrice si aggiorna a ogni modifica o diventa subito falsa. Meglio una matrice semplice mantenuta viva che una perfetta ma abbandonata. Negli strumenti di gestione dei requisiti (o nel sistema di ticket) i collegamenti si fanno con riferimenti tra elementi.

## Baseline e versioni
Una **baseline** è una versione approvata dei requisiti, a cui ci si riferisce per contratto o per pianificazione. Le modifiche successive passano da una procedura. Ogni requisito ha uno stato (proposto, approvato, in realizzazione, verificato, sospeso, cancellato) e il documento riporta la storia delle versioni.

## La richiesta di modifica
Una **richiesta di modifica** (*change request*) segue un percorso semplice:

1. **Registrare**: chi la chiede, perché, urgenza.
2. **Analizzare l'impatto**: che cosa cambia (vedi sotto).
3. **Decidere**: chi ha l'autorità accetta, rifiuta o rinvia, conoscendo costi e rischi.
4. **Aggiornare**: documenti, test, backlog; comunicare a tutti.
5. **Verificare** che la modifica sia stata realizzata e testata.

Nei metodi agili lo stesso percorso è più leggero: la richiesta diventa una storia nel backlog, il Product Owner la ordina; ma l'analisi di impatto sulle regole e sui dati resta necessaria.

## L'analisi di impatto
Si guarda a ogni livello della tracciabilità:

| Area | Domanda |
|---|---|
| Requisiti | Quali requisiti cambiano o si aggiungono? Quali entrano in conflitto? |
| Processi e modelli | Quali diagrammi, regole, stati cambiano? |
| Dati | Servono nuovi campi? Dati esistenti da migrare? |
| Interfacce | Cambiano formati o messaggi verso altri sistemi? |
| Non funzionali | Prestazioni, sicurezza, privacy influenzate? |
| Test | Quali casi vanno modificati o aggiunti? |
| Persone e tempi | Formazione, documentazione, impegno stimato, rischio |

### Esempio svolto: sconto per il terzo figlio
Richiesta: «Dal prossimo anno il terzo figlio e successivi non pagano nulla». Registrata come CR-005 (il numero è inventato).

1. **Requisiti**: RF-004 (calcolo) cambia; nasce un requisito per le segnalazioni all'ufficio (elenco dei casi gratuiti). Nessun conflitto con altri requisiti.
2. **Regole**: la tabella dello sconto (RB-001) si completa: terzo e successivi 100%. Chiude il punto aperto PA-008.
3. **Dati e modello**: serve sapere la *posizione* del figlio: nel dominio, la relazione tra Genitore e Alunno dev'essere chiara (quale ordine? per età? per nucleo familiare?). Nuovo punto aperto PA-010: come si determina il nucleo familiare e l'ordine dei figli, e con quale fonte?
4. **Interfacce**: l'elenco pasti per la ditta non cambia; il flusso verso la ragioneria sì (importi zero).
5. **Test**: nuovi casi per terzo, quarto figlio, fratelli in scuole diverse.
6. **Effetto sui dati storici**: nessuno (vale dal prossimo anno), ma serve la data di decorrenza della regola.
7. **Decisione**: la richiesta è accettata solo dopo la risposta a PA-010, che è bloccante.

Il risultato è un documento di una pagina che permette a chi decide di valutare tempi e rischi.

> **In pratica.** Quando ti viene chiesto «quanto ci vuole?», non rispondere a caldo. Rispondi con un'analisi di impatto, anche rapida, e con le domande aperte che ne emergono.

## Riepilogo
- La tracciabilità lega obiettivo, requisito, caso d'uso, regola, modello e test, in avanti e all'indietro.
- Una matrice semplice e aggiornata serve a copertura, giustificazione e impatto.
- Una baseline fissa una versione approvata; le modifiche seguono una procedura.
- L'analisi di impatto guarda requisiti, processi, dati, interfacce, requisiti non funzionali, test, persone e tempi.

## Domande di autoverifica
1. A che cosa serve la tracciabilità all'indietro?
2. Quali sono i cinque passi di una richiesta di modifica?
3. Perché la richiesta del terzo figlio gratuito richiede di rivedere il modello del dominio?
4. Che cos'è una baseline?

# 8. Collaudo e revisione, con i servizi digitali della PA

## In questo capitolo
- Derivi casi di test dalla specifica.
- Rivedi criticamente una specifica.
- Applichi quanto appreso ai servizi digitali della PA.

## Perché ci interessa
Il collaudo è la prova che il sistema fa ciò che è stato richiesto. Un'analisi ben scritta rende il collaudo quasi automatico: ogni criterio di accettazione diventa un test. E l'analista, prima di consegnare, rilegge il proprio lavoro con lo stesso spirito critico con cui lo farebbe un tester.

## Dai requisiti ai casi di test
Un **caso di test** descrive una prova ripetibile:

| Campo | Contenuto |
|---|---|
| ID e titolo | TC-012 Tariffa per ISEE sulla soglia |
| Obiettivo e riferimento | Verifica RB-001; RF-004 |
| Precondizioni | Anno scolastico aperto; tariffe configurate |
| Dati di test | ISEE = 6.000; primo figlio |
| Passi | 1. Iscrivere il figlio dichiarando ISEE 6.000. 2. Aprire il riepilogo |
| Risultato atteso | Tariffa mostrata: 0,50 euro per pasto |

Se un requisito non permette di scrivere un caso di test con risultato atteso, il requisito non è verificabile: va riscritto.

## Tecniche per scegliere i dati
Provare tutte le combinazioni è impossibile. Due tecniche semplici ed efficaci:

- **Partizioni di equivalenza**: si dividono i valori in classi che il sistema tratta allo stesso modo e si prova un valore per classe.
- **Valori limite**: gli errori si annidano sulle soglie, quindi si provano i valori ai margini di ogni classe.

Per la tariffa (fasce con soglie incluse nella fascia inferiore):

| Classe | Valori di test | Risultato atteso |
|---|---|---|
| ISEE ≤ 6.000 | 0; 5.999; **6.000** | 0,50 |
| 6.000 < ISEE ≤ 12.000 | **6.001**; 12.000 | 2,00 |
| 12.000 < ISEE ≤ 20.000 | **12.001**; 20.000 | 3,50 |
| ISEE > 20.000 | **20.001** | 5,00 |
| Non dichiarato | (vuoto) | 5,00 |
| Non valido | -1; testo | Errore di validazione |

Una decina di test copre la regola, compresi i valori in grassetto, che sono i limiti dove si commettono gli errori di implementazione («<» al posto di «≤»).

## Il collaudo di accettazione (UAT)
Il **collaudo di accettazione dell'utente** (*User Acceptance Testing*, UAT) è la prova fatta dagli utenti o dai loro rappresentanti per accettare il sistema. L'analista lo prepara: scelta degli scenari, dati realistici, criteri di esito (quanti difetti, di quale gravità, sono accettabili per il rilascio), modulo di segnalazione. Distingui:

| Livello di test | Chi | Su che cosa |
|---|---|---|
| Unitario e di integrazione | Sviluppatori | Componenti e collegamenti |
| Di sistema | Tester | Il sistema rispetto ai requisiti |
| Di accettazione (UAT) | Utenti e committente | Il sistema rispetto al bisogno |

Un metodo che lega analisi e collaudo è la **specifica con esempi** (*Specification by Example*, Gojko Adzic): i criteri si scrivono come esempi concreti, condivisi tra business, sviluppo e test, e diventano test automatici.

## Revisione critica di una specifica
Prima di consegnare, e quando si riceve una specifica altrui, si fa una **revisione**. Una lista di controllo:

| Controllo | Domande |
|---|---|
| Ambiguità | Ci sono parole vaghe? Pronomi ambigui («esso», «lo»)? Più interpretazioni possibili? |
| Completezza | Mancano scenari alternativi, errori, ruoli, soglie, unità di misura? |
| Coerenza | Due requisiti si contraddicono? Il testo contraddice un diagramma? |
| Verificabilità | Per ogni requisito esiste un test con risultato atteso? |
| Tracciabilità | Ogni requisito ha fonte e obiettivo? |
| Fattibilità | È realizzabile con tempi e mezzi? Contiene soluzioni mascherate? |
| Terminologia | Un solo termine per concetto, come da glossario? |

### Esempio svolto: rivedere un estratto
Estratto: *«Il sistema deve consentire all'operatore di approvare rapidamente le iscrizioni e deve poterlo fare anche per iscrizioni di più alunni. Se i dati non sono corretti, il sistema li segnala.»*

| Problema | Tipo | Correzione proposta |
|---|---|---|
| «rapidamente» non misurabile | Ambiguità | Soglia: es. «l'approvazione di una iscrizione richiede al più 3 interazioni» (da concordare) |
| «anche per iscrizioni di più alunni» poco chiaro: più alunni dello stesso genitore o approvazione massiva? | Ambiguità | Chiedere; scrivere due requisiti separati |
| «Se i dati non sono corretti»: quali? corretti secondo quale regola? | Completezza | Rimandare alle regole di validazione (RB-004) |
| «li segnala» a chi, dove, con quale messaggio? | Completezza | Specificare messaggio e destinatario |
| Più requisiti in un'unica frase | Singolarità | Dividere |

## I servizi digitali della PA: un caso applicativo
Applichiamo ciò che abbiamo visto a Borgovalle, che è un servizio pubblico. Alcuni punti da trasformare in requisiti o vincoli, ciascuno con la sua fonte da verificare nel testo vigente:

| Tema | Che cosa implica per l'analisi | Da verificare |
|---|---|---|
| Identità digitale | Accesso con SPID e CIE: requisito di autenticazione e di profilo (chi può agire per un minore?) | Art. 64 CAD e regole di AgID per l'accesso ai servizi |
| Pagamenti | Pagamenti verso l'ente tramite pagoPA: requisiti sul ciclo di vita del pagamento (creazione, esito, ricevuta, riconciliazione) | Art. 5 CAD; linee guida AgID sui pagamenti; specifiche tecniche pagoPA |
| Comunicazioni | Messaggi al cittadino sull'app IO (per esempio promemoria e avvisi di scadenza) | Art. 64-bis CAD (punto di accesso telematico); documentazione dell'app IO |
| Accessibilità | Requisiti di accessibilità e dichiarazione di accessibilità del servizio | L. 4/2004 (art. 11: linee guida AgID); EN 301 549 (la versione 3.2.1 si basa su WCAG 2.1 livelli A e AA; nel 2026 è stata pubblicata la versione 4.1.1, basata su WCAG 2.2: quale sia richiamata dalla normativa e dalle linee guida AgID in vigore va verificato) |
| Privacy | Base giuridica, informativa, dati dei minori e dati sulla salute (allergie), conservazione, ruoli (titolare e responsabile del trattamento) | GDPR; indicazioni del responsabile della protezione dei dati dell'ente |
| Riuso e standard | Uso di componenti e piattaforme già esistenti prima di sviluppare ex novo | CAD artt. 68 e 69; Linee guida AgID sull'acquisizione e il riuso del software (determinazione n. 115 del 9 maggio 2019: verificare aggiornamenti); catalogo software di Developers Italia |

> **Attenzione.** Questa tabella è una mappa di domande, non un parere legale. Ogni riga va verificata nel testo vigente e, per le questioni di diritto, con chi ne risponde nell'ente (segretario, responsabile per la transizione al digitale, responsabile della protezione dei dati). In un documento di analisi si scrive «da verificare: …» e si apre un punto aperto con responsabile.

> **In pratica.** Una buona analisi per la PA ha una sezione «Riferimenti normativi e vincoli» con tre colonne: la norma o linea guida, ciò che richiede al servizio, chi l'ha verificata e quando.

## Riepilogo
- Ogni requisito deve poter generare un caso di test con risultato atteso; altrimenti va riscritto.
- Partizioni di equivalenza e valori limite scelgono dati di test efficaci.
- Il collaudo di accettazione verifica il bisogno; l'analista lo prepara.
- Una revisione sistematica (ambiguità, completezza, coerenza, verificabilità, tracciabilità, fattibilità, terminologia) migliora una specifica prima della consegna.
- Per i servizi della PA, le norme diventano requisiti e vincoli con fonte e verifica.

## Domande di autoverifica
1. Perché i valori limite sono più efficaci di valori a caso?
2. Scrivi un caso di test per «ISEE = 12.001, primo figlio» usando i campi della tabella.
3. Chi esegue il collaudo di accettazione e che cosa verifica?
4. Individua due problemi nel requisito: «Il sistema deve inviare i promemoria in tempo utile».
5. Perché i riferimenti normativi vanno segnati «da verificare»?

# Glossario

**Baseline**: versione approvata dei requisiti, usata come riferimento per le modifiche.

**Caso di test**: prova ripetibile con precondizioni, dati, passi e risultato atteso.

**Change request**: richiesta formale di modifica ai requisiti.

**Cutover**: passaggio in produzione di un nuovo sistema, con la dismissione del precedente.

**DMN**: notazione OMG per modellare decisioni e tabelle decisionali.

**Evento di confine**: evento BPMN agganciato a un'attività, per esempio un timer o un errore.

**Hit policy**: politica di applicazione di una tabella decisionale (che cosa fare se più righe sono vere).

**Idempotenza**: proprietà di un'operazione che, ripetuta, produce lo stesso effetto di una sola esecuzione.

**ISO/IEC 25010**: modello di qualità del prodotto software.

**Mappatura dei dati**: corrispondenza tra campi di sorgente e destinazione, con le trasformazioni.

**Matrice di tracciabilità**: tabella che collega obiettivi, requisiti, casi d'uso, regole e test.

**Percentile**: valore sotto cui cade una data percentuale di osservazioni (95° percentile: 95%).

**Product Owner**: nei team agili, chi decide le priorità del prodotto.

**Prototipo**: rappresentazione parziale del sistema per raccogliere reazioni.

**Refinement**: attività di dettaglio delle storie prima dello sprint.

**RPO / RTO**: perdita massima di dati accettabile / tempo massimo di ripristino.

**Specification by Example**: metodo che usa esempi concreti come specifica e test.

**Story map**: mappa delle storie secondo il percorso dell'utente, per definire le release.

**Tabella decisionale**: tabella che per ogni combinazione di condizioni indica il risultato.

**UAT**: collaudo di accettazione dell'utente.

**Valore limite**: valore a margine di una classe di equivalenza, dove si concentrano gli errori.

# Soluzioni delle domande di autoverifica

## Capitolo 0
1. Il requisito dice che cosa il sistema deve fare in modo verificabile; la soluzione è un modo specifico di realizzarlo.
2. A sapere chi lo ha chiesto, per verificare o consultare chi di dovere se cambia.
3. L'esclusivo sceglie un solo percorso; il parallelo li segue tutti insieme.

## Capitolo 1
1. Perché perimetro e prezzo sono fissati per contratto: serve un documento stabile su cui basare la gara e il collaudo.
2. Poco prima della realizzazione, nell'attività di refinement.
3. Quando il perimetro e i vincoli sono stabili ma il dettaglio (per esempio l'esperienza d'uso) è incerto e si può consegnare per parti.
4. Per esempio: storie vaghe senza criteri di accettazione; dettagli rinviati e mai chiariti; regole di business non documentate.

## Capitolo 2
1. Perché può determinare l'adozione del servizio: se gli utenti non lo usano, il progetto fallisce.
2. Guida la discussione, dà la parola a tutti, riporta al tema, registra decisioni e punti aperti.
3. Quando è presto, il dubbio riguarda che cosa serve, e si vuole far discutere di funzioni e non di dettagli grafici.
4. Le caratteristiche di base sono attese: la loro assenza scontenta e la presenza non entusiasma; quelle attrattive non sono attese e deliziano.
5. La story map ordina le storie lungo il percorso dell'utente e permette di tagliare le release; un backlog piatto mescola storie essenziali e secondarie.

## Capitolo 3
1. Un diagramma di sequenza (e poi un percorso di errore o un timer in BPMN).
2. A far scattare un'azione quando passa un tempo senza che un'attività si completi, per esempio un sollecito.
3. Controllando che da ogni stato non finale parta almeno una transizione e che nessuna coppia di transizioni abbia lo stesso evento con guardie sovrapposte.
4. Per mantenere il diagramma leggibile: un livello alto e un dettaglio per ciascun blocco.

## Capitolo 4
1. Il requisito resta stabile mentre la regola, che cambia più spesso, si aggiorna senza riscrivere il requisito.
2. Se la soglia di 6.000 e quella di 12.000 siano incluse o escluse nelle fasce; e cosa succede al terzo figlio (non detto).
3. Per ogni combinazione di ingressi può essere vera al più una riga.
4. ISEE 8.000 → fascia 2, 2,00 euro; secondo figlio: 2,00 × 0,75 = 1,50 euro per pasto; 10 pasti → 15,00 euro.

## Capitolo 5
1. Perché la media nasconde i casi lenti; il percentile mostra quanti utenti hanno tempi accettabili.
2. 0,1% di 720 ore = 0,72 ore, cioè circa 43 minuti.
3. RTO è il tempo massimo di ripristino; RPO è la massima perdita di dati accettabile, misurata in tempo.
4. Per esempio: «Un genitore autenticato può leggere solo i dati degli alunni a lui associati; ogni tentativo di accesso ai dati di altri alunni è negato e registrato nell'audit entro 1 secondo (verifica: test di sicurezza con utenti di prova)».

## Capitolo 6
1. Dati non validi, utente non autorizzato e indisponibilità o ritardo della controparte (altri esiti possibili: risorsa non trovata, errore del servizio).
2. Un'operazione che, ripetuta, ha lo stesso effetto di una sola esecuzione; evita doppi addebiti se una richiesta viene inviata due volte.
3. Scartare la riga lascia passare le righe buone e segnala le errate; rifiutare tutto è più sicuro quando la coerenza dell'insieme è essenziale (per esempio totali di controllo).
4. Il confronto di conteggi e totali tra sorgente e destinazione, più un campione verificato a mano, per dimostrare che nulla è andato perso o alterato.

## Capitolo 7
1. A risalire da un test o da un elemento al requisito e all'obiettivo che lo giustificano, scoprendo lavoro superfluo.
2. Registrare, analizzare l'impatto, decidere, aggiornare, verificare.
3. Perché serve sapere l'ordine dei figli e il nucleo familiare, cioè come sono collegati Genitore e Alunno.
4. Una versione approvata dei requisiti usata come riferimento.

## Capitolo 8
1. Perché gli errori si concentrano sulle soglie (per esempio «<» al posto di «≤»).
2. TC: ISEE 12.001, primo figlio; precondizioni: anno aperto, tariffe configurate; passi: iscrivere dichiarando 12.001, aprire il riepilogo; atteso: 3,50 euro per pasto.
3. Gli utenti o i loro rappresentanti; verificano che il sistema soddisfi il bisogno.
4. «In tempo utile» non è misurabile; non è chiaro a chi sono inviati, con quale canale e quale contenuto.
5. Perché le norme cambiano e la fonte non è stata consultata nel testo vigente.

# Per approfondire

- IIBA, *A Guide to the Business Analysis Body of Knowledge (BABOK Guide)*, versione 3.
- ISO/IEC/IEEE 29148:2018, *Requirements engineering*; ISO/IEC 25010:2023, *Product quality model*.
- Schwaber K., Sutherland J., *The Scrum Guide* (scrumguides.org).
- Patton J., *User Story Mapping*, O'Reilly, 2014.
- Adzic G., *Specification by Example*, Manning, 2011.
- Gilb T., *Competitive Engineering*, Elsevier Butterworth-Heinemann, 2005.
- Wiegers K., Beatty J., *Software Requirements*, 3ª ed., Microsoft Press, 2013.
- OMG, specifiche *BPMN* 2.0, *UML* 2.5.1 e *DMN* (omg.org); *OpenAPI Specification* (spec.openapis.org).
- AgID, Linee guida sull'accessibilità degli strumenti informatici e pagina sull'accessibilità e usabilità (agid.gov.it); Developers Italia (developers.italia.it).
- Testi vigenti del D.Lgs. 82/2005 (CAD), del Regolamento (UE) 2016/679 (GDPR) e della legge 4/2004, su Normattiva ed EUR-Lex.
