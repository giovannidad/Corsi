# Piano del corso: diritto tributario per il personale dell'Agenzia delle Entrate

Ordinamento: italiano, con i profili di diritto UE e internazionale necessari. Aggiornamento: 8 dicembre 2026.

## Profilo
- **Destinatari**: dipendenti dell'Agenzia delle Entrate, soprattutto funzionari, con laurea in giurisprudenza, economia o scienze politiche oppure con esperienza d'ufficio equivalente. Il livello base **non parte da zero**: presuppone le basi di diritto pubblico, amministrativo e privato e una cultura economica generale, ma non una conoscenza specialistica del diritto tributario.
  - Base: neoassunti e personale che passa ad attività tributarie (front office, servizi al contribuente, assistenza, controlli automatizzati).
  - Medio: funzionari delle aree controlli, accertamento, riscossione, rimborsi e contenzioso di primo livello.
  - Avanzato: funzionari esperti, team leader e capi team, personale delle grandi imprese, dell'area legale e del contenzioso, e chi si prepara a progressioni o incarichi di responsabilità.
- **Contesto e scopo**: formazione interna. Lo scopo è dare una padronanza solida e operativa della materia, aggiornata alla riforma fiscale (L. 111/2023 e decreti attuativi) e ai testi unici applicabili dal 1° gennaio 2027.
- **Lingua e taglio**: italiano. Taglio bilanciato con prevalenza pratica: norma, ratio, prassi dell'Agenzia, giurisprudenza (Cassazione, Corte costituzionale, CGUE) e casi d'ufficio risolti con il sillogismo giuridico.
- **Autore**: Giovanni D'Addabbo.
- **Stile**: Aziendale scuro (chiave `aziendale_scuro`), lo stesso dei corsi sull'AI Act e sul GDPR. Come in quei corsi produco anche `slide.pdf`, e l'ultima slide di ogni deck elenca le fonti.
- **Dimensioni per livello**: libro di 25-40 pagine, 20-30 slide, test di 20 domande; circa una giornata d'aula (6-7 ore).
- **Materiale usato**: nessun materiale dell'utente. Il corso si basa sulle fonti ufficiali elencate sotto.
- **Avvertenza**: il materiale è informazione didattica. Non sostituisce le circolari, le istruzioni operative e le direttive interne dell'Agenzia, che prevalgono per l'attività d'ufficio.

### Scelta sulle citazioni: il passaggio ai testi unici
Dal **1° gennaio 2027** si applicano otto testi unici (art. 21 L. 111/2023) che riordinano quasi tutta la normativa tributaria: sanzioni, tributi erariali minori, giustizia tributaria, versamenti e riscossione, registro, IVA, imposte sui redditi, adempimenti e accertamento. Il corso sarà erogato a cavallo di questa data. Per questo ogni norma viene citata **con doppio riferimento**, prima il testo unico e poi la fonte storica (es. «art. X TU adempimenti e accertamento, già art. 36-bis D.P.R. 600/1973»). La fonte storica resta indispensabile per gli atti e i periodi d'imposta precedenti, per la giurisprudenza e per la prassi. Durante la scrittura verifico ogni numero di articolo dei testi unici sul testo ufficiale e sulle tavole di corrispondenza; quelli che non riesco a verificare li segnalo. Ogni libro avrà in appendice una **tavola di raccordo** con gli articoli citati.

## Mappa della materia

