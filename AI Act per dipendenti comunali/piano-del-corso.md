# Piano del corso: l'AI Act per i dipendenti comunali

Ordinamento: diritto UE e italiano. Aggiornamento: 8 dicembre 2026.

## Profilo
- **Destinatari**: dipendenti comunali di tutte le aree (amministrativa, tecnica, servizi sociali, polizia locale), senza basi giuridiche né informatiche.
  - Base: tutto il personale.
  - Medio: responsabili di servizio, RUP e chi acquista o gestisce sistemi di IA.
  - Avanzato: segretario comunale, ufficio legale, Responsabile per la transizione al digitale (RTD), DPO e referenti di compliance.
- **Contesto e scopo**: formazione interna del Comune per usare e acquistare sistemi di IA in modo conforme al Reg. (UE) 2024/1689 (AI Act), alla L. 132/2025 e alle Linee guida AgID. Soddisfa le misure formative richieste dall'art. 4 AI Act (alfabetizzazione in materia di IA) e dall'art. 14 L. 132/2025.
- **Lingua e taglio**: italiano; taglio pratico, con casi tipici di un Comune (chatbot per il cittadino, protocollo e smistamento della posta, graduatorie e benefici sociali, videosorveglianza, selezione del personale, IA generativa in ufficio).
- **Autore**: Giovanni D'Addabbo.
- **Stile**: Aziendale scuro (variante di Aziendale con blu più profondi, chiave `aziendale_scuro`).
- **Dimensioni per livello**: libro di 25-40 pagine, 20-30 slide, test di 20 domande; circa una giornata d'aula (6-7 ore).
- **Materiale usato**: la cartella di studio `AI Act` (syllabus, dispensa del modulo 1, flashcard, errori ricorrenti in `progressi.md`) e le fonti ufficiali elencate sotto.
- **Avvertenza**: il materiale è informazione didattica, non consulenza legale su casi concreti.

## Mappa della materia

```mermaid
graph TD
  F[Fonti UE: regolamento e direttiva] --> D[Definizione di sistema di IA]
  D --> R[Approccio basato sul rischio]
  D --> S[Ruoli: fornitore e deployer]
  R --> V[Pratiche vietate art. 5]
  R --> A[Alto rischio art. 6 e Allegato III]
  R --> T[Trasparenza art. 50]
  D --> G[Modelli per finalità generali e IA generativa]
  S --> O[Obblighi del deployer art. 26]
  A --> O
  O --> FR[FRIA art. 27 e DPIA GDPR]
  O --> RG[Registrazione nella banca dati UE]
  O --> P[Acquisto di IA: procurement]
  G --> U[Uso dell'IA generativa in ufficio]
  T --> U
  L[L. 132/2025 art. 14: decisione umana] --> U
  L --> M[Motivazione e decisione algoritmica]
  O --> GOV[Governance interna e modello organizzativo AgID]
  FR --> GOV
  GOV --> RESP[Responsabilità, vigilanza e sanzioni]
  M --> RESP
  CAL[Calendario e Digital Omnibus] --> GOV
```

| Concetto | Introdotto | Approfondito |
|---|---|---|
| Regolamento e direttiva UE | Base | - |
| Definizione di sistema di IA, inferenza | Base | Medio (casi limite, linee guida della Commissione) |
| Approccio basato sul rischio | Base | Medio |
| Pratiche vietate (art. 5) | Base | Avanzato (casi difficili: biometria, polizia locale) |
| Alto rischio (art. 6, Allegato III) | Base (riconoscere) | Medio (classificare, deroga art. 6(3)); Avanzato (casi ambigui) |
| Trasparenza (art. 50) | Base | Medio |
| Fornitore e deployer | Base | Medio (art. 25: quando il Comune diventa fornitore) |
| IA generativa e GPAI | Base (uso in ufficio) | Medio (lato utente e contratto) |
| L. 132/2025, decisione umana | Base | Medio (motivazione); Avanzato (contenzioso) |
| Obblighi del deployer (art. 26), diritto alla spiegazione (art. 86) | Medio | Avanzato |
| FRIA (art. 27) e DPIA (art. 35 GDPR) | Medio | Avanzato (progetto integrato) |
| Registrazione nella banca dati UE | Medio | - |
| Procurement di IA | Medio | Avanzato |
| Rapporti con il GDPR (art. 22, art. 4-bis AI Act) | Base (cenni) | Avanzato |
| Governance interna e modello organizzativo | Avanzato | - |
| Vigilanza, sanzioni, responsabilità | Base (cenni) | Avanzato |
| Calendario applicativo e Digital Omnibus | Base (date chiave) | Medio, Avanzato |

