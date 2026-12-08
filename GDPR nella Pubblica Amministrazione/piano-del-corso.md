# Piano del corso: il GDPR nella Pubblica Amministrazione, dalle basi alla padronanza

Ordinamento: diritto UE e italiano. Aggiornamento: 8 dicembre 2026.

## Profilo
- **Destinatari**: dipendenti di tutte le aree e amministratori di enti pubblici, soprattutto Comuni, senza basi giuridiche.
  - Base: tutto il personale, compresi gli amministratori.
  - Medio: dirigenti, responsabili di servizio e posizioni organizzative, referenti privacy di settore, RUP che affidano servizi con trattamento di dati.
  - Avanzato: segretario o direttore generale, dirigenti apicali, ufficio legale, referenti privacy dell'ente, struttura di supporto al DPO (RPD), Responsabile per la transizione al digitale (RTD).
- **Contesto e scopo**: formazione interna dell'ente. Il corso copre la formazione del personale autorizzato al trattamento (art. 29 e art. 32, par. 4 GDPR; art. 2-quaterdecies Codice privacy) e fa crescere la competenza interna fino al livello di referente privacy o di supporto al DPO.
- **Lingua e taglio**: italiano. Taglio bilanciato tra teoria e pratica, con molti casi tipici della PA: albo pretorio e Amministrazione trasparente, accesso agli atti, civico e generalizzato, videosorveglianza, dati sanitari e dei servizi sociali, posta elettronica e PEC, concorsi e graduatorie, dati dei dipendenti, segnalazioni (whistleblowing), servizi affidati a fornitori esterni e cloud.
- **Autore**: Giovanni D'Addabbo.
- **Stile**: Aziendale scuro (chiave `aziendale_scuro`), lo stesso del corso sull'AI Act. Come in quel corso: produco anche `slide.pdf` e l'ultima slide di ogni deck elenca le fonti.
- **Dimensioni per livello**: libro di 25-40 pagine, 20-30 slide, test di 20 domande; circa una giornata d'aula (6-7 ore).
- **Materiale usato**: nessun materiale dell'utente. Il corso si basa sulle fonti ufficiali elencate sotto e, per i rapporti con l'IA, rimanda al corso sull'AI Act nella stessa cartella di lavoro.
- **Avvertenza**: il materiale è informazione didattica, non consulenza legale su casi concreti.

## Mappa della materia

```mermaid
graph TD
  F[Fonti: GDPR, Codice privacy, Garante, EDPB] --> DP[Dato personale e trattamento]
  DP --> CAT[Categorie: comuni, particolari, giudiziari]
  DP --> RU[Ruoli: titolare, responsabile, autorizzato, interessato, DPO]
  DP --> PR[Principi art. 5]
  PR --> BG[Basi giuridiche art. 6; per la PA compito pubblico e obbligo legale]
  CAT --> BG9[Dati particolari art. 9-10, artt. 2-sexies e 2-octies Codice]
  BG --> INF[Informativa artt. 13-14]
  BG --> DIF[Diffusione e comunicazione: art. 2-ter Codice]
  DIF --> TR[Trasparenza, albo, accesso agli atti]
  INF --> DIR[Diritti dell'interessato artt. 15-22]
  RU --> ACC[Responsabile esterno: art. 28 e contratti]
  ACC --> TRA[Trasferimenti extra UE e cloud]
  PR --> ACC2[Accountability]
  ACC2 --> REG[Registro dei trattamenti art. 30]
  ACC2 --> SIC[Sicurezza art. 32]
  SIC --> DB[Data breach artt. 33-34]
  ACC2 --> PBD[Privacy by design e by default art. 25]
  PBD --> DPIA[DPIA art. 35]
  RU --> DPO2[DPO artt. 37-39 nella PA]
  ACC2 --> GOV[Modello organizzativo privacy dell'ente]
  DPIA --> GOV
  DB --> SAN[Vigilanza, sanzioni, responsabilità]
  GOV --> SAN
  DPIA --> IA[Decisioni automatizzate art. 22 e IA]
```

