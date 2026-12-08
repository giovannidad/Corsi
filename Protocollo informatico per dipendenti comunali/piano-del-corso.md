# Piano del corso: il protocollo informatico e la gestione documentale per i dipendenti comunali

Ordinamento: italiano (con richiami al diritto UE: eIDAS e GDPR). Aggiornamento: 8 dicembre 2026.

## Profilo
- **Destinatari**: dipendenti comunali di tutte le aree, senza basi giuridiche né archivistiche.
  - Base: tutto il personale, cioè chiunque riceve, produce o spedisce documenti.
  - Medio: addetti al protocollo e responsabili di servizio (UOR) che assegnano, fascicolano e firmano.
  - Avanzato: responsabile della gestione documentale e vicario, segretario comunale, Responsabile per la transizione al digitale (RTD), responsabile della conservazione.
- **Contesto e scopo**: formazione interna del Comune per registrare, classificare, fascicolare, spedire e conservare i documenti nel rispetto del DPR 445/2000 (TUDA), del CAD (D.Lgs. 82/2005) e delle Linee guida AgID sulla formazione, gestione e conservazione dei documenti informatici.
- **Lingua e taglio**: italiano. Taglio pratico, con i casi tipici di un Comune: PEC in arrivo, istanza online, domanda di concorso, offerta di gara, segnalazione anonima, documento arrivato all'ufficio sbagliato, protocollo bloccato.
- **Autore**: Giovanni D'Addabbo.
- **Stile**: Aziendale scuro (chiave `aziendale_scuro`), lo stesso del corso sull'AI Act.
- **Dimensioni per livello**: libro di 25-40 pagine, 20-30 slide, test di 20 domande. Ogni livello occupa circa una giornata d'aula (6-7 ore).
- **Materiale usato**: nessun materiale dell'utente. Il corso si basa sulle fonti ufficiali elencate sotto. Ogni Comune ha il proprio manuale di gestione documentale: il corso lo indica come riferimento operativo locale.
- **Avvertenza**: il materiale è informazione didattica, non consulenza legale su casi concreti.

## Mappa della materia

```mermaid
graph TD
  FO[Fonti: TUDA, CAD, Linee guida AgID, Codice beni culturali] --> DOC[Documento informatico e analogico]
  FO --> ORG[Organizzazione: AOO, UOR, servizio art. 61, responsabile]
  DOC --> CICLO[Ciclo di vita: formazione, gestione, conservazione]
  CICLO --> ARCH[Archivio corrente, di deposito, storico]
  ORG --> REG[Registrazione di protocollo art. 53]
  DOC --> REG
  REG --> SEG[Segnatura art. 55 e numero art. 57]
  REG --> ESC[Esclusioni e registrazioni particolari]
  REG --> ANN[Annullamento art. 54 ed emergenza art. 63]
  CAN[Canali: PEC, domicilio digitale, istanze art. 65, sportello] --> REG
  CAN --> VAL[Validità: firme elettroniche, art. 20 e art. 47 CAD]
  REG --> CLA[Classificazione e titolario]
  CLA --> FAS[Fascicolo informatico e serie]
  FAS --> ARCH
  DOC --> FORM[Formazione, formati, metadati, copie]
  FORM --> USC[Documenti in uscita e spedizione: PEC, SEND, indici]
  ORG --> MAN[Manuale di gestione documentale]
  MAN --> SIC[Sicurezza e protezione dei dati]
  FAS --> CONS[Conservazione: pacchetti, ruoli, manuale]
  ARCH --> SCARTO[Selezione e scarto, tutela dei beni culturali]
  CONS --> SCARTO
  MAN --> GOV[Governance, audit e contenzioso]
  CONS --> GOV
```

