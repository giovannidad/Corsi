# Piano del corso: Analista funzionale, da informatico a senior

Aggiornamento: 23 dicembre 2026. Stato: **piano approvato; tre livelli prodotti**.

## Profilo
- **Destinatari**: informatici con laurea triennale (programmazione, basi di dati, nozioni di ingegneria del software), senza esperienza di analisi funzionale.
- **Contesto e scopo**: autoformazione e lavoro in aziende software e Pubblica Amministrazione italiane. Scopo: lavorare come analista funzionale e arrivare a un livello senior (autonomia su progetti complessi, guida di altri analisti, dialogo con il management).
- **Livelli**: tutti e tre (base, medio, avanzato).
- **Lingua e taglio**: italiano; taglio bilanciato tra teoria e pratica, con un caso fil rouge che attraversa i tre livelli (un servizio digitale con utenti, processo, dati e integrazioni, ambientato in parte in azienda e in parte in un ente pubblico).
- **Notazioni e metodi**: UML 2.x e BPMN 2.0; approccio ibrido (tradizionale e agile). Norme italiane ed europee solo se verificate sul testo vigente al momento della scrittura; altrimenti segnate "da verificare".
- **Stile**: Aziendale.
- **Dimensioni per livello**: libro di 25-40 pagine, 20-30 slide, test di 20 domande; circa una giornata d'aula (6-7 ore).
- **Materiale usato**: nessun materiale fornito. Come traccia della materia si usano la skill `analista-funzionale-senior` (struttura dei deliverable) e le fonti elencate sotto.
- **Avvertenza**: il materiale è informazione didattica; le norme vanno controllate nel testo vigente prima dell'uso in un progetto reale.

## Mappa della materia

```mermaid
graph TD
  RUOLO[Ruolo dell'analista e ciclo di vita] --> STK[Stakeholder e bisogni]
  STK --> ELI[Elicitazione]
  ELI --> REQ[Requisiti funzionali e non funzionali]
  REQ --> QUAL[Qualità del requisito e tracciabilità]
  ELI --> PRC[Modellazione dei processi BPMN]
  REQ --> UC[Casi d'uso e scenari]
  REQ --> US[User story e criteri di accettazione]
  PRC --> UC
  UC --> DOM[Modello del dominio e dei dati]
  US --> DOM
  QUAL --> DOC[Documento di analisi funzionale]
  DOM --> DOC
  DOC --> MET[Metodi: cascata, agile, ibrido]
  MET --> BK[Backlog, story mapping, prioritizzazione]
  UC --> UML[UML comportamentale: attività, sequenza, stati]
  DOM --> RB[Regole di business e tabelle decisionali]
  REQ --> NFR[Requisiti non funzionali misurabili]
  UML --> INT[Interfacce, integrazioni e migrazione dati]
  RB --> INT
  NFR --> INT
  QUAL --> TST[Collaudo e rapporto con i test]
  BK --> VAL[Valore, obiettivi e business case]
  DOM --> DDD[Domain-driven design e linguaggio condiviso]
  INT --> ARC[Vincoli architetturali: eventi, consistenza, idempotenza]
  NFR --> SEC[Sicurezza, privacy, accessibilità]
  ARC --> LEG[Sistemi legacy e reverse engineering funzionale]
  SEC --> PA[PA: CAD, GDPR, appalti e capitolati]
  VAL --> LEAD[Facilitazione, negoziazione e guida del team]
  PA --> LEAD
  LEG --> LEAD
```