## Livello 1: Base (tutto il personale)
- **Ingresso**: nessuna conoscenza di diritto UE né di informatica; uso quotidiano di PC e servizi online.
- **Uscita**: riconosce quando ha davanti un sistema di IA, ne conosce i rischi e le regole di base, usa l'IA generativa in ufficio in modo corretto e sa quando chiedere al responsabile.
- **Obiettivi**: al termine il discente sa:
  1. distinguere, in un elenco di strumenti in uso in un Comune, quelli che sono sistemi di IA da quelli che non lo sono, indicando il criterio dell'inferenza;
  2. spiegare con parole proprie perché l'UE ha scelto un regolamento basato sul rischio e descrivere i quattro livelli di rischio con un esempio ciascuno;
  3. riconoscere in un caso concreto una pratica vietata dall'art. 5;
  4. riconoscere gli ambiti di alto rischio più frequenti in un Comune (accesso a prestazioni e servizi pubblici, personale, istruzione, biometria);
  5. distinguere il ruolo del fornitore da quello del deployer e spiegare perché il Comune è di norma deployer;
  6. descrivere gli obblighi di trasparenza verso il cittadino (chatbot, contenuti generati);
  7. applicare le regole di uso sicuro dell'IA generativa in ufficio: dati da non inserire, verifica dell'output, decisione e responsabilità che restano alla persona.
- **Capitoli**:
  0. *Le fonti in due pagine*: regolamento e direttiva, che cosa vuol dire "direttamente applicabile", dove si trova il testo ufficiale.
  1. *Che cos'è un sistema di IA*: la definizione dell'art. 3, il criterio dell'inferenza, esempi dal Comune (sì: smistamento automatico della posta addestrato, chatbot; no: foglio di calcolo, regole fisse).
  2. *Perché una legge sull'IA*: rischi per i diritti, la scelta del regolamento, la piramide del rischio.
  3. *Ciò che è vietato*: le pratiche dell'art. 5 spiegate con esempi (punteggio sociale, manipolazione, riconoscimento delle emozioni sul lavoro, identificazione biometrica in tempo reale).
  4. *L'alto rischio in parole semplici*: che cosa lo rende tale, gli ambiti dell'Allegato III che toccano il Comune; i dettagli al livello medio.
  5. *Chi fa che cosa*: fornitore e deployer; il Comune come deployer.
  6. *Trasparenza verso il cittadino*: art. 50, chatbot e contenuti generati o manipolati.
  7. *Usare l'IA generativa in ufficio*: regole pratiche, dati personali e riservati, errori e "allucinazioni", L. 132/2025 art. 14: l'IA supporta, la persona decide e risponde.
  8. *Chi vigila e quando*: date chiave (divieti dal 2 febbraio 2025, trasparenza dal 2 agosto 2026, alto rischio dal 2 dicembre 2027), AgID e ACN, a chi rivolgersi nel Comune.
- **Durata**: 6 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 2: Medio (responsabili di servizio, RUP)
- **Ingresso**: profilo d'uscita del base (ripasso di 2-3 pagine).
- **Uscita**: classifica un sistema di IA, individua gli obblighi del Comune come deployer, imposta FRIA e registrazione, acquista un sistema con le giuste clausole e motiva i provvedimenti assistiti dall'IA.
- **Obiettivi**: al termine il discente sa:
  1. applicare definizione e ambito (artt. 2-3) a casi limite e individuare quando il Comune diventa fornitore (art. 25);
  2. classificare un sistema secondo l'art. 6 e l'Allegato III, valutando se si applica la deroga dell'art. 6(3) e che cosa comporta (documentazione, registrazione);
  3. elencare e applicare gli obblighi del deployer dell'art. 26 (istruzioni d'uso, sorveglianza umana competente, dati di input, log, informazione di lavoratori e persone interessate) e il diritto alla spiegazione (art. 86);
  4. impostare una valutazione d'impatto sui diritti fondamentali (FRIA, art. 27) e coordinarla con la DPIA del GDPR;
  5. descrivere gli obblighi di registrazione nella banca dati UE per i deployer pubblici;
  6. redigere i requisiti essenziali di un capitolato per l'acquisto di un sistema di IA (documentazione, istruzioni, log, assistenza, dati), alla luce delle linee guida AgID;
  7. motivare un provvedimento adottato con il supporto di un sistema di IA rispettando la L. 132/2025 e i principi della giurisprudenza amministrativa.