| Concetto | Introdotto | Approfondito |
|---|---|---|
| Fonti (TUDA, CAD, Linee guida AgID) | Base | Avanzato (natura vincolante, abrogazioni, aggiornamenti in corso) |
| Ciclo di vita e tre fasi dell'archivio | Base | Avanzato (trasferimenti, archivio storico) |
| Documento informatico e analogico | Base | Medio (formazione, immodificabilità, metadati, formati) |
| Copie, duplicati, estratti | Base (cenni) | Medio (attestazione di conformità) |
| Registrazione di protocollo e segnatura | Base | Medio (casi pratici, segnatura XML tra AOO) |
| Esclusioni e registrazioni particolari | Base | Medio (registri e repertori del Comune) |
| Annullamento e registro di emergenza | Base (riconoscere) | Medio (procedura) |
| AOO, UOR, servizio art. 61, responsabile | Base (cenni) | Medio; Avanzato (governance) |
| Canali di ingresso e validità delle istanze | Base | Medio (firme elettroniche, art. 65 CAD) |
| Classificazione e titolario | Base | Medio (fascicolazione); Avanzato (aggiornamento del titolario) |
| Fascicolo informatico e serie | Base (cenni) | Medio |
| Spedizione, domicili digitali, SEND | Base (cenni) | Medio |
| Protocollo, privacy e accesso agli atti | Base (regole di prudenza) | Medio; Avanzato |
| Manuale di gestione documentale | Base (saperlo trovare) | Medio (usarlo); Avanzato (progettarlo) |
| Conservazione digitale | Base (perché esiste) | Avanzato |
| Selezione, scarto e tutela archivistica | Base (cenni) | Avanzato |
| Responsabilità e contenzioso | Base (cenni) | Avanzato |

## Livello 1: Base (tutto il personale)
- **Ingresso**: nessuna conoscenza di diritto amministrativo né di archivistica; uso quotidiano di PC, posta elettronica e servizi online.
- **Uscita**: sa perché il protocollo esiste e che valore ha. Riconosce che cosa va protocollato e che cosa no, legge una segnatura e consegna i documenti al protocollo nel modo giusto. Evita gli errori tipici (protocolli "di ufficio", posta istituzionale nella casella personale, dati sensibili nell'oggetto) e sa a chi rivolgersi.
- **Obiettivi**: al termine il discente sa:
  1. spiegare con parole proprie a che cosa serve la registrazione di protocollo (identificazione certa, data, prova, decorrenza dei termini) e perché nel Comune esiste un solo protocollo per ogni AOO;
  2. distinguere documento informatico, documento analogico e documento amministrativo informatico, e originale, copia e duplicato, con un esempio ciascuno;
  3. stabilire, per un elenco di documenti ricevuti o prodotti, quali vanno protocollati, quali sono esclusi e quali vanno in una registrazione particolare (art. 53, c. 5 TUDA);
  4. riconoscere gli elementi obbligatori della registrazione (art. 53, c. 1) e della segnatura (art. 55) su un documento protocollato;
  5. descrivere i canali di ingresso di un Comune (PEC, domicilio digitale, istanze online, sportello, posta ordinaria) e che cosa fare quando un documento arriva all'ufficio o alla casella sbagliata;
  6. spiegare la classificazione secondo il titolario e la fascicolazione con un esempio tratto dal titolario dei Comuni;
  7. applicare le regole di prudenza su errori e riservatezza: non correggere un dato immodificabile ma chiederne l'annullamento, scrivere oggetti senza dati non necessari, sapere quando si usa il registro di emergenza.
- **Capitoli**:
  0. *Le fonti in due pagine*: TUDA, CAD e Linee guida AgID (vincolanti, applicate dal 1° gennaio 2022). Dove trovarle e dove trovare il manuale del proprio Comune.
  1. *Perché si protocolla*: valore giuridico e probatorio, data certa, termini del procedimento, trasparenza; l'archivio come memoria e come bene culturale.
  2. *Il documento*: informatico e analogico, documento amministrativo, originale, copia, duplicato; il ciclo di vita e le tre fasi dell'archivio.
  3. *Che cosa si protocolla*: obbligo e esclusioni dell'art. 53, c. 5; registrazioni particolari (delibere, determine, contratti); un solo protocollo per AOO, nessun protocollo di settore.
  4. *Leggere una registrazione*: numero di sette cifre annuale, data, mittente o destinatario, oggetto, impronta; segnatura; registro giornaliero.
  5. *Da dove arrivano i documenti*: PEC e domicilio digitale, istanze online, sportello, posta, email ordinaria; documenti arrivati all'ufficio sbagliato.
  6. *Classificare e fascicolare*: il titolario dei Comuni, il fascicolo, l'assegnazione all'ufficio responsabile.
  7. *Errori, riservatezza e buone pratiche*: annullamento, registro di emergenza, oggetto e dati personali, a chi chiedere; dieci regole d'oro.
- **Durata**: 6 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 2: Medio (addetti al protocollo, responsabili di servizio)
- **Ingresso**: profilo d'uscita del base (ripasso di 2-3 pagine).
- **Uscita**: registra correttamente i casi tipici e difficili, verifica la validità di un'istanza e di una firma, forma documenti in uscita validi con i metadati giusti, fascicola secondo il titolario, sceglie il canale di spedizione corretto e applica le procedure di annullamento e di emergenza del manuale.
- **Obiettivi**: al termine il discente sa:
  1. descrivere l'organizzazione documentale del Comune (AOO, UOR, servizio dell'art. 61, responsabile della gestione documentale e vicario) e trovare nel manuale la regola che risolve un caso;
  2. applicare la procedura di registrazione a casi pratici: più destinatari, allegati, documenti non firmati o anonimi, offerte di gara, domande di concorso, documenti pervenuti per errore, comunicazioni tra PA con segnatura (allegato 6);
  3. applicare le procedure di annullamento (art. 54 TUDA e Linee guida) e del registro di emergenza (art. 63), distinguendo i dati modificabili (assegnazione e classificazione) da quelli immodificabili;
  4. valutare la validità di un'istanza telematica (art. 65 CAD) e di una comunicazione tra PA (art. 47 CAD) e distinguere i tipi di firma elettronica con i relativi effetti (art. 20, c. 1-bis CAD);
  5. formare un documento informatico in uscita conforme: modalità di formazione, immodificabilità, formati dell'allegato 2, metadati dell'allegato 5, copie con attestazione di conformità;
  6. fascicolare secondo il titolario e costruire un fascicolo informatico completo (art. 41 CAD), distinguendo fascicoli e serie;
  7. scegliere il canale di spedizione e il domicilio digitale corretti (IPA, INI-PEC, INAD, SEND) e gestire una richiesta di accesso che riguarda documenti protocollati, nel rispetto della protezione dei dati.