| Concetto | Introdotto | Approfondito |
|---|---|---|
| Ruolo dell'analista, analisi funzionale e tecnica | Base | Avanzato (senior, guida del team) |
| Stakeholder, bisogno, requisito, soluzione | Base | Medio (conflitti, prioritizzazione) |
| Requisiti funzionali e non funzionali | Base | Medio (misurabili); Avanzato (sicurezza, privacy) |
| Elicitazione: interviste, osservazione, workshop | Base | Medio (prototipi, story mapping); Avanzato (event storming, contesti ambigui) |
| BPMN | Base (elementi essenziali) | Medio (eccezioni, messaggi, sottoprocessi) |
| Casi d'uso e scenari | Base | Medio (relazioni, livelli di dettaglio) |
| User story, criteri di accettazione, INVEST | Base | Medio (backlog, story mapping, Gherkin) |
| Modello del dominio (classi) e glossario | Base | Medio (vincoli, cardinalità); Avanzato (DDD) |
| Documento di analisi funzionale | Base | Medio (revisione, versionamento) |
| Metodi: cascata, agile, ibrido | Medio | Avanzato (adattamento al contesto) |
| UML attività, sequenza, stati | Medio | - |
| Regole di business, tabelle decisionali | Medio | Avanzato (governo delle regole) |
| Requisiti non funzionali misurabili (modello di qualità) | Medio | Avanzato |
| Interfacce, API a livello funzionale, flussi batch, migrazione dati | Medio | Avanzato (consistenza, idempotenza, saghe) |
| Tracciabilità, analisi di impatto, gestione dei cambiamenti | Medio | Avanzato |
| Collaudo, casi di test, UAT | Base (cenni) | Medio |
| Contesto PA italiana (CAD, SPID, CIE, pagoPA) | Base (cenni) | Medio (servizi); Avanzato (appalti, capitolati) |
| Valore, obiettivi, business case, KPI | Avanzato | - |
| Domain-driven design, linguaggio condiviso | Avanzato | - |
| Sistemi legacy, reverse engineering funzionale | Avanzato | - |
| Privacy by design, DPIA, accessibilità | Medio (cenni) | Avanzato |
| Negoziazione, facilitazione, guida di altri analisti | Avanzato | - |