- **Capitoli**:
  0. *Ripasso mirato*.
  1. *Definizione e ambito con precisione*: linee guida della Commissione, casi limite, esclusioni dell'art. 2, art. 25.
  2. *Classificare l'alto rischio*: art. 6, Allegato III punto per punto per un Comune, la deroga dell'art. 6(3), profilazione.
  3. *Gli obblighi del Comune come deployer*: art. 26 passo per passo, sorveglianza umana, art. 86.
  4. *FRIA e DPIA*: chi deve farla, contenuti, procedura, notifica, come non fare due volte lo stesso lavoro.
  5. *Registrazione e documentazione*: banca dati UE, che cosa conservare nel fascicolo.
  6. *Acquistare l'IA*: Codice dei contratti, linee guida AgID su adozione e procurement, clausole, verifica del fornitore, IA generativa in contratto.
  7. *Decidere con l'IA*: L. 132/2025 art. 14, motivazione, principi del Consiglio di Stato su decisioni algoritmiche.
  8. *Calendario dopo il Digital Omnibus*: che cosa si applica già e che cosa dal 2027-2030.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 3: Avanzato (segretario, ufficio legale, RTD, DPO, compliance)
- **Ingresso**: profilo d'uscita del medio (ripasso dei soli punti critici).
- **Uscita**: progetta il modello di governance dell'IA del Comune, risolve casi ambigui di qualificazione, valuta responsabilità e rischi di contenzioso, integra AI Act, GDPR e diritto amministrativo.
- **Obiettivi**: al termine il discente sa:
  1. giustificare la qualificazione di casi ambigui (deroga dell'art. 6(3), biometria e polizia locale, sistemi a finalità generale riadattati) con il sillogismo giuridico;
  2. integrare AI Act e GDPR (art. 22, base giuridica, art. 4-bis AI Act sui dati particolari per il controllo dei bias) e risolvere le sovrapposizioni;
  3. progettare il modello organizzativo dell'IA del Comune: inventario dei sistemi, ruoli, policy d'uso, formazione, secondo le linee guida AgID;
  4. valutare i profili di responsabilità (amministrativa, civile, contabile, disciplinare) e il regime sanzionatorio applicabile alle PA;
  5. diagnosticare i vizi di un provvedimento algoritmico e prevederne gli esiti in giudizio;
  6. valutare l'effetto del Digital Omnibus e delle norme transitorie (art. 111, termine del 2 agosto 2030 per i sistemi destinati alle autorità pubbliche) sul piano di adeguamento del Comune;
  7. criticare una FRIA o un capitolato reali individuando lacune ed errori sottili.
- **Capitoli**:
  0. *Ripasso dei punti critici*.
  1. *L'architettura delle fonti*: regolamento, atti delegati e di esecuzione, norme armonizzate, linee guida, Omnibus, L. 132/2025 e decreti attuativi.
  2. *Casi difficili di qualificazione*.
  3. *AI Act e GDPR*.
  4. *La governance dell'IA nel Comune*: modello organizzativo, ruoli (RTD, DPO, responsabili), inventario e policy.
  5. *Vigilanza e sanzioni*: AI Office, AgID e ACN, Garante privacy, art. 99 e PA.
  6. *Responsabilità e contenzioso*: decisione algoritmica davanti al giudice amministrativo.
  7. *Progetto integrato*: dal caso (sistema per assegnare contributi sociali) a FRIA, DPIA, capitolato e policy.
  8. *Questioni aperte e dove aggiornarsi*.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 75% (15/20).

## Fonti
Tutte verificate l'8 dicembre 2026 sui siti ufficiali (EUR-Lex, Normattiva, curia.europa.eu, giustizia-amministrativa.it, agid.gov.it, digital-strategy.ec.europa.eu). L'elenco completo, con i link, è nella sezione Fonti di ciascun libro.
- Regolamento (UE) 2024/1689 (AI Act): http://data.europa.eu/eli/reg/2024/1689/oj. Testo italiano di artt. 26 (par. 1-12), 27, 49(3), 85, 86, 2(11) e 99 controllato su EUR-Lex.
- Regolamento (UE) 2026/1744 (Digital Omnibus sull'IA), dell'8 luglio 2026, GU UE del 24 luglio 2026, in vigore dal 27 luglio 2026: http://data.europa.eu/eli/reg/2026/1744/oj. Controllati sul testo ufficiale: art. 4 riscritto; nuovo art. 4-bis (par. 1 fornitori di alto rischio, par. 2 anche deployer, in via eccezionale); art. 5, lett. b-bis e b-ter (dal 2 dicembre 2026); art. 75(1); art. 111(2) e (4); art. 113 (Allegato III dal 2 dicembre 2027, Allegato I dal 2 agosto 2028).
- Legge 23 settembre 2025, n. 132 (in vigore dal 10 ottobre 2025): artt. 1, 11, 14, 20, 24 e art. 612-quater c.p. controllati su Normattiva.
- D.lgs. 9 settembre 2026, n. 160 (IA nelle attività di polizia; artt. 8-10 su biometria in tempo reale e riconoscimento facciale a posteriori) e d.lgs. 7 ottobre 2026, n. 179 (autorità: AgID notifica, ACN vigilanza e punto di contatto; sanzioni, artt. 19-25; art. 40, competenze del personale pubblico), su Normattiva.
- D.l. 139/2021, art. 9, commi 9-12: sospensione del riconoscimento facciale fino al 31 dicembre 2027; esclusi i trattamenti di polizia con parere favorevole del Garante (comma 12).
- L. 7 gennaio 2026, n. 1: nuova definizione di colpa grave nell'art. 1 della L. 20/1994.
- D.lgs. 36/2023, art. 30 (commi 1-5) controllato su Normattiva.
- AgID, Linee guida per l'adozione dell'IA nella PA, Det. n. 169 del 9 novembre 2026 (art. 71 CAD): quattro macro-aree (classificazione del rischio; modello di adozione PDCA con ISO/IEC 42001; qualità dei dati e sicurezza; codice etico e competenze). Le linee guida su sviluppo e procurement non risultano pubblicate sul sito AgID alla data di verifica.
- Commissione europea: linee guida sulle pratiche vietate (4 febbraio 2025) e sulla definizione di sistema di IA (6 febbraio 2025).
- Consiglio di Stato, sez. VI, n. 2270 dell'8 aprile 2019 e n. 8472 del 13 dicembre 2019, su giustizia-amministrativa.it. La n. 881/2020, non verificata, è stata tolta dal materiale.
- CGUE, C-634/21 SCHUFA (7 dicembre 2023, ECLI:EU:C:2023:957) e C-203/22 Dun & Bradstreet Austria (27 febbraio 2025), su curia.europa.eu.

## Stato
| Livello | Libro | Slide | Test |
|---|---|---|---|
| 1 Base | fatto (44 pp.) | fatto (31 slide, pptx + pdf) | fatto |
| 2 Medio | fatto (49 pp.) | fatto (31 slide, pptx + pdf) | fatto |
| 3 Avanzato | fatto (40 pp.) | fatto (30 slide, pptx + pdf) | fatto |

Piano approvato l'8 dicembre 2026. Corso completato l'8 dicembre 2026; fonti verificate e stile "Aziendale scuro" applicato lo stesso giorno. L'ultima slide di ogni deck è l'elenco delle fonti.

## Punti da verificare
Nessun punto aperto sulle fonti al 8 dicembre 2026. Da monitorare:
- applicazione del d.lgs. 179/2026 alle pubbliche amministrazioni (art. 99, par. 8, AI Act: il decreto non detta regole specifiche per le PA);
- adozione delle linee guida AgID su sviluppo e procurement di IA;
- addendum della Commissione alle linee guida sulle pratiche vietate (lett. b-bis e b-ter), in consultazione fino all'8 gennaio 2027;
- linee guida del Ministro per la pubblica amministrazione sul quadro minimo di competenze (d.lgs. 179/2026, art. 40).