- **Capitoli**:
  0. *Ripasso mirato*.
  1. *L'organizzazione documentale del Comune*: AOO, UOR, servizio e responsabile, manuale di gestione documentale: come si legge.
  2. *Registrare: la procedura e i casi pratici*: passo per passo; casi tipici e difficili; interoperabilità tra AOO e segnatura XML.
  3. *Quando qualcosa va storto*: annullamento e modifica, registro di emergenza e recupero dei dati, registri particolari.
  4. *Validità dei documenti in arrivo*: firme elettroniche, istanze telematiche, comunicazioni tra PA, verifica della firma.
  5. *Produrre documenti informatici*: formazione, immodificabilità, formati, metadati, copie, duplicati ed estratti.
  6. *Il fascicolo informatico*: titolario in pratica, fascicoli e serie, metadati delle aggregazioni, chiusura e trasferimento.
  7. *Spedire, notificare e dare accesso*: PEC e domicili digitali, indici IPA, INI-PEC e INAD, SEND; accesso documentale e civico; dati personali nel protocollo.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 3: Avanzato (responsabile della gestione documentale, segretario, RTD, responsabile della conservazione)
- **Ingresso**: profilo d'uscita del medio (ripasso dei soli punti critici).
- **Uscita**: governa il sistema documentale del Comune. Progetta e aggiorna il manuale di gestione, imposta la conservazione digitale e il rapporto con il conservatore, gestisce selezione e scarto, risolve casi ambigui con il sillogismo giuridico e valuta conformità e rischi di responsabilità.
- **Obiettivi**: al termine il discente sa:
  1. ricostruire la gerarchia e la vigenza delle fonti (natura vincolante delle Linee guida, disposizioni salvate del DPCM 3 dicembre 2013, art. 48 CAD e passaggio dalla PEC ai servizi di recapito qualificati) e valutarne l'impatto sul Comune;
  2. progettare o revisionare il manuale di gestione documentale con tutti i contenuti richiesti dalle Linee guida (par. 3.5), compreso il piano della sicurezza, e il percorso di adozione e pubblicazione;
  3. progettare il processo di conservazione (pacchetti di versamento, di archiviazione e di distribuzione; ruoli; manuale di conservazione) e valutare un contratto con un conservatore esterno;
  4. impostare una procedura di selezione e scarto conforme al Codice dei beni culturali e al piano di conservazione, con le autorizzazioni necessarie;
  5. diagnosticare i vizi di un caso ambiguo (data di ricezione e decorrenza dei termini, protocollo differito, documento ricevuto su casella non istituzionale, registrazione falsa o alterata) e motivarne la soluzione;
  6. valutare i profili di responsabilità (dirigenziale, disciplinare, penale, erariale) legati alla gestione documentale;
  7. condurre un audit di conformità del sistema documentale con una check-list e definire un piano di miglioramento.