## Livello 1: Base
- **Ingresso**: informatico triennale: sa programmare, conosce SQL e il modello relazionale, ha un'idea del ciclo di vita del software. Nessuna esperienza di analisi. Il capitolo 0 richiama solo ciò che serve.
- **Uscita**: conosce il lessico e il ruolo dell'analista funzionale; distingue bisogno, requisito e soluzione; sa raccogliere requisiti con un'intervista guidata e scriverli in modo verificabile; sa leggere e disegnare modelli semplici (BPMN, casi d'uso, classi) e scrivere user story con criteri di accettazione.
- **Durata indicativa**: una giornata (6-7 ore). **Soglia del test**: 60%.

**Obiettivi** (al termine il discente sa):
1. Distinguere analisi funzionale, analisi tecnica e business analysis, e descrivere il ruolo dell'analista rispetto a sviluppatori, tester, product owner e utenti.
2. Classificare un'affermazione di un utente come bisogno, requisito o soluzione imposta, e riformulare quest'ultima come bisogno.
3. Scrivere un requisito funzionale e uno non funzionale verificabili, applicando i criteri di qualità (singolo, non ambiguo, misurabile, tracciabile).
4. Condurre una breve intervista con domande aperte e di approfondimento e riportarne gli esiti in un elenco di requisiti e punti aperti.
5. Rappresentare un processo semplice in BPMN usando eventi, attività, gateway e corsie.
6. Redigere un caso d'uso con attore, precondizioni, scenario principale e alternative, e un diagramma dei casi d'uso.
7. Scrivere user story conformi a INVEST con criteri di accettazione nella forma Given-When-Then.
8. Costruire un modello del dominio (classi e relazioni) con glossario, e assemblare i risultati in un documento di analisi con struttura standard.

**Capitoli**
- 0. Prerequisiti: ciclo di vita del software, modello relazionale, UML in due pagine.
- 1. Il ruolo dell'analista funzionale: dove si colloca nel progetto, cosa produce, con chi lavora, differenza con analisi tecnica e business analysis.
- 2. Dal problema al requisito: stakeholder, bisogno, requisito, soluzione; requisiti funzionali e non funzionali; qualità del requisito.
- 3. Elicitazione: interviste, osservazione, analisi dei documenti, workshop; come preparare e verbalizzare un'intervista; assunzioni e punti aperti.
- 4. Modellare i processi con BPMN: elementi essenziali, lettura e disegno di un processo "as is".
- 5. Casi d'uso e scenari: attori, precondizioni, flusso principale, alternative ed eccezioni.
- 6. User story e criteri di accettazione: formato, INVEST, Given-When-Then, differenza tra storia e caso d'uso.
- 7. Il modello del dominio e il glossario: entità, attributi, relazioni, cardinalità, un solo termine per concetto.
- 8. Il documento di analisi funzionale: struttura, priorità MoSCoW, tracciabilità elementare, scenari di collaudo di alto livello; cenni al contesto PA e al caso fil rouge.

## Livello 2: Medio
- **Ingresso**: il profilo d'uscita del base. Ripasso di 2-3 pagine su requisiti, BPMN base, casi d'uso, user story e modello del dominio.
- **Uscita**: applica metodi e notazioni in autonomia su un progetto di dimensioni medie: sceglie il metodo, coordina elicitazione con più stakeholder, modella comportamento e dati, specifica regole, requisiti non funzionali, interfacce e migrazione, e prepara il collaudo.
- **Durata indicativa**: una giornata (6-7 ore). **Soglia del test**: 65%.

**Obiettivi**
1. Confrontare cascata, agile e ibrido e motivare la scelta per un progetto dato.
2. Pianificare un'elicitazione con più stakeholder scegliendo tecniche adatte (workshop, prototipo, story mapping) e gestire requisiti in conflitto con una prioritizzazione motivata (MoSCoW, modello di Kano).
3. Modellare un processo con eccezioni, messaggi e sottoprocessi in BPMN, e il comportamento di un sistema con diagrammi di attività, di sequenza e di stato.
4. Formalizzare regole di business con tabelle decisionali e verificarne completezza e coerenza.
5. Trasformare requisiti non funzionali generici in requisiti misurabili usando un modello di qualità, con ruoli, permessi, audit ed errori.
6. Specificare a livello funzionale un'integrazione (API, file, flusso batch) e una migrazione di dati con mappatura dei campi.
7. Mantenere la tracciabilità da obiettivo a requisito a test, e valutare l'impatto di una richiesta di modifica.
8. Derivare casi di test e criteri di accettazione da un'analisi, e rivedere criticamente una specifica individuandone ambiguità e lacune.

**Capitoli**
- 0. Ripasso mirato del base.
- 1. Scegliere il metodo: cascata, agile, ibrido; che cosa cambia per l'analista in ciascuno.
- 2. Elicitazione avanzata e gestione degli stakeholder: workshop, prototipi, user story mapping, backlog, prioritizzazione.
- 3. Modellare il comportamento: BPMN completo e UML attività, sequenza, stati.
- 4. Regole di business e tabelle decisionali.
- 5. Requisiti non funzionali misurabili: modello di qualità, sicurezza e ruoli, audit, gestione degli errori.
- 6. Interfacce, integrazioni e migrazione dei dati (a livello funzionale).
- 7. Tracciabilità, gestione dei cambiamenti e analisi di impatto.
- 8. Collaudo e revisione: casi di test, UAT, revisione di specifiche; i servizi digitali della PA (CAD, SPID, CIE, pagoPA, accessibilità) come caso applicativo.

## Livello 3: Avanzato
- **Ingresso**: il profilo d'uscita del medio. Ripasso mirato solo di tracciabilità, regole, requisiti non funzionali e integrazioni.
- **Uscita**: livello senior: affronta progetti complessi, ambigui o con sistemi legacy; collega l'analisi al valore e agli obiettivi; conosce i vincoli architetturali che incidono sulla funzione; tratta privacy, sicurezza e accessibilità by design; legge e scrive capitolati; guida altri analisti e negozia con il management.
- **Durata indicativa**: una giornata (6-7 ore). **Soglia del test**: 70%.

**Obiettivi**
1. Valutare un progetto in termini di valore: formulare obiettivi, indicatori (KPI) e un business case di massima, e collegare a essi i requisiti (impact mapping).
2. Progettare il linguaggio condiviso di un dominio e individuare contesti delimitati (bounded context) con un event storming.
3. Analizzare l'effetto di vincoli architetturali (architetture a eventi, consistenza eventuale, idempotenza, saghe) sulla specifica funzionale, e adattare la specifica.
4. Condurre il reverse engineering funzionale di un sistema legacy e definire una strategia di migrazione o sostituzione.
5. Integrare nell'analisi sicurezza, privacy by design, valutazione d'impatto sulla protezione dei dati e accessibilità, con i riferimenti normativi verificati.
6. Valutare criticamente un capitolato pubblico e redigere i requisiti di un'acquisizione, tenendo conto di appalti e riuso del software.
7. Diagnosticare requisiti ambigui o contraddittori e progettare una strategia di negoziazione tra stakeholder in conflitto.
8. Impostare un processo di qualità dell'analisi (revisioni tra pari, metriche, antipattern) e guidare un team di analisti.

**Capitoli**
- 0. Ripasso mirato del medio.
- 1. Dall'analisi al valore: obiettivi, KPI, business case, impact mapping, roadmap.
- 2. Domain-driven design per analisti: linguaggio condiviso, contesti delimitati, event storming.
- 3. Architettura e funzione: eventi, consistenza, idempotenza, saghe, prestazioni percepite; cosa serve sapere per non specificare l'impossibile.
- 4. Sistemi legacy: reverse engineering funzionale, migrazione, coesistenza, strategie di sostituzione.
- 5. Sicurezza, privacy e accessibilità by design: ruoli e minimizzazione dei dati, DPIA, requisiti di accessibilità.
- 6. Appalti e capitolati pubblici: leggere, scrivere e valutare requisiti di gara; riuso; finanziamenti con vincoli (ad esempio PNRR).
- 7. Ambiguità, conflitto e negoziazione: tecniche di facilitazione, gestione del cambiamento, comunicazione con il management.
- 8. Essere senior: qualità dell'analisi, revisioni tra pari, metriche, antipattern, mentoring e crescita; piano di sviluppo professionale.

## Fonti
Fonti reali consultate o consigliate. Le norme sono da verificare sul testo vigente prima della citazione definitiva nel libro; le edizioni e gli anni vanno ricontrollati.
- IIBA, *A Guide to the Business Analysis Body of Knowledge (BABOK Guide)*, v3.
- ISO/IEC/IEEE 29148:2018, *Requirements engineering*.
- IEEE Computer Society, *SWEBOK Guide* (area Software Requirements).
- OMG, *Unified Modeling Language (UML)* 2.5.1; OMG, *Business Process Model and Notation (BPMN)* 2.0.2 (ISO/IEC 19510:2013 corrisponde alla versione 2.0.1); OMG, *Decision Model and Notation (DMN)*.
- ISO/IEC 25010, modello di qualità del prodotto software (edizione da verificare).
- K. Wiegers, J. Beatty, *Software Requirements*, 3a ed., Microsoft Press, 2013.
- A. Cockburn, *Writing Effective Use Cases*, Addison-Wesley, 2001.
- M. Cohn, *User Stories Applied*, Addison-Wesley, 2004; J. Patton, *User Story Mapping*, O'Reilly, 2014; G. Adzic, *Impact Mapping*, 2012; G. Adzic, *Specification by Example*, Manning, 2011.
- E. Evans, *Domain-Driven Design*, Addison-Wesley, 2003; A. Brandolini, *Introducing EventStorming*.
- D. Gause, G. Weinberg, *Exploring Requirements*, Dorset House, 1989.
- Norme e linee guida italiane ed europee (da verificare sul testo vigente): Codice dell'Amministrazione Digitale (D.Lgs. 82/2005), Reg. (UE) 2016/679 (GDPR), L. 4/2004 e linee guida AgID sull'accessibilità, EN 301 549, D.Lgs. 36/2023 (contratti pubblici).

## Stato

| Livello | Libro | Slide | Test |
|---|---|---|---|
| 1-base | completo (PDF) | completo (30 slide) | completo (discente e docente, PDF) |
| 2-medio | completo (PDF) | completo (30 slide) | completo (discente e docente, PDF) |
| 3-avanzato | completo (PDF) | completo (30 slide) | completo (discente e docente, PDF) |

## Verifica delle fonti (23 dicembre 2026)
Controllate con ricerche web e, dove accessibili, con le pagine originali. Esiti principali:
- **Confermati**: i nove criteri di qualità del requisito di ISO/IEC/IEEE 29148:2018; INVEST (B. Wake, 2003); UML 2.5.1 (formal/17-12-05); i nove gruppi di caratteristiche di ISO/IEC 25010:2023, con usabilità diventata capacità di interazione, portabilità diventata flessibilità e sicurezza funzionale aggiunta; le relazioni tra contesti di E. Evans; STRIDE (Microsoft); strangler fig (M. Fowler, 2004); Scrum Guide 2020; le opere di Wiegers e Beatty (3ª ed., 2013), Cohn (2004), Patton (2014), Adzic (2011 e 2012), Gilb (2005), Gause e Weinberg (1989), Fisher, Ury e Patton (3ª ed., 2011), BABOK v3 (2015); EDPB Linee guida 4/2019 (versione 2.0 del 20 ottobre 2020); le tre ipotesi di DPIA obbligatoria dell'art. 35, par. 3, GDPR.
- **Corretti nei libri**: anno di Cockburn (2001); ISO/IEC 19510:2013 corrisponde a BPMN 2.0.1, l'ultima versione OMG è la 2.0.2; art. 108 D.Lgs. 36/2023 (criterio dell'offerta economicamente più vantaggiosa con qualità/prezzo oppure solo prezzo o costo, comma 2 con i casi obbligatori; modificato dal D.Lgs. 209/2024); art. 68 CAD (sei opzioni, proprietario solo se motivato); art. 69 CAD (licenza aperta, repository pubblico); riferimenti agli artt. 5, 64 e 64-bis CAD; linee guida AgID su acquisizione e riuso (determinazione n. 115 del 9 maggio 2019); Developers Italia ha un catalogo del software riusabile (il «catalogo del riuso» AgID è stato eliminato); colori dell'event storming per punti dolenti (rosa fluo); titolo e edizioni di Minto e Fisher-Ury.
- **Ancora da verificare dall'utente** (fonti non accessibili o solo secondarie): testi consolidati su Normattiva (le verifiche sul CAD e sul D.Lgs. 36/2023 sono su Brocardi, aggiornato ad agosto-novembre 2026); la versione di EN 301 549 richiamata dalla normativa e dalle linee guida AgID in vigore (V3.2.1 su WCAG 2.1; V4.1.1 su WCAG 2.2 pubblicata nel 2026, stato di armonizzazione non confermato, fonti commerciali); la data dell'ultima versione delle linee guida AgID sull'accessibilità; la numerazione esatta della versione di DMN e di OpenAPI; modifica del 2026 all'art. 64-bis CAD sull'accesso dei minori di almeno 14 anni (da fonte secondaria); le fonti ufficiali ISO/IEC e ANSI non erano consultabili (accesso negato).
- I dati del caso fil rouge (Comune di Borgovalle, tariffe, soglie, importi) sono inventati a scopo didattico.
- I libri hanno 43-46 pagine PDF complessive, comprensive di frontespizio, indice, glossario e soluzioni (la parte di testo didattico è di circa 34-38 pagine).