```mermaid
graph TD
  COST[Costituzione: artt. 23, 53, 3, 97; diritto UE] --> FON[Fonti, testi unici, Statuto del contribuente]
  FON --> TRIB[Tributo: imposta, tassa, contributo; elementi strutturali]
  TRIB --> SOG[Soggetti: contribuente, sostituto, responsabile, coobbligati]
  TRIB --> IMP[Imposte principali: IRPEF, IRES, IRAP, IVA, registro, successioni]
  FON --> STAT[Statuto: affidamento, buona fede, informazione, interpello]
  IMP --> ADE[Adempimenti: dichiarazione, versamento, compensazione]
  ADE --> CAUT[Controlli automatizzati e formali]
  CAUT --> IST[Poteri istruttori e garanzie del verificato]
  STAT --> CONTR[Contraddittorio preventivo e motivazione]
  IST --> ACC[Metodi e termini di accertamento]
  CONTR --> ACC
  ACC --> INV[Invalidità degli atti e autotutela]
  ACC --> DEF[Adesione, acquiescenza, ravvedimento, CPB]
  ACC --> SAN[Sanzioni amministrative]
  ACC --> RIS[Riscossione: avviso esecutivo, ruolo, rateazione]
  INV --> PROC[Processo tributario]
  DEF --> PROC
  SAN --> PEN[Reati tributari e doppio binario]
  ACC --> ABU[Abuso del diritto ed elusione]
  IMP --> INT[Fiscalità internazionale e IVA comunitaria]
  ABU --> COLL[Adempimento collaborativo e compliance]
  PROC --> CASI[Casi complessi e questioni aperte]
  PEN --> CASI
  INT --> CASI
```