- **Capitoli**:
  0. *Ripasso dei punti critici*.
  1. *L'architettura delle fonti*: TUDA, CAD, Linee guida e allegati, DPCM salvati, eIDAS, Codice dei beni culturali, GDPR; aggiornamenti in corso.
  2. *Governare il sistema*: ruoli e intese (responsabile della gestione, RTD, DPO, responsabile della conservazione), progettazione del manuale, piano della sicurezza.
  3. *La conservazione digitale*: sistema, pacchetti, processo, ruoli, manuale, affidamento esterno, verifiche periodiche.
  4. *Selezione, scarto e tutela*: archivio pubblico come bene culturale, piano di conservazione, autorizzazione allo scarto, archivio storico.
  5. *Casi difficili*: termini e data di ricezione, protocollo differito, canali non istituzionali, documenti riservati, interoperabilità tra piattaforme.
  6. *Responsabilità e contenzioso*.
  7. *Audit e progetto*: check-list di conformità, indicatori, piano di miglioramento; caso integrato dal titolario allo scarto.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 75% (15/20).

## Fonti
Verificate l'8 dicembre 2026, salvo dove indicato.
- **DPR 28 dicembre 2000, n. 445 (TUDA)**, su Normattiva, aggiornamento al 4 febbraio 2026. Ho controllato il testo degli artt. 50, 53, 54, 55, 56, 57, 61, 62, 63, 64, 67, 68 e 69.
- **D.Lgs. 7 marzo 2005, n. 82 (CAD)**, su Normattiva, aggiornamento al 22 ottobre 2026. Ho controllato il testo degli artt. 6-bis, 6-ter (in vigore dal 21 aprile 2026), 6-quater, 20, 40, 40-bis, 43, 44, 47, 48, 65 e 71. Artt. 3-bis (cc. 4, 4-bis, 4-quinquies) e 41 (cc. 2 e 2-ter) ricontrollati su Normattiva l'8 dicembre 2026: il contenuto usato nei libri corrisponde. Al c. 2 dell'art. 41 la formula "da chiunque formati" va letta come "soggetti giuridici" (D.Lgs. 179/2016), nota aggiunta nel libro del livello medio.
- **AgID, Linee guida sulla formazione, gestione e conservazione dei documenti informatici** (testo con le modifiche del 2021, applicate dal 1° gennaio 2022), copia ufficiale sul portale trasparenza AgID. Ho letto l'intero testo: abrogazioni (salvi gli artt. 2 c. 1, 6, 9, 18 cc. 1 e 5, 20 e 21 del DPCM 3 dicembre 2013 sul protocollo), allegati 1-6, par. 2.1.1, cap. 3 (AOO, responsabile, manuale, registrazione, annullamento, registro giornaliero da trasmettere in conservazione entro la giornata lavorativa successiva), cap. 4 (conservazione, ruoli, pacchetti, scarto).
- **AgID**: provvedimento n. 11/2026 (20 gennaio 2026), che istituisce un gruppo di lavoro per aggiornare le Linee guida e il Regolamento sulla conservazione. Alla data del piano non risulta pubblicata una nuova versione.
- **Piano triennale per l'informatica nella PA 2024-2026, aggiornamento 2026**: obiettivo 3.3 su formazione, gestione e conservazione dei documenti informatici.
- **Piano di classificazione (titolario) e Piano di conservazione per gli archivi dei Comuni italiani**, seconda edizione, dicembre 2005 (gruppo di lavoro della Direzione generale degli archivi), pubblicati da AgID e dalle Soprintendenze archivistiche. Non risulta un'edizione successiva.
- **D.Lgs. 42/2004 (Codice dei beni culturali)**: art. 21, c. 1, lett. d (scarto soggetto ad autorizzazione), riportato nelle Linee guida. Verificati anche gli artt. 10, c. 2, lett. b, e 30 (archivio storico: affari esauriti da oltre quarant'anni, in sezioni separate).
- **Art. 26 D.L. 76/2020** (piattaforma SEND, gestita da PagoPA S.p.A.): commi 1-10 verificati su Normattiva (aggiornamento al 28 febbraio 2026).
- **Regolamento (UE) 910/2014 (eIDAS)** e **Regolamento (UE) 2016/679 (GDPR)**, su EUR-Lex.
- **Giurisprudenza**: Cass. pen. n. 8684 del 26 febbraio 2004, massima su avvocato.it (registro di protocollo atto di fede privilegiata; falsa data di ricezione con il timbro = art. 476 c.p.), citata nel livello avanzato. Non verificate e non citate: Cass. pen. Sez. V n. 10675/2023 (pagina non accessibile) e Cass. ord. n. 14500/2026 (riportata solo da un articolo divulgativo).
- **Schema di d.lgs. di revisione del CAD** (CdM 25 novembre 2026, esame preliminare, art. 11 L. 167/2025): letti solo comunicato e sintesi di stampa ([Diritto e Giustizia](https://www.dirittoegiustizia.it/dettaglio/16750280/codice-dellamministrazione-digitale-via-libera-del-governo-alle-modifiche-su-spid-it-wallet-e-cybersicurezza), [Agenda Digitale](https://www.agendadigitale.eu/cittadinanza-digitale/nuovo-codice-dellamministrazione-digitale-cosa-prevede-la-riforma-punto-per-punto/)).
- Altre fonti consultate: [AgID, monitoraggio dell'attuazione delle Linee guida](https://www.agid.gov.it/it/notizie/attuazione-delle-linee-guida-sulla-gestione-documentale-continua-la-raccolta-dei-dati); [Portale trasparenza AgID, gruppo di lavoro 2026](https://trasparenza.agid.gov.it/page/103/details/5529/istituzione-di-un-gruppo-di-lavoro-per-laggiornamento-delle-linee-guida-per-la-formazione-gestione-e-conservazione-dei-documenti-informatici-e-del-regolamento-sui-criteri-per-la-fornitura-dei-servizi-di-conservazione-dei-documenti-informatici.html); [Piano triennale, aggiornamento 2026](https://docs.italia.it/italia/piano-triennale-ict/pianotriennale-ict-doc/it/2024-2026-agg-2026/capitolo-3_servizi/formazione-gestione-e-conservazione-dei-documenti-informatici.html); [Titolario per i Comuni, edizione 2005](https://www.agid.gov.it/sites/default/files/repository_files/documenti_indirizzo/titolario_per_i_comuni.pdf); [Piano di conservazione per i Comuni](https://www.agid.gov.it/sites/default/files/repository_files/documenti_indirizzo/piano_conservazione_-_massimario_scarto_comuni.pdf).

## Stato
| Livello | Libro | Slide | Test |
|---|---|---|---|
| 1 Base | fatto (37 pp.) | fatto (31 slide) | fatto |
| 2 Medio | fatto (40 pp.) | fatto (30 slide) | fatto |
| 3 Avanzato | fatto (37 pp.) | fatto (30 slide) | fatto |

Piano approvato e corso completato l'8 dicembre 2026; PDF controllati, deck senza avvisi. Pubblicato l'8 dicembre 2026 nel repository GitHub `giovannidad/Corsi`, cartella "Protocollo informatico per dipendenti comunali" (commit 76db575). 

## Punti da verificare
Ricontrollati l'8 dicembre 2026.
- **Art. 48 CAD**: ancora vigente. La sua abrogazione dipende da un DPCM sul passaggio ai servizi di recapito certificato qualificati (REM, conformi a eIDAS), che non risulta adottato.
- **Schema di decreto legislativo che modifica il CAD** (CdM 25 novembre 2026, esame preliminare): le sintesi parlano di eIDAS, SPID, IT-Wallet, ripartizione AgID/ACN, PEC qualificata e SEND; trasmesso al Parlamento per i pareri. Testo non disponibile: da monitorare fino alla Gazzetta Ufficiale e poi aggiornare i libri.
- **Nuova versione delle Linee guida AgID**: gruppo di lavoro attivo dal gennaio 2026; nessuna consultazione o nuova versione pubblicata.
- **Giurisprudenza penale**: citata solo Cass. pen. 8684/2004 dalla massima; leggere la sentenza prima di richiamarla in un atto.
- **Art. 26 D.L. 76/2020 (SEND)**: commi 1-10 verificati sul testo; commi 11-22-bis solo in sintesi.