| Concetto | Introdotto | Approfondito |
|---|---|---|
| Fonti (GDPR, Codice privacy, Garante, EDPB) | Base | Avanzato (architettura delle fonti, Reg. 2025/2518, Digital Omnibus) |
| Dato personale, trattamento, anonimo e pseudonimo | Base | Medio (pseudonimizzazione); Avanzato (CGUE C-413/23 P) |
| Categorie di dati (comuni, particolari, giudiziari) | Base | Medio (artt. 9-10 GDPR, 2-sexies e 2-octies Codice) |
| Ruoli (titolare, responsabile, autorizzato, interessato, DPO) | Base | Medio (art. 28, designazioni); Avanzato (contitolarità, casi ambigui) |
| Principi (art. 5) | Base | Medio (applicazione); Avanzato (bilanciamenti) |
| Basi giuridiche (art. 6) e art. 2-ter Codice | Base (cenni: per la PA non serve il consenso) | Medio |
| Informativa (artt. 13-14) | Base (riconoscere) | Medio (redigere) |
| Diritti dell'interessato (artt. 15-22) | Base (riconoscere una richiesta) | Medio (gestire la richiesta) |
| Trasparenza, albo pretorio, accesso agli atti | Base (regole di comportamento) | Medio (bilanciamento); Avanzato (casi difficili) |
| Sicurezza (art. 32) e comportamenti sicuri | Base | Medio (misure); Avanzato (integrazione con la cybersicurezza) |
| Data breach (artt. 33-34) | Base (riconoscere e segnalare) | Medio (procedura); Avanzato (valutazione del rischio, notifica) |
| Accountability e registro (art. 30) | Medio | Avanzato |
| Privacy by design e by default (art. 25) | Medio | Avanzato |
| Responsabile esterno (art. 28) e affidamenti | Medio | Avanzato (cloud, trasferimenti extra UE) |
| DPIA (art. 35) | Medio (quando serve) | Avanzato (condurla e criticarla) |
| DPO nella PA (artt. 37-39) | Base (chi è e quando contattarlo) | Avanzato (posizione, conflitti, documento di indirizzo del Garante) |
| Dati dei dipendenti e controlli a distanza | Medio | Avanzato |
| Decisioni automatizzate (art. 22) e IA | Avanzato | - |
| Modello organizzativo privacy dell'ente | Avanzato | - |
| Vigilanza, sanzioni, responsabilità | Base (cenni) | Avanzato |

## Livello 1: Base (tutto il personale e gli amministratori)
- **Ingresso**: nessuna conoscenza di diritto; uso quotidiano di PC, posta elettronica e servizi online.
- **Uscita**: riconosce un dato personale e un trattamento, conosce i principi e i ruoli, applica le regole di comportamento corrette nel lavoro quotidiano e sa a chi rivolgersi per una richiesta del cittadino o per un incidente.
- **Obiettivi**: al termine il discente sa:
  1. distinguere, in un elenco di informazioni gestite dall'ente, i dati personali da quelli che non lo sono, e i dati comuni da quelli particolari e giudiziari;
  2. riconoscere in un caso concreto i ruoli di titolare, responsabile, persona autorizzata, interessato e DPO, e indicare il proprio;
  3. spiegare con parole proprie i principi dell'art. 5 GDPR con un esempio tratto dal lavoro in ufficio;
  4. spiegare perché l'ente pubblico tratta i dati di regola senza chiedere il consenso;
  5. distinguere comunicazione e diffusione e applicare le regole di base nella pubblicazione all'albo e nella risposta a una richiesta di accesso;
  6. riconoscere una richiesta di esercizio di un diritto dell'interessato e indirizzarla correttamente;
  7. riconoscere un possibile data breach (e-mail al destinatario sbagliato, smarrimento di un dispositivo, accesso non autorizzato) e segnalarlo subito secondo la procedura dell'ente.