| Concetto | Introdotto | Approfondito |
|---|---|---|
| Principi costituzionali (riserva di legge, capacità contributiva, progressività) | Base | Avanzato (giurisprudenza costituzionale) |
| Fonti, testi unici, efficacia nel tempo e nello spazio | Base | Avanzato (codice tributario, diritto UE) |
| Tributo e suoi elementi; imposta, tassa, contributo | Base | - |
| Soggetti passivi, sostituto e responsabile d'imposta | Base | Medio (responsabilità nelle sanzioni e nella riscossione) |
| Statuto del contribuente: principi, affidamento, informazione | Base | Medio (contraddittorio, invalidità, autotutela) |
| Interpello e consulenza giuridica | Base (riconoscere i tipi) | Medio (effetti, gestione) |
| IRPEF, IRES, IRAP: struttura | Base | Avanzato (residenza e redditi transnazionali) |
| IVA: presupposti, rivalsa, detrazione | Base | Avanzato (frodi, buona fede, CGUE) |
| Registro, successioni e donazioni, bollo | Base | - |
| Dichiarazioni, versamenti, compensazioni | Base | Medio (compensazioni indebite) |
| Controlli automatizzati e formali | Base | Medio (rapporto con l'accertamento) |
| Poteri istruttori e garanzie del verificato | Medio | Avanzato (prove illegittimamente acquisite) |
| Contraddittorio preventivo, motivazione, divieto di bis in idem | Medio | Avanzato (vizi e giurisprudenza) |
| Metodi e termini di accertamento | Medio | Avanzato (presunzioni e onere della prova) |
| Invalidità degli atti e autotutela | Medio | Avanzato (impugnabilità del diniego) |
| Strumenti deflativi (adesione, acquiescenza, ravvedimento) e CPB | Medio | Avanzato (compliance) |
| Sanzioni amministrative (riforma D.Lgs. 87/2024) | Medio | Avanzato (rapporti con le sanzioni penali) |
| Riscossione | Medio | - |
| Processo tributario | Avanzato (nel medio solo cenni: impugnabilità e termini) | - |
| Abuso del diritto ed elusione | Avanzato | - |
| Reati tributari e doppio binario | Avanzato | - |
| Fiscalità internazionale | Avanzato | - |
| Adempimento collaborativo | Medio (cenni) | Avanzato |

## Livello 1: Base (neoassunti, servizi al contribuente, controlli automatizzati)
- **Ingresso**: basi di diritto pubblico, amministrativo e privato (gerarchia delle fonti, atto e procedimento amministrativo, obbligazioni) e cultura economica generale. Nessuna conoscenza specialistica di diritto tributario.
- **Uscita**: inquadra un tributo nei principi costituzionali e nelle fonti, ne individua gli elementi strutturali, conosce l'impianto delle imposte principali e gli obblighi del contribuente, applica i principi dello Statuto nel rapporto con il cittadino e sa leggere un esito dei controlli automatizzati e formali.
- **Obiettivi**: al termine il discente sa:
  1. qualificare un prelievo come imposta, tassa o contributo e individuarne presupposto, base imponibile, aliquota e soggetto passivo;
  2. spiegare, con un esempio, la portata degli artt. 23 e 53 Cost. e valutare se una norma rispetta riserva di legge e capacità contributiva in un caso semplice;
  3. individuare la norma applicabile a un caso tenendo conto della gerarchia delle fonti, dell'efficacia nel tempo (art. 3 dello Statuto) e del passaggio ai testi unici;
  4. distinguere contribuente, sostituto d'imposta, responsabile d'imposta e coobbligato solidale in un caso concreto;
  5. descrivere la struttura di IRPEF, IRES, IRAP e IVA e collocare un reddito o un'operazione nella categoria corretta;
  6. applicare i principi di collaborazione, buona fede e tutela dell'affidamento (art. 10 dello Statuto) a una situazione di front office, e riconoscere quando indirizzare il contribuente verso un interpello;
  7. distinguere liquidazione automatica e controllo formale della dichiarazione e spiegarne gli esiti al contribuente.
- **Capitoli**:
  0. *Come si leggono le norme tributarie dal 2027*: gli otto testi unici, la tavola di raccordo, dove trovare i testi ufficiali (Normattiva, banca dati DeF).
  1. *Il tributo*: nozione, imposta, tassa e contributo; elementi strutturali; tributi erariali e locali.
  2. *I principi costituzionali e il diritto UE*: riserva di legge (art. 23), capacità contributiva e progressività (art. 53), uguaglianza, buon andamento, art. 75; vincoli UE (armonizzazione IVA, libertà fondamentali, aiuti di Stato).
  3. *Le fonti e la loro efficacia*: leggi, decreti legislativi, testi unici e futuro codice; lo Statuto come insieme di principi generali; la prassi dell'Agenzia (circolari, risoluzioni, risposte a interpello) e il suo valore; efficacia nel tempo e nello spazio.
  4. *I soggetti del rapporto tributario*: soggettività passiva, sostituzione e ritenute, responsabile d'imposta, solidarietà; domicilio fiscale e residenza in prima approssimazione.
  5. *Lo Statuto del contribuente*: chiarezza, informazione, conoscenza degli atti, affidamento e buona fede, interpello e consulenza giuridica, Garante nazionale del contribuente.
  6. *Le imposte sui redditi*: IRPEF (categorie di reddito, oneri, detrazioni, aliquote vigenti), IRES (reddito d'impresa e principio di derivazione), IRAP in sintesi.
  7. *L'IVA*: presupposti soggettivo, oggettivo e territoriale; operazioni imponibili, non imponibili, esenti ed escluse; rivalsa, detrazione e neutralità; fatturazione elettronica e corrispettivi telematici.
  8. *Le altre imposte indirette*: registro, successioni e donazioni, bollo, ipotecarie e catastali, in sintesi.
  9. *Adempimenti e controlli automatizzati*: dichiarazioni, versamenti, F24 e compensazioni; liquidazione automatica e controllo formale; comunicazione di irregolarità e avviso bonario; cenni all'accertamento (ripreso al livello medio).
- **Durata**: 6-7 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 2: Medio (controlli, accertamento, riscossione, rimborsi)
- **Ingresso**: profilo d'uscita del base (ripasso di 2-3 pagine).
- **Uscita**: imposta e conduce un'istruttoria nel rispetto delle garanzie, sceglie e motiva il metodo di accertamento, gestisce il contraddittorio preventivo e l'adesione, qualifica le violazioni e determina le sanzioni, gestisce autotutela e riscossione.
- **Obiettivi**: al termine il discente sa:
  1. applicare le regole su accessi, ispezioni e verifiche, questionari e indagini finanziarie, rispettando le garanzie del contribuente sottoposto a verifica (art. 12 dello Statuto);
  2. condurre il contraddittorio preventivo (art. 6-bis dello Statuto): individuare quando è obbligatorio e quando è escluso, redigere lo schema d'atto, rispettare i termini, motivare sulle osservazioni;
  3. scegliere tra accertamento analitico, analitico-induttivo, induttivo e sintetico, motivare la scelta e controllare i requisiti delle presunzioni;
  4. calcolare i termini di decadenza dell'accertamento ai fini delle imposte sui redditi e dell'IVA in un caso concreto;
  5. qualificare un vizio dell'atto (annullabilità, nullità, vizi formali e procedimentali) e decidere fra autotutela obbligatoria e facoltativa;
  6. gestire un procedimento di accertamento con adesione e confrontarlo con acquiescenza, ravvedimento operoso e concordato preventivo biennale;
  7. qualificare le principali violazioni e determinare la sanzione applicabile dopo il D.Lgs. 87/2024 (dichiarazione omessa e infedele, omesso versamento, indebita compensazione), con cumulo e riduzioni;
  8. descrivere il percorso della riscossione (avviso esecutivo, ruolo, cartella, rateazione, discarico) e individuare l'atto da impugnare e il termine.
- **Capitoli**:
  0. *Ripasso mirato*.
  1. *I poteri istruttori*: accessi, ispezioni e verifiche, inviti e questionari, indagini finanziarie, banche dati e analisi del rischio; processo verbale di constatazione; garanzie del verificato.
  2. *Il contraddittorio preventivo e le regole sull'atto*: art. 6-bis dello Statuto e atti esclusi, schema d'atto e osservazioni, motivazione (art. 7), divieto di bis in idem (art. 9-bis).
  3. *I metodi di accertamento*: analitico, analitico-induttivo, induttivo, sintetico; presunzioni; ISA; accertamento IVA; accertamento parziale; termini di decadenza.
  4. *Invalidità e autotutela*: annullabilità, nullità e vizi non invalidanti (artt. 7-bis-7-quinquies dello Statuto); autotutela obbligatoria e facoltativa (artt. 10-quater e 10-quinquies).
  5. *Gli strumenti deflativi*: accertamento con adesione, acquiescenza, ravvedimento operoso; concordato preventivo biennale e adempimento collaborativo in sintesi.
  6. *Le sanzioni amministrative*: principi (legalità, colpevolezza, personalità), riforma del 2024 e proporzionalità, principali violazioni, concorso e continuazione, responsabilità per le società.
  7. *La riscossione*: avviso esecutivo, ruolo e cartella, Agenzia delle Entrate-Riscossione, rateazione, sospensione, discarico automatico, rimborsi.
  8. *Casi d'ufficio guidati*: dalla segnalazione all'atto, passo per passo.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 3: Avanzato (funzionari esperti, grandi imprese, legale e contenzioso)
- **Ingresso**: profilo d'uscita del medio (ripasso dei soli punti critici).
- **Uscita**: difende un atto in giudizio e ne valuta la tenuta, ripartisce l'onere della prova, contesta l'abuso del diritto, coordina procedimento tributario e penale, affronta i casi internazionali e IVA complessi, governa i rapporti di compliance con i grandi contribuenti.
- **Obiettivi**: al termine il discente sa:
  1. valutare la tenuta di un atto nel processo tributario: giurisdizione, atti impugnabili, termini, prova testimoniale scritta, tutela cautelare, impugnazioni, conciliazione;
  2. giustificare la ripartizione dell'onere della prova dopo l'art. 7, comma 5-bis, D.Lgs. 546/1992, distinguendo i casi in cui operano le presunzioni legali;
  3. diagnosticare in un caso complesso se ricorre abuso del diritto (art. 10-bis dello Statuto), evasione, simulazione o legittimo risparmio d'imposta, e applicare la procedura corretta;
  4. valutare i rapporti tra procedimento tributario e penale (D.Lgs. 74/2000): soglie, doppio binario, ne bis in idem (CEDU), efficacia della sentenza penale nel processo tributario;
  5. risolvere un caso di fiscalità internazionale: residenza, stabile organizzazione, convenzioni contro le doppie imposizioni, prezzi di trasferimento, scambio di informazioni;
  6. valutare la detrazione IVA in presenza di operazioni inesistenti o di frodi (buona fede e diligenza secondo la CGUE) e calcolare le conseguenze per le parti;
  7. valutare i regimi di compliance (adempimento collaborativo, concordato preventivo biennale) e i profili di responsabilità del funzionario (disciplinare, erariale, penale);
  8. criticare una soluzione o un orientamento su una questione aperta, motivando con le fonti.
- **Capitoli**:
  0. *Ripasso dei punti critici*.
  1. *Il processo tributario*: organi e giurisdizione, atti impugnabili, ricorso e costituzione, giudice monocratico, prova, cautela, appello, Cassazione, giudicato, conciliazione; l'Ufficio in giudizio.
  2. *La prova*: onere della prova dopo il 2022, presunzioni legali e semplici, prove illegittimamente acquisite.
  3. *Abuso del diritto ed elusione*: art. 10-bis dello Statuto, procedura, rapporti con la simulazione e con le norme antielusive specifiche, giurisprudenza della CGUE.
  4. *Reati tributari e doppio binario*: fattispecie principali del D.Lgs. 74/2000, soglie, cause di non punibilità, ne bis in idem, efficacia del giudicato penale (art. 21-bis), confisca.
  5. *Fiscalità internazionale*: residenza dopo il D.Lgs. 209/2023, stabile organizzazione, convenzioni e modello OCSE, transfer pricing, CFC, imposta minima globale in sintesi, scambio di informazioni e direttive DAC.
  6. *IVA avanzata*: operazioni inesistenti, frodi carosello, buona fede e diligenza, reverse charge, rimborsi IVA.
  7. *Compliance e responsabilità*: adempimento collaborativo e tax control framework, CPB, ruolo dell'Agenzia, responsabilità del funzionario.
  8. *Questioni aperte e casi complessi*: casi integrati e indicazioni su dove aggiornarsi.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 75% (15/20).

## Fonti
Fonti di riferimento, da verificare sul testo vigente (Normattiva, Gazzetta Ufficiale, banca dati DeF del MEF, agenziaentrate.gov.it, cortecostituzionale.it, italgiure.giustizia.it, curia.europa.eu) durante la scrittura di ciascun libro. L'elenco completo, con i link, sarà nella sezione Fonti di ciascun libro.
- Costituzione, artt. 3, 23, 53, 75, 97.
- L. 9 agosto 2023, n. 111 (delega per la riforma fiscale); L. 8 agosto 2025, n. 120 (proroga dei termini: delega attuativa al 29 agosto 2026, testi unici al 31 dicembre 2026; correttivi fino al 29 agosto 2028). La documentazione della Camera riporta anche la data del 24 agosto 2026: da verificare sul testo della legge.
- L. 27 luglio 2000, n. 212 (Statuto dei diritti del contribuente), come modificato dal D.Lgs. 30 dicembre 2023, n. 219 e dai correttivi successivi.
- Decreti attuativi della delega, tra cui: D.Lgs. 209/2023 (fiscalità internazionale); 216/2023 (IRPEF); 219/2023 (Statuto); 220/2023 (contenzioso); 221/2023 (adempimento collaborativo); 1/2024 (adempimenti); 13/2024 (accertamento e concordato preventivo biennale); 87/2024 (sanzioni); 110/2024 (riscossione); 108/2024 e 81/2025 (correttivi); D.Lgs. 7 agosto 2026, n. 148 (correttivo "omnibus": estremi di pubblicazione da verificare). Il D.Lgs. 192/2025, indicato da alcune fonti come correttivo su Statuto, autotutela e interpello, è da verificare.
- Testi unici (art. 21 L. 111/2023), applicabili dal 1° gennaio 2027:
  - D.Lgs. 5 novembre 2024, n. 173 (sanzioni tributarie amministrative e penali);
  - D.Lgs. 5 novembre 2024, n. 174 (tributi erariali minori);
  - D.Lgs. 14 novembre 2024, n. 175 (giustizia tributaria);
  - D.Lgs. 24 marzo 2025, n. 33 (versamenti e riscossione);
  - D.Lgs. 1° agosto 2025, n. 123 (registro e altri tributi indiretti);
  - D.Lgs. 19 gennaio 2026, n. 10 (IVA; art. 171);
  - D.Lgs. 19 giugno 2026, n. 117 (imposte sui redditi; art. 377);
  - D.Lgs. 5 agosto 2026, n. 141 (adempimenti e accertamento; art. 368).
  
  Per i primi cinque l'applicazione è stata rinviata dal 1° gennaio 2026 al 1° gennaio 2027 dall'art. 4, commi 1-5, del D.L. 200/2025 (Milleproroghe): da verificare sul testo convertito.
- Fonti storiche, valide per i periodi precedenti e come riferimento per giurisprudenza e prassi: D.P.R. 917/1986 (TUIR), D.P.R. 633/1972 (IVA), D.P.R. 600/1973 (accertamento), D.P.R. 602/1973 (riscossione), D.P.R. 131/1986 (registro), D.Lgs. 346/1990 (successioni), D.Lgs. 241/1997 (versamenti), D.Lgs. 446/1997 (IRAP), D.Lgs. 218/1997 (adesione), D.Lgs. 471 e 472/1997 (sanzioni), D.Lgs. 74/2000 (reati), D.Lgs. 546/1992 (processo), L. 130/2022 (riforma della giustizia tributaria).
- Direttiva 2006/112/CE (sistema comune IVA); modello OCSE di convenzione e linee guida OCSE sui prezzi di trasferimento.
- Giurisprudenza: cito solo le pronunce di cui avrò verificato gli estremi sui siti ufficiali (Corte costituzionale, Cassazione, CGUE, Corte EDU).
- Prassi: circolari e risoluzioni dell'Agenzia delle Entrate citate solo con estremi verificati su agenziaentrate.gov.it.

Fonti consultate per questo piano:
- Camera dei deputati, Documentazione parlamentare, *La riforma fiscale*: https://temi.camera.it/leg19/temi/la-riforma-fiscale.html
- FiscoOggi, *In Gazzetta il nuovo testo unico Iva*: https://www.fiscooggi.it/portale/-/in-gazzetta-il-nuovo-testo-unico-iva
- Banca dati DeF, D.Lgs. 5 agosto 2026, n. 141: https://def.finanze.it/DocTribFrontend/getAttoNormativoDetail.do?ACTION=getSommario&id=%7B10EBB3A0-0000-C410-AA55-22336C422EC6%7D
- Gruppo Delfino, *Rinvio dell'entrata in vigore di testi unici tributari*: https://www.gruppodelfino.it/news/rinvio-dellentrata-in-vigore-di-testi-unici-tributari/

## Stato
| Livello | Libro | Slide | Test |
|---|---|---|---|
| 1 Base | completato (libro.md, libro.pdf) | completato (slide.pptx, 38 slide; slide.pdf da esportare) | completato (discente e docente, md e pdf) |
| 2 Medio | completato (libro.md, libro.pdf) | completato (slide.pptx, 35 slide; slide.pdf da esportare) | completato (discente e docente, md e pdf) |
| 3 Avanzato | completato (libro.md, libro.pdf) | completato (slide.pptx, 38 slide; slide.pdf da esportare) | completato (discente e docente, md e pdf) |

Piano approvato l'8 dicembre 2026; tutti i livelli prodotti l'8 dicembre 2026. I deck superano le 20-30 slide proposte (35-38) per coprire le note operative: si possono ridurre eliminando le slide di verifica.

## Punti da verificare
- Numerazione degli articoli nei testi unici, per ogni norma citata (tavole di corrispondenza ufficiali).
- Testo convertito del D.L. 200/2025 sul rinvio dei primi cinque testi unici.
- Estremi e contenuto dei correttivi D.Lgs. 81/2025, 192/2025 e 148/2026.
- Stato del codice tributario (art. 21, comma 2, L. 111/2023).
- Aliquote IRPEF e soglie vigenti per il 2026 e il 2027 (legge di bilancio 2027 in corso di approvazione).
- Correttivo D.Lgs. 148/2026: estremi di pubblicazione da verificare; eventuali modifiche ai testi unici non riflesse nei libri.
- Art. 21-bis D.Lgs. 74/2000 (art. 119 TU giustizia): dopo Corte cost. n. 50/2026 si attende la pronuncia delle Sezioni Unite sulla portata per l'imposta.
- Art. 52, comma 5, TU giustizia (già art. 7, c. 5-bis): orientamenti della Cassazione sulle presunzioni semplici da aggiornare.
- Coordinamento tra art. 10-bis e art. 6-bis dello Statuto e disciplina vigente della colpa grave erariale: verificare prassi e testo vigente.
- Corrispondenza nel TU registro (D.Lgs. 123/2025) dell'art. 20 D.P.R. 131/1986 e nel TU adempimenti dell'art. 15 D.Lgs. 218/1997: non verificata.