- **Capitoli**:
  0. *Le fonti in due pagine*: regolamento UE e Codice privacy, il Garante, dove trovare i testi ufficiali.
  1. *Perché proteggere i dati*: un diritto fondamentale (art. 8 Carta UE), i rischi per le persone, la logica del GDPR.
  2. *Che cos'è un dato personale*: definizioni dell'art. 4, identificabilità, dati anonimi e pseudonimi in prima approssimazione, categorie particolari e dati giudiziari.
  3. *Chi fa che cosa*: titolare (l'ente), responsabile esterno, persona autorizzata (il dipendente), interessato, DPO; il ruolo degli amministratori.
  4. *I principi*: liceità, correttezza e trasparenza, limitazione della finalità, minimizzazione, esattezza, limitazione della conservazione, integrità e riservatezza, responsabilizzazione.
  5. *Perché la PA non chiede il consenso*: compito di interesse pubblico e obbligo di legge in prima approssimazione; l'informativa al cittadino.
  6. *Pubblicare e comunicare*: albo pretorio, Amministrazione trasparente, accesso agli atti; gli errori più frequenti (dati sanitari pubblicati, graduatorie con troppi dati).
  7. *I diritti del cittadino*: accesso, rettifica, cancellazione, opposizione e gli altri; come riconoscere una richiesta e a chi passarla.
  8. *Sicurezza nel lavoro quotidiano*: password, posta elettronica e PEC, phishing, scrivania pulita, dispositivi, telefonate, IA generativa (rinvio al corso sull'AI Act).
  9. *Quando qualcosa va storto*: che cos'è un data breach, perché contano le 72 ore, che cosa fa il dipendente; chi vigila e cenni sulle sanzioni.
- **Durata**: 6 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 2: Medio (dirigenti, responsabili di servizio, referenti, RUP)
- **Ingresso**: profilo d'uscita del base (ripasso di 2-3 pagine).
- **Uscita**: individua la base giuridica di un trattamento, scrive un'informativa, gestisce le richieste degli interessati, nomina correttamente un fornitore, tiene aggiornata la propria parte del registro, applica le regole su trasparenza e accesso e gestisce i primi passi di un data breach.
- **Obiettivi**: al termine il discente sa:
  1. individuare la base giuridica di un trattamento dell'ente (art. 6, par. 1, lett. c ed e; par. 3; art. 2-ter Codice) e, per i dati particolari e giudiziari, la condizione dell'art. 9 o dell'art. 10 con le norme del Codice (artt. 2-sexies e 2-octies);
  2. redigere o controllare un'informativa conforme agli artt. 13-14 per un servizio dell'ente;
  3. gestire una richiesta di accesso ai dati (art. 15) o di cancellazione (art. 17) nei termini dell'art. 12, distinguendola dall'accesso documentale e dall'accesso civico;
  4. applicare i principi di minimizzazione e di pertinenza alla pubblicazione online di un atto (D.lgs. 33/2013, Linee guida del Garante del 2014) e al bilanciamento in caso di accesso civico generalizzato (art. 5-bis D.lgs. 33/2013);
  5. impostare l'affidamento di un servizio a un fornitore che tratta dati: qualificazione del ruolo, contenuto dell'accordo ex art. 28, verifica delle garanzie;
  6. compilare una scheda del registro dei trattamenti (art. 30) e riconoscere quando un trattamento richiede una DPIA;
  7. applicare la procedura interna di gestione di un data breach: raccolta dei fatti, prima valutazione del rischio, documentazione, coinvolgimento del DPO;
  8. applicare le regole sul trattamento dei dati dei dipendenti e sui controlli a distanza (art. 4 L. 300/1970, art. 114 Codice).
- **Capitoli**:
  0. *Ripasso mirato*.
  1. *Le basi giuridiche nella PA con precisione*: art. 6 e art. 2-ter Codice, perché il consenso è eccezionale, dati particolari e giudiziari.
  2. *Informare il cittadino*: artt. 12-14, informativa a più livelli, errori frequenti.
  3. *Gestire i diritti*: procedura, termini, identificazione, limiti (art. 23 GDPR, art. 2-undecies Codice); rapporti con accesso documentale e civico.
  4. *Trasparenza e privacy*: D.lgs. 33/2013, albo pretorio, tempi di pubblicazione, motori di ricerca, accesso civico generalizzato e parere del Garante.
  5. *Fornitori e contratti*: responsabile ex art. 28, sub-responsabili, clausole, codice dei contratti pubblici, servizi cloud e qualificazione ACN.
  6. *Accountability operativa*: registro dei trattamenti, privacy by design e by default, misure di sicurezza, quando serve la DPIA (elenco del Garante del 2018).
  7. *Data breach passo per passo*: definizione, valutazione, notifica al Garante e comunicazione agli interessati, registro delle violazioni.
  8. *Dati dei dipendenti*: fascicolo personale, posta elettronica e internet, badge e geolocalizzazione, videosorveglianza nei luoghi di lavoro, whistleblowing (D.lgs. 24/2023).
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 70% (14/20).

## Livello 3: Avanzato (segretario, dirigenti apicali, ufficio legale, referenti privacy, supporto al DPO)
- **Ingresso**: profilo d'uscita del medio (ripasso dei soli punti critici).
- **Uscita**: progetta e governa il modello privacy dell'ente, conduce e valuta una DPIA, risolve casi ambigui di qualificazione e bilanciamento, gestisce un data breach complesso, valuta responsabilità e rischi sanzionatori, integra GDPR, cybersicurezza e IA.
- **Obiettivi**: al termine il discente sa:
  1. giustificare con il sillogismo giuridico la qualificazione di casi ambigui (contitolarità tra enti, società in house e partecipate, gestori di servizi pubblici, ruolo degli amministratori eletti, dati pseudonimizzati secondo la CGUE);
  2. condurre una DPIA completa per un trattamento ad alto rischio dell'ente e criticarne una esistente individuando lacune ed errori sottili;
  3. progettare il modello organizzativo privacy dell'ente: designazioni, referenti, policy, formazione, audit, rapporti con DPO, RTD e referente per la cybersicurezza;
  4. valutare posizione, indipendenza e conflitti di interesse del DPO alla luce degli artt. 37-39 e del documento di indirizzo del Garante del 2021;
  5. valutare un data breach complesso (ransomware, fornitore coinvolto), decidere su notifica e comunicazione e coordinare gli obblighi GDPR con quelli di cybersicurezza (D.lgs. 138/2024, L. 90/2024);
  6. valutare la legittimità di trasferimenti di dati extra UE e dell'uso di servizi cloud (capo V GDPR, Data Privacy Framework);
  7. valutare i profili di responsabilità (sanzioni del Garante anche verso le PA, responsabilità civile, erariale e disciplinare) e gli strumenti di tutela dell'interessato;
  8. integrare GDPR e AI Act nei trattamenti con decisioni automatizzate (art. 22 GDPR).
- **Capitoli**:
  0. *Ripasso dei punti critici*.
  1. *L'architettura delle fonti*: GDPR, Codice privacy, provvedimenti e linee guida del Garante, linee guida EDPB, CGUE, Reg. (UE) 2025/2518 sulle procedure, stato del Digital Omnibus.
  2. *Casi difficili di qualificazione*: ruoli, contitolarità, pseudonimizzazione e anonimizzazione.
  3. *La DPIA in pratica*: metodo, rischi per i diritti, misure, consultazione preventiva (art. 36); caso guidato (videosorveglianza urbana con lettura targhe o piattaforma dei servizi sociali).
  4. *Il modello organizzativo privacy dell'ente*: ruoli, deleghe, referenti, policy, audit, formazione; il DPO nella PA.
  5. *Sicurezza, data breach e cybersicurezza*: art. 32, gestione di un incidente complesso, coordinamento con ACN e CSIRT.
  6. *Cloud e trasferimenti extra UE*: capo V, decisioni di adeguatezza, clausole contrattuali tipo, valutazioni d'impatto sul trasferimento.
  7. *Decisioni automatizzate e IA*: art. 22, profilazione, rapporti con l'AI Act (rinvio al corso dedicato).
  8. *Vigilanza, sanzioni e tutele*: poteri del Garante, art. 83 e sanzioni alle PA (art. 166 Codice), reclamo e ricorso, risarcimento (art. 82), responsabilità erariale.
  9. *Questioni aperte e dove aggiornarsi*.
- **Durata**: 7 ore.
- **Soglia di superamento del test**: 75% (15/20).

## Fonti
Verificate l'8 dicembre 2026 su fonti ufficiali o, dove indicato, su fonti secondarie concordanti. L'elenco completo, con i link, è nella sezione Per approfondire di ciascun libro.
- Regolamento (UE) 2016/679 (GDPR): http://data.europa.eu/eli/reg/2016/679/oj.
- D.lgs. 196/2003 (Codice privacy): art. 2-ter controllato su Normattiva (testo in vigore dall'8 dicembre 2021, dopo il D.l. 139/2021 convertito dalla L. 205/2021; commi 1, 1-bis, 2, 3, 4); artt. 2-sexies (in vigore dal 1° maggio 2024) e 2-quaterdecies.
- Regolamento (UE) 2025/2518 (norme procedurali, casi transfrontalieri): GU UE del 12 dicembre 2025, in vigore dal 1° gennaio 2026, applicabile dal 2 aprile 2027.
- Digital Omnibus, proposta COM(2025) 837: non adottato; posizione del Consiglio del 21 ottobre 2026; Parlamento senza posizione a fine ottobre 2026; parere congiunto EDPB-GEPD 2/2026.
- Garante: Linee guida trasparenza, provv. n. 243 del 15 maggio 2014; elenco DPIA, provv. n. 467 dell'11 ottobre 2018 (doc. web 9058979); documento di indirizzo sul RPD in ambito pubblico, provv. n. 186 del 29 aprile 2021 (doc. web 9589104); documento di indirizzo sui metadati della posta, provv. n. 364 del 6 giugno 2024 (doc. web 10026277; 21 giorni, natura orientativa).
- EDPB: linee guida 07/2020, 9/2022, 3/2019; linee guida 01/2025 sulla pseudonimizzazione (adottate per la consultazione il 16 gennaio 2025; versione definitiva non riscontrata); Raccomandazioni 01/2020; WP248 rev.01.
- CGUE: C-311/18 (Schrems II); C-300/21; C-683/21; C-807/21; C-634/21; C-203/22; C-413/23 P (4 settembre 2025). Tribunale UE T-553/23 (Latombe, 3 settembre 2025), appello C-703/25 P pendente.
- L. 90/2024: segnalazione all'ACN entro 24 ore e notifica entro 72 ore (art. 1); referente per la cybersicurezza (art. 8). Elenco dei soggetti (art. 1, c. 1) e art. 8 verificati su Normattiva, testo vigente aggiornato al 25 settembre 2025. D.lgs. 138/2024 (NIS2).
- D.lgs. 33/2013; L. 241/1990; L. 300/1970, art. 4; D.lgs. 24/2023; ANAC, delibera 1309/2016; Consiglio di Stato n. 2270 e 8472 del 2019; D.l. 139/2021, art. 9 (riconoscimento facciale); L. 1/2026 (colpa grave), questi ultimi già verificati per il corso sull'AI Act.

## Stato
| Livello | Libro | Slide | Test |
|---|---|---|---|
| 1 Base | fatto (46 pp.) | fatto (31 slide, pptx + pdf) | fatto |
| 2 Medio | fatto (47 pp.) | fatto (32 slide, pptx + pdf) | fatto |
| 3 Avanzato | fatto (48 pp.) | fatto (30 slide, pptx + pdf) | fatto |

Piano approvato l'8 dicembre 2026. Corso completato l'8 dicembre 2026 in stile "Aziendale scuro"; l'ultima slide di ogni deck è l'elenco delle fonti.

## Punti da verificare
- Ruolo degli organi di controllo (revisore, nucleo di valutazione) e posizione del consigliere comunale che diffonde dati: questioni discusse, presentate come tali nel libro avanzato.
- Da monitorare: Digital Omnibus, appello C-703/25 P sul Data Privacy Framework, versione definitiva delle linee guida EDPB 01/2025, applicazione del Reg. (UE) 2025/2518 dal 2 aprile 2027.
