---
titolo: Il GDPR nella Pubblica Amministrazione
sottotitolo: Governare la protezione dei dati nell'ente
livello: Livello avanzato
autore: Giovanni D'Addabbo
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo libro è per chi governa la protezione dei dati di un ente pubblico o ne risponde: segretario o direttore generale, dirigenti apicali, ufficio legale, referenti privacy, struttura di supporto al DPO, Responsabile per la transizione al digitale. È anche per i DPO che vogliono un quadro aggiornato del settore pubblico.

## Che cosa devi già sapere
Il livello avanzato parte dal profilo d'uscita del livello medio: sai individuare basi giuridiche e condizioni per i dati particolari, scrivere un'informativa, gestire i diritti e i tre tipi di accesso, pubblicare atti minimizzati, affidare servizi con l'accordo ex art. 28, tenere il registro, riconoscere quando serve una DPIA, gestire un data breach e trattare i dati dei dipendenti. Il capitolo 0 richiama solo i punti critici.

## Che cosa saprai fare alla fine
Al termine del livello avanzato saprai:

1. giustificare con il sillogismo giuridico la qualificazione di casi ambigui (contitolarità tra enti, società in house e partecipate, gestori di servizi pubblici, ruolo degli amministratori eletti, dati pseudonimizzati secondo la CGUE);
2. condurre una DPIA completa per un trattamento ad alto rischio dell'ente e criticarne una esistente individuando lacune ed errori sottili;
3. progettare il modello organizzativo privacy dell'ente: designazioni, referenti, policy, formazione, audit, rapporti con DPO, RTD e referente per la cybersicurezza;
4. valutare posizione, indipendenza e conflitti di interesse del DPO alla luce degli artt. 37-39 e del documento di indirizzo del Garante del 2021;
5. valutare un data breach complesso (ransomware, fornitore coinvolto), decidere su notifica e comunicazione e coordinare gli obblighi GDPR con quelli di cybersicurezza (D.lgs. 138/2024, L. 90/2024);
6. valutare la legittimità di trasferimenti di dati extra UE e dell'uso di servizi cloud;
7. valutare i profili di responsabilità (sanzioni anche verso le PA, responsabilità civile, erariale e disciplinare) e gli strumenti di tutela dell'interessato;
8. integrare GDPR e AI Act nei trattamenti con decisioni automatizzate.

## Come è organizzato
Il capitolo 1 ricostruisce l'architettura delle fonti, che a questo livello è uno strumento di lavoro. I capitoli 2 e 3 affrontano i problemi di qualificazione e la DPIA. Il capitolo 4 è dedicato al modello organizzativo e al DPO. I capitoli 5-7 riguardano la sicurezza, il cloud e l'intelligenza artificiale. Il capitolo 8 tratta vigilanza, sanzioni e responsabilità; il 9 le questioni aperte.

Nei casi pratici useremo lo schema: **questione, norma applicabile, interpretazioni, soluzione motivata**. Le norme e la giurisprudenza sono aggiornate all'8 dicembre 2026.

## Quanto tempo serve
In aula circa 7 ore, compreso il test. Da solo, due ore per capitolo con i casi.

## Avvertenza
Questo libro è informazione didattica e non sostituisce la consulenza legale. Molte questioni qui discusse sono controverse: dove le interpretazioni divergono, lo diciamo.

# 0. Ripasso dei punti critici

## Cinque punti che a questo livello non devono più creare dubbi
1. **Doppia condizione.** Per i dati particolari e giudiziari servono una base dell'art. 6 e una condizione dell'art. 9 o 10, specificata da una norma (artt. 2-sexies, 2-septies, 2-octies Codice). Il comma 1-bis dell'art. 2-ter non basta.
2. **Diffusione.** La diffusione richiede una base normativa specifica (art. 2-ter, comma 3); i dati genetici, biometrici e sulla salute non si diffondono mai (art. 2-septies, comma 8).
3. **Ruoli.** Il responsabile tratta per conto; chi persegue finalità proprie è titolare autonomo; chi decide insieme è contitolare.
4. **Rischio per le persone.** DPIA e data breach si valutano guardando ai rischi per i diritti e le libertà degli interessati, non ai rischi per l'ente.
5. **Accountability.** Ciò che non è documentato, per il Garante, non esiste.

## Gli errori sottili più frequenti, anche tra i professionisti
| Errore | Perché è un errore |
|---|---|
| Nominare responsabile ex art. 28 ogni fornitore, compresi avvocati e medici competenti | Chi tratta per finalità proprie è titolare; la nomina sbagliata non lo trasforma |
| Considerare "anonimi" dati pseudonimizzati in mano all'ente | Per chi ha la chiave restano dati personali |
| Fare la DPIA dopo aver scelto il fornitore e firmato il contratto | La DPIA serve a decidere, non a giustificare |
| Notificare il data breach solo quando è "certo" | Le 72 ore decorrono dalla ragionevole certezza che c'è stata una violazione; la notifica può essere fatta per fasi |
| Usare il consenso per "rafforzare" un trattamento dovuto | Se il consenso è revocato si crea un conflitto insanabile |
| Rifiutare l'accesso civico "per privacy" senza pregiudizio concreto | L'art. 5-bis richiede un pregiudizio concreto e l'accesso parziale va preferito |

# 1. L'architettura delle fonti

## In questo capitolo
- Ricostruire i rapporti tra GDPR, Codice privacy e altre fonti.
- Valutare il peso di provvedimenti del Garante, linee guida EDPB e sentenze della CGUE.
- Inquadrare le norme più recenti e le proposte in discussione.

## Perché ci interessa
A questo livello le risposte facili sono finite. Quando un'interpretazione del Garante sembra in contrasto con una sentenza della Corte di giustizia, o una norma di settore italiana sembra ampliare ciò che il GDPR consente, devi sapere quale fonte prevale e perché.

## Il regolamento e lo spazio del legislatore nazionale
Il GDPR è direttamente applicabile e prevale sul diritto interno incompatibile, in virtù del **primato del diritto dell'Unione**: il giudice e la pubblica amministrazione devono disapplicare la norma interna contrastante. Il legislatore italiano può intervenire solo negli spazi che il regolamento lascia aperti, le cosiddette **clausole di apertura**. Le più rilevanti per la PA:

| Clausola | Spazio lasciato agli Stati |
|---|---|
| Art. 6, par. 2 e 3 | Disposizioni più specifiche per obbligo legale e compito pubblico |
| Art. 9, par. 2, lett. g, h, i; par. 4 | Interesse pubblico rilevante, sanità; ulteriori condizioni per dati genetici, biometrici, sanitari |
| Art. 10 | Trattamento dei dati giudiziari |
| Art. 23 | Limitazioni dei diritti |
| Art. 83, par. 7 | Se e in che misura le sanzioni si applicano alle autorità pubbliche |
| Art. 86 | Conciliazione tra accesso del pubblico ai documenti ufficiali e protezione dei dati |
| Art. 88 | Trattamento dei dati nell'ambito dei rapporti di lavoro |

Il Codice privacy, dopo il D.lgs. 101/2018, va letto come attuazione di queste clausole. Una sua disposizione che andasse oltre lo spazio concesso dovrebbe essere disapplicata.

> **Approfondimento.** L'art. 86 GDPR è la chiave di lettura del rapporto tra trasparenza e privacy: i dati personali contenuti in documenti ufficiali possono essere comunicati in conformità al diritto che disciplina l'accesso del pubblico, **per conciliare** l'accesso con la protezione dei dati. Il D.lgs. 33/2013 e la L. 241/1990 sono quindi norme che operano dentro il sistema del GDPR, non fuori; vanno interpretate in modo conforme ai principi di necessità e proporzionalità.

## La Corte di giustizia
La **Corte di giustizia dell'Unione europea (CGUE)** è l'interprete ultimo del GDPR. Le sue sentenze pregiudiziali vincolano il giudice del rinvio e, nei fatti, tutti i giudici e le amministrazioni degli Stati membri, perché chiariscono il significato della norma dell'Unione. Alcune sentenze sono decisive per la PA e le ritroverai nei prossimi capitoli: la contitolarità (C-683/21), la pseudonimizzazione (C-413/23 P), il punteggio automatizzato (C-634/21 SCHUFA), la spiegazione delle decisioni automatizzate (C-203/22), il danno immateriale (C-300/21), le sanzioni (C-807/21), i trasferimenti (C-311/18 Schrems II).

## Garante ed EDPB
- I **provvedimenti del Garante** hanno valore diverso: i provvedimenti su casi concreti vincolano le parti; i provvedimenti generali (come l'elenco delle DPIA del 2018) e le misure di garanzia (art. 2-septies) hanno portata generale; le **linee guida** e i **documenti di indirizzo** (come quello sul DPO del 2021 o quello sui metadati del 2024) orientano, ma indicano come l'autorità applicherà la legge.
- Le **linee guida dell'EDPB** non sono vincolanti in senso formale, ma le autorità nazionali le applicano e la CGUE ne tiene conto. Nelle procedure transfrontaliere l'EDPB adotta **decisioni vincolanti** (art. 65).

## Le norme che si intrecciano con il GDPR
| Fonte | Rilievo per la PA |
|---|---|
| D.lgs. 51/2018 (attuazione della direttiva (UE) 2016/680) | Trattamenti delle autorità competenti a fini di prevenzione, indagine, accertamento e perseguimento di reati: fuori dal GDPR, con regole proprie |
| D.lgs. 138/2024 (NIS2) e L. 90/2024 | Obblighi di cybersicurezza e di notifica degli incidenti all'ACN |
| Reg. (UE) 2024/1689 (AI Act) e L. 132/2025 | Obblighi sui sistemi di IA, coordinati con il GDPR |
| D.lgs. 82/2005 (CAD) | Digitalizzazione, RTD, documenti informatici, basi dati di interesse nazionale |
| Reg. (UE) 2025/2518 | Regole procedurali per i casi transfrontalieri, in vigore dal 1° gennaio 2026 e applicabile dal 2 aprile 2027; incide poco sulla PA, che tratta soprattutto dati in ambito nazionale |

> **Attenzione.** La polizia locale svolge sia attività amministrative (accertamento delle violazioni al Codice della strada, controlli commerciali), soggette al GDPR, sia attività di polizia giudiziaria e di prevenzione dei reati, soggette al D.lgs. 51/2018. Lo stesso impianto di videosorveglianza può servire entrambe: la DPIA, l'informativa e i tempi di conservazione devono tener conto dei due regimi.

## Le proposte in discussione: il Digital Omnibus
Nel novembre 2025 la Commissione ha presentato un pacchetto di semplificazione (**Digital Omnibus**, proposta COM(2025) 837) che modificherebbe anche il GDPR: tra le misure proposte, una precisazione della nozione di dato personale in senso relativo (dalla prospettiva di chi tratta i dati), regole sul trattamento per lo sviluppo di sistemi di IA, la notifica dei soli data breach a rischio elevato entro 96 ore tramite un punto di accesso unico, elenchi di DPIA uniformi a livello UE.

Lo stato all'8 dicembre 2026: l'EDPB e il GEPD hanno reso un parere congiunto (2/2026); il **Consiglio** ha adottato la sua posizione negoziale il **21 ottobre 2026**, mantenendo, secondo le prime analisi, la definizione attuale di dato personale e il termine di 96 ore per i data breach; il **Parlamento europeo** non ha ancora adottato la sua posizione. **Nulla di questo è legge**: valgono le regole attuali.

## Riepilogo
- Il GDPR prevale sul diritto interno; il Codice opera nelle clausole di apertura.
- La CGUE è l'interprete ultimo; le sue sentenze orientano tutte le amministrazioni.
- Provvedimenti del Garante e linee guida EDPB hanno valore diverso ma decisivo nella pratica.
- Il D.lgs. 51/2018 regola i trattamenti di polizia per i reati; NIS2, L. 90/2024 e AI Act si sommano al GDPR.
- Il Digital Omnibus è in negoziato: nessuna modifica al GDPR è in vigore.

## Domande di autoverifica
1. Che cosa deve fare un dirigente se una norma regionale prevede la pubblicazione di dati sanitari dei beneficiari di un contributo?
2. Perché l'art. 86 GDPR è importante per la trasparenza amministrativa?
3. Un impianto di videosorveglianza della polizia locale è usato anche per le indagini su reati. Quali regimi si applicano?
4. Qual era lo stato del Digital Omnibus sul GDPR all'8 dicembre 2026?

# 2. Casi difficili di qualificazione

## In questo capitolo
- Riconoscere la contitolarità e i suoi effetti (art. 26).
- Qualificare i rapporti con società in house, partecipate, gestori di servizi pubblici, altri enti.
- Inquadrare la posizione degli amministratori eletti.
- Applicare la sentenza della CGUE sui dati pseudonimizzati.

## Perché ci interessa
La qualificazione dei ruoli decide chi risponde, chi informa, chi notifica, chi deve rispondere ai diritti. Gli errori di qualificazione sono tra i più frequenti nei rapporti tra enti e con le loro società, e non si correggono con un contratto: il ruolo dipende dai fatti, non dall'etichetta.

## La contitolarità
Sono **contitolari** due o più titolari che determinano **congiuntamente** finalità e mezzi del trattamento (art. 26). Devono definire, con un **accordo interno**, le rispettive responsabilità, in particolare per i diritti degli interessati e l'informativa; il contenuto essenziale dell'accordo va messo a disposizione degli interessati. L'interessato può esercitare i suoi diritti nei confronti di ciascun contitolare.

La giurisprudenza della CGUE ha dato alla contitolarità un'interpretazione ampia:
- non è necessario che ciascun contitolare abbia accesso ai dati;
- la partecipazione alla determinazione di finalità e mezzi può avere forme diverse e responsabilità di grado diverso;
- nella sentenza **C-683/21** (*Nacionalinis visuomenės sveikatos centras*, 5 dicembre 2023), riguardante un ente pubblico sanitario che aveva fatto sviluppare un'applicazione per il tracciamento dei contatti, la Corte ha ritenuto che un soggetto che fa sviluppare un'applicazione per i propri fini e partecipa alla scelta dei parametri possa essere considerato titolare anche se non ha compiuto direttamente operazioni di trattamento e non ha acquistato l'applicazione, salvo che si sia espressamente opposto alla sua messa a disposizione del pubblico; la contitolarità, inoltre, non richiede un accordo formale tra i soggetti.

> **Esempio.** Una **convenzione tra Comuni** per la gestione associata dei servizi sociali, con un ufficio di piano comune che decide criteri, piattaforma e modalità: di norma contitolarità tra i Comuni, con un accordo ex art. 26. Se invece un Comune capofila svolge il servizio per conto degli altri, secondo le loro istruzioni, può configurarsi un rapporto titolare-responsabile. L'esito dipende da chi decide davvero.

## Società in house, partecipate e gestori di servizi pubblici
La società **in house** è un soggetto giuridico distinto dall'ente, anche se controllata. Il suo ruolo dipende dall'attività:
- se gestisce, su affidamento e istruzioni dell'ente, un servizio che rimane dell'ente (ad esempio la gestione informatica dei tributi), è di norma **responsabile del trattamento**;
- se gestisce un servizio pubblico in proprio, nei confronti degli utenti, con margini decisionali sulle modalità (ad esempio la gestione del servizio rifiuti con la tariffa corrispettiva), è di norma **titolare** dei dati degli utenti per quel servizio;
- i flussi tra ente e società possono quindi essere comunicazioni tra titolari, che richiedono una base giuridica (art. 2-ter, commi 1-bis e 2: la norma include espressamente le società a controllo pubblico, escluse le attività in regime di libero mercato).

> **Attenzione.** Il controllo societario non trasforma la società in un "ufficio" dell'ente: ha un proprio titolare, un proprio DPO se obbligata, un proprio registro. E l'ente non può fornirle dati per finalità della società (marketing, nuovi servizi commerciali) senza base giuridica.

## Altri enti e organi
- **Altri enti pubblici** che ricevono dati dall'ente (INPS, Agenzia delle entrate, ASL, Prefettura) sono di norma **titolari autonomi** per le loro competenze.
- Gli **organi di controllo** che operano per legge con autonomia funzionale (revisore dei conti, nucleo di valutazione) trattano i dati per funzioni loro attribuite dalla legge: secondo l'impostazione delle linee guida EDPB 07/2020, chi svolge un compito affidato direttamente dalla legge con autonomia è di norma titolare, non responsabile. La qualificazione va però verificata caso per caso.

## Gli amministratori eletti
Sindaco, assessori e consiglieri non sono "titolari" dei dati dell'ente: il titolare resta l'ente, di cui gli organi esprimono la volontà. Ma la loro posizione presenta profili delicati:
- i **consiglieri** hanno diritto di ottenere dagli uffici le notizie e le informazioni utili all'espletamento del mandato e sono tenuti al **segreto** nei casi specificamente determinati dalla legge (art. 43 TUEL); possono usare i dati solo per il mandato;
- l'uso dei dati conosciuti per la carica per finalità diverse (propaganda elettorale, polemiche sui social, interessi personali) è un trattamento illecito, di cui risponde chi lo compie;
- i dati ottenuti per il mandato e diffusi dal consigliere sollevano la questione se il consigliere agisca come persona autorizzata dell'ente o come titolare autonomo del successivo trattamento: la questione è discussa, e la soluzione prevalente nella pratica è considerarlo responsabile in proprio degli usi non consentiti.

## I dati pseudonimizzati dopo la sentenza EDPS c. SRB
Nella sentenza **C-413/23 P** (*EDPS c. SRB*, 4 settembre 2025) la CGUE ha esaminato il caso del Comitato di risoluzione unico, che aveva trasmesso a un consulente osservazioni di azionisti e creditori, sostituendo i nomi con codici alfanumerici. Il consulente non aveva la chiave.

I punti principali, secondo la lettura prevalente:
1. i dati pseudonimizzati **non sono in ogni caso e per chiunque** dati personali: per un destinatario che non dispone di mezzi ragionevoli per reidentificare le persone, e se le misure tecniche e organizzative lo impediscono effettivamente, possono non esserlo;
2. per il **titolare** che possiede la chiave restano dati personali;
3. l'obbligo di informare gli interessati sui **destinatari** si valuta dalla prospettiva del titolare al momento della raccolta: il titolare doveva quindi indicare il consulente tra i destinatari, anche se per quest'ultimo i dati potevano non essere personali.

> **Approfondimento.** Le linee guida EDPB 01/2025 sulla pseudonimizzazione, adottate per la consultazione pubblica nel gennaio 2025, non risultano ancora pubblicate in versione definitiva alla data di aggiornamento di questo libro. Il Digital Omnibus propone di codificare la nozione "relativa" di dato personale, ma secondo le prime analisi il Consiglio ha preferito mantenere la definizione attuale. Per l'ente pubblico la conseguenza pratica è prudente: la pseudonimizzazione resta una misura di sicurezza preziosa, ma non autorizza a considerare anonimi, per sé, i dati che invia; e un dataset pubblicato in open data deve essere davvero anonimo, perché chiunque può combinarlo con altre fonti.

## Caso: il portale comune dell'Unione dei Comuni
**Fatto.** Tre Comuni costituiscono un'Unione e decidono insieme di adottare un portale unico per le domande di contributo, scegliendo con delibere conformi la piattaforma, i criteri di punteggio e i tempi di conservazione. L'Unione stipula il contratto con il fornitore; ogni Comune istruisce le domande dei propri residenti.

**Questione.** Chi è titolare, e quali atti servono?

**Norma applicabile.** Art. 4, n. 7; art. 26; art. 28 GDPR; linee guida EDPB 07/2020; CGUE C-683/21.

**Interpretazioni.** Si potrebbe sostenere che l'Unione sia unico titolare, perché ha stipulato il contratto. Ma finalità e mezzi essenziali (criteri, piattaforma, conservazione) sono stati decisi congiuntamente; ogni Comune poi tratta le domande per le proprie competenze.

**Soluzione motivata.** Contitolarità tra i tre Comuni e l'Unione per il portale e le regole comuni, con un accordo ex art. 26 che ripartisca informativa, gestione dei diritti, data breach e rapporti con il fornitore; il fornitore è responsabile del trattamento, designato con un accordo ex art. 28 stipulato dall'Unione anche per conto dei contitolari; l'informativa indica i contitolari e il punto di contatto unico.

## Riepilogo
- La contitolarità ha un'interpretazione ampia: decide chi partecipa davvero a finalità e mezzi, anche senza accesso ai dati.
- Società in house e partecipate sono soggetti distinti: responsabili o titolari secondo l'attività.
- Altri enti e organi di controllo con funzioni proprie sono di norma titolari autonomi.
- Gli amministratori usano i dati solo per il mandato; gli usi diversi sono trattamenti illeciti.
- Dopo C-413/23 P i dati pseudonimizzati possono non essere personali per chi non ha mezzi di reidentificazione, ma restano tali per il titolare, che deve indicare i destinatari.

## Domande di autoverifica
1. Quali elementi indicano una contitolarità e quali un rapporto titolare-responsabile tra Comuni associati?
2. La società in house che gestisce la tariffa rifiuti puntuale è responsabile del Comune?
3. Un consigliere comunale pubblica su un social l'elenco dei morosi della mensa ottenuto con l'accesso del consigliere. Chi risponde e perché?
4. Che cosa ha chiarito la CGUE sull'obbligo di informare sui destinatari dei dati pseudonimizzati?

# 3. La DPIA in pratica

## In questo capitolo
- Conoscere i contenuti minimi della DPIA (art. 35, par. 7) e un metodo per condurla.
- Svolgere una DPIA per un caso tipico: la videosorveglianza urbana con lettura delle targhe.
- Riconoscere le lacune e gli errori sottili di una DPIA.

## Perché ci interessa
La DPIA è il cuore dell'accountability per i trattamenti rischiosi. Fatta bene, cambia le scelte: riduce i dati, sceglie un'altra tecnologia, accorcia la conservazione. Fatta male è un documento di trenta pagine che nessuno legge e che non regge al primo controllo del Garante.

## Contenuti minimi
L'art. 35, par. 7 richiede almeno:
1. una **descrizione sistematica** dei trattamenti previsti e delle finalità;
2. una valutazione della **necessità e proporzionalità** dei trattamenti in relazione alle finalità;
3. una valutazione dei **rischi per i diritti e le libertà** degli interessati;
4. le **misure** previste per affrontare i rischi, comprese garanzie, misure di sicurezza e meccanismi per dimostrare la conformità.

Vanno inoltre raccolti il **parere del DPO** (art. 35, par. 2) e, se opportuno, le opinioni degli interessati o dei loro rappresentanti (art. 35, par. 9). La DPIA va **riesaminata** quando cambiano i rischi (art. 35, par. 11).

> **Approfondimento.** L'art. 35, par. 10 consente di non effettuare una DPIA specifica quando il trattamento ha la sua base giuridica in una norma dell'Unione o nazionale che lo disciplina e una valutazione d'impatto generale è già stata effettuata nel contesto dell'adozione di quella base giuridica. È un'eccezione da interpretare in modo restrittivo: raramente le norme italiane sono accompagnate da una valutazione d'impatto di questo tipo.

## Un metodo in sei fasi
| Fase | Domande guida | Prodotto |
|---|---|---|
| 1. Contesto | Che cosa si vuole fare, perché, con quali dati, sistemi, fornitori, flussi? | Descrizione sistematica, diagramma dei flussi |
| 2. Liceità | Quale base giuridica? Quali norme di settore? Dati particolari? Regimi diversi (D.lgs. 51/2018)? | Analisi giuridica |
| 3. Necessità e proporzionalità | Il trattamento è idoneo, necessario, proporzionato? Ci sono alternative meno invasive? Dati minimi, tempi minimi? | Motivazione delle scelte |
| 4. Rischi | Quali eventi possono colpire le persone (accesso illegittimo, modifica, perdita, uso per altre finalità, effetti discriminatori)? Con quale probabilità e gravità? | Registro dei rischi |
| 5. Misure | Quali misure riducono ciascun rischio? Qual è il rischio residuo? | Piano delle misure |
| 6. Decisione | Parere del DPO; il rischio residuo è accettabile? Serve la consultazione preventiva? | Approvazione del titolare, piano di riesame |

## Caso guidato: videosorveglianza urbana con lettura delle targhe
**Contesto.** Il Comune di Riverbianco (60.000 abitanti) vuole installare 40 telecamere nel centro storico e 8 varchi con lettura automatica delle targhe agli ingressi della città. Finalità dichiarate: sicurezza urbana, controllo degli accessi alla ZTL, ricerca di veicoli rubati o privi di assicurazione e revisione. Il sistema è fornito e gestito in cloud da una società privata; le immagini sono visibili in centrale operativa della polizia locale e, in base a un protocollo, delle forze di polizia statali.

**Fase 1: descrizione.** Dati: immagini di persone e veicoli, targhe, data, ora, luogo di transito; interessati: residenti, lavoratori, turisti, minori; conservazione proposta: 30 giorni per tutto; accessi: operatori della polizia locale, forze di polizia, tecnici del fornitore.

**Fase 2: liceità e regimi.** Le finalità sono eterogenee:
- controllo della ZTL e accertamento delle violazioni al Codice della strada: attività amministrativa, **GDPR**, base nelle norme del Codice della strada e nel regolamento comunale;
- prevenzione e repressione dei reati, ricerca di veicoli rubati: **D.lgs. 51/2018**;
- sicurezza urbana: base nelle norme sulla sicurezza urbana e nei patti con la Prefettura; regime da qualificare secondo l'uso concreto.

Ne deriva una prima indicazione: la DPIA deve distinguere le finalità e i regimi, con regole diverse di accesso e di conservazione.

**Fase 3: necessità e proporzionalità.**
- **Copertura**: 40 telecamere sono giustificate da dati concreti (statistiche di reati, incidenti, accessi abusivi) per ogni punto, o solo da una generica esigenza di sicurezza? Le telecamere che inquadrano ingressi di abitazioni, scuole o luoghi di culto vanno riposizionate o mascherate.
- **Conservazione**: 30 giorni per tutto è difficile da giustificare. Per le immagini a fini di sicurezza urbana il riferimento tradizionale è una conservazione di pochi giorni, salvo esigenze specifiche e motivate; per i transiti ZTL i dati dei veicoli autorizzati non servono oltre la verifica, mentre quelli delle violazioni seguono i tempi del procedimento sanzionatorio.
- **Confronto con le banche dati**: il confronto automatico delle targhe con le liste dei veicoli rubati o non assicurati deve basarsi sulle norme che consentono l'accesso a quelle banche dati e limitarsi alle "corrispondenze" (hit), senza conservare i transiti degli altri veicoli più del necessario.
- **Funzioni escluse**: nessun riconoscimento facciale. Per i sistemi di riconoscimento facciale in luoghi pubblici vale in Italia una sospensione legale fino al 31 dicembre 2027 (D.l. 139/2021, art. 9, come modificato), salvo i trattamenti delle autorità competenti a fini di prevenzione e repressione dei reati con parere favorevole del Garante; l'AI Act aggiunge i suoi divieti e limiti (vedi corso dedicato).

**Fase 4: rischi.**

| Evento | Effetto sulle persone | Probabilità | Gravità |
|---|---|---|---|
| Accesso abusivo alle immagini da parte di operatori | Controllo di spostamenti di persone note, stalking | Media | Alta |
| Uso per finalità diverse (es. controllo dei dipendenti comunali) | Controllo illecito, effetti disciplinari | Media | Media |
| Attacco al sistema in cloud | Divulgazione di spostamenti di massa | Bassa | Molto alta |
| Errore di lettura della targa | Sanzione a persona sbagliata | Media | Media |
| Effetto dissuasivo su riunioni e manifestazioni (chilling effect) | Limitazione di libertà fondamentali | Bassa | Alta |
| Conservazione eccessiva | Profilazione di abitudini di movimento | Alta (con 30 giorni) | Alta |

**Fase 5: misure.**
- Profili di accesso distinti per finalità; credenziali personali; autenticazione forte; **log** degli accessi immodificabili e verificati a campione.
- Conservazione differenziata: tempi brevi per le immagini; cancellazione immediata dei transiti senza violazioni e senza corrispondenze; tempi del procedimento per le violazioni.
- Cifratura in transito e a riposo; dati in servizi cloud qualificati; nessun trasferimento extra UE; accordo ex art. 28 con il fornitore con accesso dei tecnici solo su richiesta e tracciato.
- Verifica umana di ogni lettura di targa prima della contestazione.
- Mascheramento delle aree private; segnaletica con informativa di primo livello prima del raggio delle telecamere; informativa estesa sul sito.
- Accordo dei sindacati o autorizzazione dell'Ispettorato se le telecamere inquadrano luoghi di lavoro dei dipendenti; divieto di uso per il controllo del personale.
- Protocollo con le forze di polizia che definisca accessi, finalità e responsabilità.

**Fase 6: decisione.** Con le misure, il rischio residuo può essere ritenuto accettabile; il DPO dà parere favorevole con prescrizioni (riduzione dei tempi, riesame annuale). Se il Comune avesse voluto mantenere la conservazione di 30 giorni per tutti i dati e l'accesso diretto e non tracciato delle forze di polizia, il rischio residuo sarebbe rimasto elevato e avrebbe richiesto la **consultazione preventiva** del Garante (art. 36).

## Criticare una DPIA: dieci domande
1. È stata fatta **prima** di decidere, o dopo aver firmato il contratto?
2. Descrive davvero i flussi (chi accede, dove sono i dati, quali fornitori e sub-fornitori)?
3. Analizza la **necessità** e le alternative, o si limita a ripetere le finalità?
4. I rischi sono **per le persone** o per l'ente ("rischio di sanzione", "rischio reputazionale")?
5. Probabilità e gravità sono motivate o assegnate a caso?
6. Ogni rischio ha misure collegate, e il rischio residuo è indicato?
7. Considera i regimi giuridici diversi (GDPR, D.lgs. 51/2018) e i dati particolari?
8. C'è il **parere del DPO** e la decisione motivata del titolare, specie se se ne discosta?
9. Considera gli interessati vulnerabili e gli effetti discriminatori?
10. È previsto il **riesame** e chi lo fa?

## Riepilogo
- La DPIA contiene descrizione, necessità e proporzionalità, rischi per le persone, misure (art. 35, par. 7), con il parere del DPO.
- Il metodo in sei fasi porta dalla descrizione alla decisione, passando per la liceità e i regimi applicabili.
- Nella videosorveglianza urbana contano finalità distinte, tempi differenziati, accessi tracciati, niente riconoscimento facciale.
- Una DPIA va criticata chiedendo se ha cambiato le scelte e se valuta i rischi per le persone.

## Domande di autoverifica
1. Quali sono i quattro contenuti minimi della DPIA?
2. Perché nella DPIA di un sistema di lettura targhe bisogna distinguere tra GDPR e D.lgs. 51/2018?
3. Indica tre errori frequenti in una DPIA.
4. Quando serve la consultazione preventiva del Garante?

# 4. Il modello organizzativo privacy dell'ente

## In questo capitolo
- Progettare la struttura dei ruoli e delle responsabilità interne.
- Definire il sistema di policy, procedure, formazione e audit.
- Valutare posizione, indipendenza e conflitti di interesse del DPO.
- Coordinare DPO, RTD, referente per la cybersicurezza, RPCT e altri ruoli.

## Perché ci interessa
L'accountability richiede un'organizzazione, non solo documenti. Nella PA gli errori ricorrenti sono noti: DPO esterno senza risorse né accesso alle informazioni, dirigenti che non sanno di dover aggiornare il registro, procedure scritte ma non applicate, formazione una tantum. Il modello organizzativo serve a evitare che la protezione dei dati sia "un problema del DPO".

## Il titolare e la distribuzione delle funzioni
Il titolare è l'ente. Il suo vertice (giunta, organo di indirizzo) adotta gli atti di indirizzo; il segretario o direttore generale coordina; i dirigenti attuano nel proprio settore. L'art. 2-quaterdecies del Codice consente di attribuire **compiti e funzioni** connessi al trattamento a persone fisiche **espressamente designate** che operano sotto l'autorità del titolare: è lo strumento con cui l'ente **designa i dirigenti** per i trattamenti del loro settore (spesso chiamati, impropriamente, "responsabili interni").

> **Attenzione.** La designazione interna non sposta la titolarità né la responsabilità verso l'esterno, che resta dell'ente. Ma rende chiaro chi deve fare che cosa: aggiornare il registro, autorizzare il personale, gestire le richieste, segnalare gli incidenti, proporre la DPIA.

## Gli elementi del modello
| Elemento | Contenuto | Chi lo adotta |
|---|---|---|
| Atto organizzativo | Ruoli, designazioni dei dirigenti, referenti, flussi con il DPO | Giunta o organo di vertice |
| Registro dei trattamenti | Per processo, aggiornato dai settori | Dirigenti, con coordinamento |
| Procedure | Diritti degli interessati, data breach, DPIA, privacy by design nei progetti, nomine dei responsabili esterni, pubblicazioni | Segretario o direttore, dirigenti |
| Policy | Uso degli strumenti informatici, lavoro agile, conservazione, uso dell'IA, videosorveglianza | Organo di vertice o dirigenti |
| Autorizzazioni e istruzioni | Profili di accesso per ufficio; istruzioni scritte al personale | Dirigenti |
| Formazione | Percorsi per livelli (come questo corso), aggiornamento periodico | Ente, con il DPO |
| Audit | Piano di verifiche interne e sui responsabili esterni | DPO (sorveglianza) e titolare |
| Indicatori | Richieste gestite nei termini, incidenti, DPIA svolte, formazione completata | Vertice |

## Il DPO nella PA
Il DPO è obbligatorio per tutte le autorità e gli organismi pubblici (art. 37, par. 1, lett. a). Il GDPR ne disciplina:
- **designazione**: in funzione delle qualità professionali, in particolare della conoscenza specialistica della normativa e delle prassi; può essere un dipendente o un esterno con contratto di servizi; più autorità pubbliche possono designare un DPO unico, tenuto conto della loro struttura organizzativa e dimensione (art. 37, par. 3);
- **posizione** (art. 38): coinvolgimento tempestivo in tutte le questioni sulla protezione dei dati; risorse necessarie e accesso ai dati e ai trattamenti; nessuna istruzione sull'esecuzione dei compiti; non può essere rimosso o penalizzato per l'adempimento dei compiti; riferisce direttamente al vertice; può svolgere altri compiti purché non diano luogo a **conflitti di interesse**;
- **compiti** (art. 39): informare e consigliare, sorvegliare l'osservanza (compresi formazione e audit), pareri sulla DPIA, cooperare con il Garante e fungere da punto di contatto.

Il **Documento di indirizzo del Garante** su designazione, posizione e compiti del RPD in ambito pubblico (provv. n. 186 del 29 aprile 2021) affronta i problemi tipici della PA, tra cui:
- la designazione di un **RPD interno nelle more** dell'affidamento a un RPD esterno;
- la designazione di un **unico RPD per più soggetti pubblici**;
- l'**allineamento** tra contratto di servizi, atto di designazione e comunicazione dei dati di contatto al Garante;
- la necessità di risorse, di un coinvolgimento effettivo e di evitare conflitti di interesse.

## Conflitti di interesse
Il DPO non può ricoprire ruoli che comportano la **determinazione delle finalità e dei mezzi** del trattamento. Nella PA sono di norma incompatibili con la funzione di DPO, per il rischio di conflitto:
- i ruoli dirigenziali di vertice (segretario o direttore generale, dirigenti di settori che trattano molti dati);
- il responsabile dei sistemi informativi o il RTD, che decide mezzi e misure;
- la difesa dell'ente in giudizio in materia di protezione dei dati.

Anche il cumulo con il ruolo di **RPCT** è sconsigliato: l'ANAC, nel Piano nazionale anticorruzione 2018, ha indicato che le due figure, di regola, non dovrebbero coincidere, salvo nelle amministrazioni di piccole dimensioni in cui ciò sia inevitabile per carenza di personale. La valutazione dei conflitti va fatta e **documentata** caso per caso.

> **Attenzione.** Per un DPO esterno, il conflitto può nascere anche dal contratto: se la stessa società fornisce il software gestionale o i servizi di sicurezza dell'ente, il DPO finirebbe per sorvegliare le scelte del proprio datore di lavoro. Così pure un compenso legato al numero di "adempimenti" prodotti, o un contratto con poche ore annue, incompatibili con un coinvolgimento effettivo.

## Il coordinamento con gli altri ruoli
| Ruolo | Base | Punto di contatto con la protezione dei dati |
|---|---|---|
| RTD | CAD, art. 17 | Progetti digitali: privacy by design, scelte tecnologiche e di fornitori |
| Referente per la cybersicurezza | L. 90/2024, art. 8 | Misure di sicurezza, incidenti, notifiche all'ACN |
| RPCT | L. 190/2012; D.lgs. 33/2013 | Trasparenza, riesame dell'accesso civico, whistleblowing |
| Responsabile della gestione documentale e della conservazione | CAD e linee guida AgID | Tempi di conservazione, scarto, archivi |
| Ufficio procedimenti disciplinari | D.lgs. 165/2001 | Violazioni dei dipendenti, controlli |

Un **gruppo di coordinamento** (DPO, RTD, referente cybersicurezza, RPCT, ufficio legale, referenti di settore) che si riunisce periodicamente e in caso di incidente è una soluzione efficace nei Comuni medi e grandi.

## Caso: il DPO del Comune di Montesereno
**Fatto.** Il Comune (15.000 abitanti) ha designato come DPO la società che gli fornisce il software gestionale, con un contratto di 20 ore annue. Il DPO non partecipa alle riunioni sui progetti digitali e viene informato dei data breach a cose fatte. Il dirigente dei servizi informatici propone di designare se stesso come DPO "per risparmiare".

**Questione.** La designazione attuale e quella proposta sono conformi?

**Norma.** Artt. 37-39 GDPR; documento di indirizzo del Garante del 2021.

**Interpretazioni.** Si potrebbe sostenere che la legge non vieta di affidare il ruolo a un fornitore, né a un dirigente interno. È vero in astratto; il problema è il conflitto di interesse e l'effettività.

**Soluzione motivata.** La designazione attuale presenta un conflitto (il DPO sorveglia anche il proprio software) e manca di effettività (risorse insufficienti, mancato coinvolgimento: art. 38, par. 1 e 2). La proposta del dirigente informatico è anch'essa in conflitto, perché egli determina mezzi e misure. Soluzione: DPO esterno indipendente dai fornitori, o un DPO unico condiviso con altri Comuni (art. 37, par. 3), con risorse adeguate, partecipazione ai processi decisionali, procedure che ne assicurino il coinvolgimento tempestivo; comunicazione al Garante dei dati di contatto aggiornati.

## Riepilogo
- Il titolare è l'ente; le funzioni si distribuiscono con designazioni interne (art. 2-quaterdecies) e un atto organizzativo.
- Il modello comprende registro, procedure, policy, autorizzazioni, formazione, audit, indicatori.
- Il DPO deve avere competenza, risorse, coinvolgimento, indipendenza; niente conflitti di interesse.
- Coordinare DPO, RTD, referente cybersicurezza, RPCT e gestione documentale è decisivo.

## Domande di autoverifica
1. Che cosa consente l'art. 2-quaterdecies e che cosa non sposta?
2. Perché il RTD non dovrebbe essere anche DPO?
3. Indica tre problemi segnalati dal documento di indirizzo del Garante sul RPD in ambito pubblico.
4. Quando è ammessa la designazione di un unico DPO per più enti?

# 5. Sicurezza, data breach e cybersicurezza

## In questo capitolo
- Inquadrare gli obblighi di sicurezza del GDPR nel sistema nazionale di cybersicurezza.
- Gestire un data breach complesso: ransomware, esfiltrazione, fornitore coinvolto.
- Coordinare notifica al Garante e notifiche all'ACN.

## Perché ci interessa
Negli ultimi anni molti enti pubblici italiani hanno subito attacchi ransomware, con servizi bloccati per giorni e dati pubblicati sul web. In questi casi gli obblighi si moltiplicano: il Garante per i dati personali, l'ACN per la cybersicurezza, l'autorità giudiziaria per i reati, i cittadini per i rischi. Chi governa l'ente deve sapere coordinare risposte diverse con tempi strettissimi.

## Due sistemi che si sovrappongono
| | GDPR | Cybersicurezza |
|---|---|---|
| Che cosa protegge | Diritti delle persone sui loro dati | Sicurezza delle reti, dei sistemi e dei servizi |
| Fonte | Artt. 32-34 GDPR | D.lgs. 138/2024 (NIS2); L. 90/2024 |
| Autorità | Garante | Agenzia per la cybersicurezza nazionale (ACN), CSIRT Italia |
| Evento da notificare | Violazione dei dati personali con rischio per le persone | Incidente con impatto sui sistemi o servizi, secondo le soglie e le tassonomie |
| Termini | 72 ore dalla conoscenza | L. 90/2024: segnalazione entro 24 ore e notifica completa entro 72 ore; NIS2: preallarme entro 24 ore, notifica entro 72 ore, relazione finale entro un mese |

La **L. 90/2024** (art. 1, comma 1) si applica a: amministrazioni centrali individuate ai sensi dell'art. 1, comma 3, L. 196/2009; regioni e province autonome di Trento e Bolzano; città metropolitane; Comuni con più di 100.000 abitanti e, comunque, Comuni capoluogo di regione; società di trasporto pubblico urbano con bacino di utenza di almeno 100.000 abitanti; società di trasporto pubblico extraurbano operanti nelle città metropolitane; aziende sanitarie locali; le rispettive società *in house* che forniscono servizi informatici, di trasporto, di raccolta, smaltimento o trattamento delle acque reflue o di gestione dei rifiuti. Sono esclusi i soggetti già nel perimetro di sicurezza nazionale cibernetica e gli organismi statali di sicurezza e intelligence (comma 7). Per i Comuni, le società e le ASL gli obblighi decorrono dal 180° giorno dall'entrata in vigore (17 luglio 2024), cioè da metà gennaio 2025 (comma 3). Questi enti devono anche individuare una struttura per la cybersicurezza e un **referente**, punto di contatto unico con l'ACN, che può coincidere con l'ufficio e il responsabile per la transizione digitale (art. 8). Il **D.lgs. 138/2024** individua i soggetti NIS, tra cui categorie di pubbliche amministrazioni, con obblighi di gestione del rischio e di notifica.

Uno stesso incidente può quindi richiedere **due o più notifiche** con contenuti e destinatari diversi. Il coordinamento tra DPO e referente per la cybersicurezza deve essere previsto nella procedura.

## Ransomware: un caso complesso
**Fatto.** Un venerdì sera il sistema del Comune di Lagoverde (120.000 abitanti) viene cifrato da un ransomware. Il sabato i servizi informatici scoprono che gli aggressori hanno esfiltrato 200 GB di dati e chiedono un riscatto, minacciando di pubblicarli. Tra i dati: archivi dei servizi sociali, dati dei dipendenti, documenti d'identità allegati alle pratiche. I backup sono integri ma il ripristino richiederà una settimana.

**Analisi.**
1. **È un data breach?** Sì: violazione della disponibilità (cifratura) e della riservatezza (esfiltrazione).
2. **Quando decorrono le 72 ore?** Dal momento in cui l'ente ha una ragionevole certezza che si è verificata una violazione di dati personali: qui, al più tardi il sabato, quando si scopre l'esfiltrazione. Secondo le linee guida EDPB, un breve periodo di indagine è ammesso, ma non può diventare un pretesto per ritardare.
3. **Rischio**: elevato, per la natura dei dati (servizi sociali, documenti d'identità), il numero di interessati, la probabile pubblicazione.
4. **Obblighi GDPR**: notifica al Garante entro 72 ore, anche per fasi (art. 33, par. 4); comunicazione agli interessati senza ingiustificato ritardo, eventualmente con comunicazione pubblica se i destinatari sono troppi (art. 34, par. 3, lett. c), con indicazioni pratiche (attenzione a phishing mirato, possibili usi dei documenti); registro delle violazioni.
5. **Obblighi di cybersicurezza**: l'ente rientra nell'ambito della L. 90/2024 (Comune con più di 100.000 abitanti): segnalazione all'ACN entro 24 ore e notifica entro 72 ore.
6. **Denuncia** all'autorità giudiziaria (Polizia postale).
7. **Riscatto**: l'ente pubblico non deve pagare; il pagamento non garantisce né la restituzione né la cancellazione dei dati, alimenta l'attività criminale e solleva profili di responsabilità.
8. **Dopo l'incidente**: analisi delle cause, rafforzamento delle misure (autenticazione forte, segmentazione delle reti, backup isolati, aggiornamenti), aggiornamento della DPIA dei trattamenti coinvolti, verifica del monitoraggio della pubblicazione dei dati.

## Il fornitore coinvolto
Molti incidenti nascono presso i fornitori (attacchi alla catena di fornitura). In questi casi:
- il **responsabile** deve informare il titolare senza ingiustificato ritardo (art. 33, par. 2); il termine contrattuale breve è decisivo;
- le 72 ore per l'ente decorrono, di norma, da quando **l'ente** ne viene a conoscenza, cioè dall'informazione del responsabile; ma se il responsabile tarda, l'ente ne risponde verso gli interessati e può rivalersi contrattualmente;
- se il fornitore serve molti enti, ciascun titolare deve notificare per i propri dati; la notifica coordinata tramite il fornitore è possibile per gli aspetti tecnici, ma la valutazione del rischio è di ciascun titolare;
- l'ente valuta se il fornitore ha rispettato le garanzie dell'art. 28 e le misure concordate.

## Misure di sicurezza: dal minimo al rischio
L'art. 32 non elenca un minimo fisso: le misure devono essere **adeguate al rischio**. Per la PA, le misure minime di sicurezza ICT di AgID costituiscono una base; gli obblighi NIS2 e le indicazioni dell'ACN alzano l'asticella per i soggetti inclusi. Le misure che più spesso mancano negli incidenti analizzati sono note: autenticazione a più fattori per gli accessi remoti e privilegiati, aggiornamento dei sistemi esposti, backup isolati e testati, segmentazione delle reti, monitoraggio dei log, gestione delle utenze dei cessati.

## Riepilogo
- GDPR e cybersicurezza tutelano beni diversi, con autorità, eventi e termini diversi; un incidente può richiedere più notifiche.
- L. 90/2024: segnalazione all'ACN entro 24 ore e notifica entro 72 ore, per gli enti inclusi; referente per la cybersicurezza.
- Nel ransomware con esfiltrazione: rischio elevato, notifica al Garante, comunicazione agli interessati, notifiche all'ACN, denuncia; nessun riscatto.
- Con il fornitore coinvolto: termini contrattuali brevi, valutazione del rischio di ciascun titolare.

## Domande di autoverifica
1. Da quando decorrono le 72 ore in caso di ransomware scoperto di venerdì sera?
2. Quali notifiche deve fare un Comune con 150.000 abitanti colpito da un incidente con esfiltrazione di dati?
3. Perché la comunicazione pubblica può sostituire quella individuale agli interessati?
4. Chi valuta il rischio quando il data breach nasce presso un fornitore comune a più enti?

# 6. Cloud e trasferimenti extra UE

## In questo capitolo
- Riconoscere quando c'è un trasferimento verso un paese terzo.
- Conoscere gli strumenti del capo V GDPR e i loro limiti.
- Valutare l'uso di servizi cloud di fornitori extra UE.

## Perché ci interessa
Posta elettronica, produttività, videoconferenze, piattaforme di IA generativa: molti servizi usati dagli enti sono offerti da società con sede o capogruppo fuori dall'Unione. Anche quando i dati sono "in Europa", l'assistenza da remoto o le richieste di autorità straniere possono configurare trasferimenti o rischi equivalenti.

## Che cos'è un trasferimento
C'è un **trasferimento** quando un titolare o responsabile soggetto al GDPR **trasmette o rende disponibili** dati personali a un altro soggetto (titolare, contitolare o responsabile) situato in un **paese terzo** o a un'organizzazione internazionale. Anche l'accesso da remoto da un paese terzo, ad esempio per assistenza tecnica, è un trasferimento.

## Gli strumenti del capo V
| Strumento | Articolo | Nota |
|---|---|---|
| Decisione di adeguatezza | art. 45 | La Commissione riconosce un livello di protezione adeguato; per gli USA, il **Data Privacy Framework** (decisione del 10 luglio 2023), valido per le organizzazioni certificate |
| Clausole contrattuali tipo (SCC) | art. 46, par. 2, lett. c | Decisione di esecuzione (UE) 2021/914; richiedono una valutazione d'impatto del trasferimento (TIA) e, se necessario, misure supplementari |
| Norme vincolanti d'impresa (BCR) | art. 47 | Per i trasferimenti nei gruppi societari |
| Deroghe per situazioni specifiche | art. 49 | Interpretazione restrittiva: non per trasferimenti sistematici e ripetitivi |

## La lezione di Schrems II
Nella sentenza **C-311/18** (*Schrems II*, 16 luglio 2020) la CGUE ha invalidato il precedente accordo UE-USA (Privacy Shield) e ha stabilito che chi usa le clausole contrattuali tipo deve verificare, caso per caso, se il diritto del paese terzo garantisce un livello di protezione sostanzialmente equivalente, adottando se necessario **misure supplementari** (tecniche, contrattuali, organizzative). L'EDPB ha tradotto questo obbligo nelle **Raccomandazioni 01/2020** sulle misure supplementari.

## Il Data Privacy Framework oggi
Il Data Privacy Framework è stato confermato dal Tribunale dell'Unione con la sentenza del 3 settembre 2025 nella causa **T-553/23** (*Latombe c. Commissione*). Contro la sentenza è stato proposto **appello** alla Corte di giustizia (causa **C-703/25 P**), che risulta pendente all'8 dicembre 2026. Il quadro quindi è in vigore, ma non stabile: la Corte ha già invalidato due accordi precedenti.

> **In pratica.** Per un ente pubblico la scelta prudente è: preferire servizi con dati e assistenza nell'UE, qualificati dall'ACN; quando si usa un fornitore extra UE, verificare la base del trasferimento (certificazione DPF della società specifica o SCC con TIA), documentarla, prevedere misure supplementari come la **cifratura con chiavi gestite dall'ente** e pianificare un'alternativa nel caso in cui il quadro venga invalidato.

## Il cloud per la PA
Oltre al GDPR, l'ente deve rispettare le regole nazionali sul cloud per la PA: **classificazione** dei dati e dei servizi (ordinari, critici, strategici) e utilizzo di servizi **qualificati** dall'ACN per il livello corrispondente. Per i dati e i servizi strategici e critici valgono requisiti più stringenti, anche di localizzazione e controllo.

## Caso: la suite di produttività in cloud
**Fatto.** Il Comune di Pratoalto vuole adottare una suite di posta e produttività in cloud di un fornitore con capogruppo statunitense. I dati sono ospitati in data center nell'UE; il supporto tecnico di terzo livello può accedere da remoto dagli USA; il fornitore raccoglie dati di diagnostica sull'uso.

**Questione.** L'adozione è lecita e a quali condizioni?

**Norma.** Capo V GDPR; art. 28; decisione di adeguatezza DPF; SCC 2021/914; C-311/18; regole ACN sul cloud.

**Interpretazioni.** Una tesi: i dati sono nell'UE, quindi non c'è trasferimento. Ma l'accesso da remoto dagli USA è un trasferimento; e i dati di diagnostica possono essere trattati dal fornitore come titolare.

**Soluzione motivata.** Lecita se: il servizio è qualificato ACN per la classe dei dati trattati; l'accordo ex art. 28 limita l'uso dei dati alle istruzioni dell'ente e qualifica correttamente i dati di diagnostica (riducendoli al minimo o disattivandoli); i trasferimenti per l'assistenza si fondano sulla certificazione DPF della società destinataria o su SCC con TIA; si adottano misure supplementari (cifratura, accessi di supporto solo su autorizzazione e tracciati); la DPIA, se richiesta dalla natura dei dati, valuta questi aspetti; si prevede una strategia di uscita. Per i dati più delicati (servizi sociali, sanità) l'ente può decidere di usare soluzioni diverse.

## Riepilogo
- Trasferimento è anche l'accesso da remoto da un paese terzo.
- Strumenti: adeguatezza (DPF per le società USA certificate), SCC con TIA, BCR; deroghe solo eccezionali.
- Schrems II impone valutazioni caso per caso e misure supplementari.
- Il DPF è in vigore ma oggetto di appello pendente (C-703/25 P): serve un piano alternativo.
- Nel cloud per la PA valgono anche classificazione dei dati e qualificazione ACN.

## Domande di autoverifica
1. L'assistenza tecnica da remoto dall'India su un server in Italia è un trasferimento? Perché?
2. Che cosa ha richiesto la sentenza Schrems II a chi usa le clausole contrattuali tipo?
3. Qual è lo stato del Data Privacy Framework all'8 dicembre 2026?
4. Indica due misure supplementari utili quando si usa un fornitore extra UE.

# 7. Decisioni automatizzate e IA

## In questo capitolo
- Applicare l'art. 22 GDPR alle decisioni amministrative automatizzate.
- Conoscere la giurisprudenza della CGUE e del Consiglio di Stato.
- Coordinare GDPR e AI Act (rinvio al corso dedicato).

## Perché ci interessa
Graduatorie calcolate da un software, punteggi di rischio per i controlli fiscali, sistemi che assegnano le domande agli uffici, assistenti basati sull'IA che preparano bozze di provvedimenti: l'automazione entra nell'attività amministrativa. Il GDPR pone limiti precisi quando una decisione con effetti sulla persona è presa da una macchina.

## L'art. 22 GDPR
L'interessato ha diritto di **non essere sottoposto a una decisione basata unicamente sul trattamento automatizzato**, compresa la profilazione, che produca **effetti giuridici** che lo riguardano o che incida **in modo analogo significativamente** sulla sua persona (art. 22, par. 1). Sono ammesse eccezioni, tra cui la decisione **autorizzata dal diritto** dell'Unione o dello Stato membro che preveda misure adeguate a tutela dei diritti (par. 2, lett. b). Per le categorie particolari di dati le decisioni automatizzate sono ammesse solo con il consenso esplicito o per motivi di interesse pubblico rilevante, con misure adeguate (par. 4).

Nella PA quindi una decisione **unicamente** automatizzata richiede una **norma** che la autorizzi, con garanzie come il diritto di ottenere l'intervento umano, di esprimere la propria opinione e di contestare la decisione.

## La giurisprudenza della CGUE
- **C-634/21** (*SCHUFA*, 7 dicembre 2023): il calcolo automatizzato di un **punteggio** di probabilità costituisce una "decisione" ai sensi dell'art. 22 quando un terzo, al quale il punteggio è trasmesso, vi fa **dipendere in modo determinante** la propria decisione. L'"intervento umano" che si limita a recepire il punteggio non basta a escludere l'art. 22.
- **C-203/22** (*Dun & Bradstreet Austria*, 27 febbraio 2025): l'interessato ha diritto a una **spiegazione** della procedura e dei principi concretamente applicati per arrivare alla decisione, in forma comprensibile; il titolare non può limitarsi a comunicare un algoritmo complesso; l'eventuale tutela di segreti commerciali o di dati di terzi va bilanciata, se necessario sotto il controllo dell'autorità o del giudice.

## La giurisprudenza amministrativa
Il **Consiglio di Stato** ha elaborato principi sulle decisioni algoritmiche della PA (sez. VI, n. 2270 dell'8 aprile 2019 e n. 8472 del 13 dicembre 2019), in particolare:
- **conoscibilità** e comprensibilità dell'algoritmo: l'amministrazione deve poter spiegare la regola tecnica e il suo funzionamento;
- **non esclusività** della decisione algoritmica: deve esserci un contributo umano capace di controllare, validare o smentire la decisione automatica;
- **non discriminazione** algoritmica: l'amministrazione deve evitare effetti discriminatori, rettificando i dati e le regole.

## GDPR e AI Act
Quando la decisione è supportata da un **sistema di IA**, al GDPR si sommano il Reg. (UE) 2024/1689 (AI Act) e la L. 132/2025. Per la PA come deployer di sistemi ad alto rischio, tra l'altro: sorveglianza umana competente, valutazione d'impatto sui diritti fondamentali (FRIA, art. 27 AI Act) da coordinare con la DPIA, diritto alla spiegazione delle singole decisioni (art. 86 AI Act). La L. 132/2025 ribadisce che nella PA l'IA è di supporto e la decisione resta della persona responsabile. I dettagli sono nel corso "L'AI Act nel Comune".

## Caso: il punteggio automatico per i contributi
**Fatto.** Il Comune di Valsereno usa una piattaforma che calcola il punteggio delle domande di contributo per l'affitto e genera la graduatoria. Il funzionario la approva in blocco con una determina, senza esaminare le singole posizioni. Una cittadina esclusa chiede perché ha ottenuto un punteggio basso; l'ufficio risponde che "lo ha deciso il sistema secondo il bando".

**Questione.** Il trattamento è conforme?

**Norma.** Art. 22 GDPR; C-634/21; C-203/22; principi del Consiglio di Stato; art. 15, par. 1, lett. h GDPR.

**Interpretazioni.** Si potrebbe sostenere che c'è un intervento umano (la determina). Ma l'approvazione in blocco senza esame è un intervento formale: il punteggio è determinante.

**Soluzione motivata.** La decisione è di fatto unicamente automatizzata e produce effetti giuridici: rientra nell'art. 22. Serve una base normativa che la autorizzi con garanzie (il bando, se regolamento o atto amministrativo generale, deve prevedere i criteri e le garanzie), oppure un vero esame umano. In ogni caso la cittadina ha diritto a una spiegazione comprensibile dei criteri e del loro peso nel suo caso (art. 15, par. 1, lett. h; C-203/22), alla possibilità di contestare e di ottenere il riesame umano. L'ente deve rivedere la procedura: verifica umana almeno dei casi limite e delle esclusioni, documentazione della logica, DPIA (criterio della valutazione o punteggio), informativa che descriva l'esistenza della decisione automatizzata.

## Riepilogo
- L'art. 22 vieta le decisioni unicamente automatizzate con effetti significativi, salvo eccezioni; nella PA serve una norma con garanzie.
- Un punteggio da cui la decisione dipende in modo determinante è una decisione (SCHUFA); l'intervento umano formale non basta.
- L'interessato ha diritto a una spiegazione comprensibile della procedura e dei principi applicati (Dun & Bradstreet).
- Consiglio di Stato: conoscibilità, non esclusività, non discriminazione.
- Con l'IA si aggiungono AI Act e L. 132/2025: FRIA, sorveglianza umana, spiegazione.

## Domande di autoverifica
1. Quando un punteggio calcolato da un sistema è una "decisione" ai sensi dell'art. 22?
2. Quali sono i tre principi del Consiglio di Stato sulle decisioni algoritmiche?
3. Che cosa deve contenere la risposta alla cittadina esclusa dalla graduatoria?
4. Perché la DPIA è necessaria nel caso della piattaforma dei contributi?

# 8. Vigilanza, sanzioni e tutele

## In questo capitolo
- Conoscere i poteri del Garante e il regime delle sanzioni per le PA.
- Valutare i profili di responsabilità civile, erariale, disciplinare e penale.
- Conoscere gli strumenti di tutela dell'interessato.

## Perché ci interessa
Le conseguenze di una violazione non si fermano alla sanzione del Garante. Per l'ente possono esserci risarcimenti e danni d'immagine; per chi ha causato la violazione, responsabilità erariale, disciplinare e talvolta penale. Chi governa l'ente deve saperle valutare per prevenirle.

## I poteri del Garante
Il Garante dispone dei poteri dell'art. 58 GDPR:
- **di indagine**: richieste di informazioni, ispezioni, accesso ai locali e ai dati;
- **correttivi**: avvertimenti, ammonimenti, ingiunzioni a soddisfare le richieste degli interessati o a conformare i trattamenti, limitazione o divieto del trattamento, ordine di comunicare un data breach agli interessati, ordine di rettifica o cancellazione;
- **sanzionatori**: sanzioni amministrative pecuniarie, in aggiunta o in luogo delle misure correttive.

## Le sanzioni e la PA
L'art. 83 prevede due fasce massime: fino a 10 milioni di euro (o il 2% del fatturato) per violazioni come quelle degli obblighi su sicurezza, data breach, DPIA, DPO; fino a 20 milioni (o il 4%) per violazioni dei principi, delle basi giuridiche, dei diritti, dei trasferimenti. L'art. 83, par. 7 lascia agli Stati la scelta se applicare le sanzioni alle autorità pubbliche: **l'Italia le applica**, e il Garante sanziona regolarmente Comuni, ASL, scuole e altri enti.

La sanzione è determinata secondo i criteri dell'art. 83, par. 2: natura, gravità e durata della violazione; carattere doloso o colposo; misure adottate per attenuare il danno; grado di responsabilità e misure tecniche e organizzative; precedenti; cooperazione con l'autorità; categorie di dati; modo in cui l'autorità ha avuto conoscenza della violazione (ad esempio per notifica del titolare).

> **Approfondimento.** Nella sentenza **C-807/21** (*Deutsche Wohnen*, 5 dicembre 2023) la CGUE ha chiarito che una sanzione può essere inflitta solo se la violazione è stata commessa con **dolo o colpa** del titolare; ma il titolare persona giuridica risponde anche delle violazioni commesse dai suoi dipendenti e rappresentanti nell'ambito della sua attività, e non è necessario identificare la persona fisica che ha commesso la violazione. Per la PA significa che l'ente non può difendersi sostenendo che l'errore era "del singolo dipendente", se l'organizzazione non lo ha prevenuto.

## Le tutele dell'interessato
| Strumento | Fonte | Nota |
|---|---|---|
| Reclamo al Garante | art. 77 GDPR; artt. 140-bis e ss. Codice | Gratuito; il Garante decide e può adottare provvedimenti correttivi e sanzionatori |
| Ricorso giurisdizionale contro il titolare | art. 79 GDPR; art. 152 Codice | Davanti al tribunale ordinario |
| Ricorso contro le decisioni del Garante | art. 78 GDPR; art. 152 Codice | Davanti al tribunale ordinario |
| Risarcimento del danno | art. 82 GDPR | Danno materiale o immateriale |

Sul risarcimento, nella sentenza **C-300/21** (*Österreichische Post*, 4 maggio 2023) la CGUE ha stabilito che la mera violazione del GDPR non basta: l'interessato deve provare di aver subito un **danno** e il **nesso causale**; ma il diritto al risarcimento del danno immateriale **non** può essere subordinato a una **soglia di gravità** fissata dal diritto nazionale. Il titolare è esonerato se dimostra che l'evento dannoso non gli è in alcun modo imputabile (art. 82, par. 3).

## Le responsabilità delle persone
- **Responsabilità erariale**: se l'ente paga una sanzione o un risarcimento a causa della condotta di un dipendente o amministratore con **dolo o colpa grave**, la Corte dei conti può condannare il responsabile a rifondere il danno. La nozione di colpa grave è stata ridefinita dalla L. 7 gennaio 2026, n. 1, che ha modificato l'art. 1 della L. 20/1994: verifica il testo vigente per la valutazione dei casi concreti.
- **Responsabilità disciplinare**: la violazione delle istruzioni e delle policy dell'ente (accessi per curiosità, invii non autorizzati, mancata segnalazione di un incidente) è rilevante sul piano disciplinare secondo il codice di comportamento e i contratti collettivi.
- **Responsabilità penale**: il Codice privacy prevede reati come il trattamento illecito di dati (art. 167), la comunicazione e diffusione illecita di dati oggetto di trattamento su larga scala (art. 167-bis), l'acquisizione fraudolenta di tali dati (art. 167-ter), la falsità nelle dichiarazioni al Garante (art. 168); il codice penale punisce, tra l'altro, l'accesso abusivo a un sistema informatico (art. 615-ter c.p.).

## Caso: la sanzione per la graduatoria pubblicata
**Fatto.** Il Garante sanziona un Comune per aver pubblicato per due anni sul sito una graduatoria per l'assegnazione di alloggi popolari con nomi, ISEE e indicazioni di invalidità. Il dirigente aveva firmato la determina senza leggere l'allegato; l'ente non aveva procedure né formazione sulle pubblicazioni.

**Questione.** Quali responsabilità?

**Analisi.**
1. **Ente**: violazione dei principi (minimizzazione, limitazione della conservazione), della base giuridica per la diffusione (art. 2-ter) e del divieto di diffusione dei dati sanitari (art. 2-septies): fascia più alta dell'art. 83. Rileva la mancanza di misure organizzative (C-807/21: l'ente risponde della condotta dei suoi dipendenti).
2. **Interessati**: reclamo già presentato; possibili azioni risarcitorie per il danno immateriale, da provare (C-300/21).
3. **Dirigente**: possibile responsabilità erariale per la sanzione pagata, se la condotta integra colpa grave secondo la nozione vigente; possibile responsabilità disciplinare.
4. **Vertice**: la mancanza di procedure e formazione è una carenza organizzativa che il vertice deve correggere; la sua rilevanza individuale dipende dalle competenze attribuite.

## Riepilogo
- Il Garante ha poteri di indagine, correttivi e sanzionatori; in Italia le sanzioni si applicano anche alle PA.
- Sanzione solo con dolo o colpa, ma l'ente risponde delle violazioni del suo personale (C-807/21).
- Tutele: reclamo, ricorso, risarcimento; il danno immateriale va provato ma senza soglie di gravità (C-300/21).
- Le persone possono rispondere sul piano erariale, disciplinare e penale.

## Domande di autoverifica
1. L'Italia applica le sanzioni del GDPR alle pubbliche amministrazioni?
2. Che cosa ha chiarito la CGUE in Deutsche Wohnen?
3. Un cittadino chiede il risarcimento sostenendo che la sola violazione basta. Ha ragione?
4. Quando un dipendente può essere chiamato a rifondere all'ente la sanzione pagata?

# 9. Questioni aperte e dove aggiornarsi

## In questo capitolo
- Conoscere le principali questioni aperte al dicembre 2026.
- Sapere dove seguire l'evoluzione della materia.

## Le questioni aperte
| Questione | Stato all'8 dicembre 2026 | Che cosa osservare |
|---|---|---|
| Digital Omnibus sul GDPR | Posizione del Consiglio del 21 ottobre 2026; Parlamento senza posizione; triloghi non avviati | Definizione di dato personale, data breach (96 ore, punto unico), IA, DPIA a livello UE |
| Reg. (UE) 2025/2518 | In vigore, applicabile dal 2 aprile 2027 | Effetti sui reclami transfrontalieri |
| Data Privacy Framework | In vigore; appello C-703/25 P pendente | Esito dell'appello e piani di uscita |
| Pseudonimizzazione | Sentenza C-413/23 P; linee guida EDPB 01/2025 non ancora definitive | Versione finale delle linee guida |
| IA nella PA | AI Act in applicazione graduale; L. 132/2025 | Linee guida, coordinamento FRIA-DPIA |
| Cybersicurezza nella PA | D.lgs. 138/2024 e L. 90/2024 in applicazione | Determinazioni ACN, coordinamento delle notifiche |
| Trasparenza e privacy | Linee guida del Garante del 2014 ancora vigenti; giurisprudenza sulla pubblicazione | Eventuali nuove linee guida |

## Dove aggiornarsi
- **Garante**: sito istituzionale, newsletter, provvedimenti e pareri sull'accesso civico; relazione annuale al Parlamento.
- **EDPB**: linee guida, pareri, decisioni vincolanti, consultazioni pubbliche (edpb.europa.eu).
- **CGUE**: giurisprudenza su curia.europa.eu e su EUR-Lex.
- **Normattiva** ed **EUR-Lex**: testi vigenti e consolidati.
- **ACN** e **AgID**: indicazioni su cybersicurezza, cloud e misure di sicurezza.
- **Consiglio di Stato e TAR**: giurisprudenza amministrativa su accesso, trasparenza e decisioni algoritmiche (giustizia-amministrativa.it).

> **In pratica.** Un buon modello organizzativo prevede un aggiornamento periodico (ad esempio trimestrale) curato dal DPO o dalla sua struttura di supporto, con una sintesi per i dirigenti delle novità rilevanti per l'ente e delle azioni che ne derivano.

# Glossario

**Accordo di contitolarità.** Accordo interno tra contitolari che ripartisce le responsabilità (art. 26).

**ACN.** Agenzia per la cybersicurezza nazionale; riceve le notifiche degli incidenti dei soggetti obbligati e qualifica i servizi cloud per la PA.

**Clausole di apertura.** Disposizioni del GDPR che lasciano agli Stati spazi di regolazione.

**Consultazione preventiva.** Consultazione del Garante prima di un trattamento la cui DPIA indica un rischio residuo elevato (art. 36).

**Data Privacy Framework.** Quadro UE-USA basato sulla decisione di adeguatezza del 10 luglio 2023, per le organizzazioni statunitensi certificate.

**Decisione unicamente automatizzata.** Decisione presa senza un intervento umano significativo (art. 22).

**Designazione interna.** Attribuzione di compiti e funzioni connessi al trattamento a persone designate (art. 2-quaterdecies Codice).

**Esfiltrazione.** Sottrazione di dati da un sistema da parte di un aggressore.

**FRIA.** Valutazione d'impatto sui diritti fondamentali per i sistemi di IA ad alto rischio (art. 27 AI Act).

**Misure supplementari.** Misure tecniche, contrattuali e organizzative che integrano gli strumenti di trasferimento (Raccomandazioni EDPB 01/2020).

**NIS2.** Direttiva (UE) 2022/2555 sulla sicurezza delle reti e dei sistemi informativi, recepita con il D.lgs. 138/2024.

**Primato del diritto dell'Unione.** Principio per cui la norma UE prevale sulla norma interna incompatibile.

**Ransomware.** Software malevolo che cifra i dati e chiede un riscatto, spesso con esfiltrazione e minaccia di pubblicazione.

**Referente per la cybersicurezza.** Figura prevista dalla L. 90/2024, art. 8: opera nella struttura per la cybersicurezza dell'ente ed è il punto di contatto unico con l'ACN; può coincidere con il responsabile per la transizione digitale.

**SCC.** Clausole contrattuali tipo per i trasferimenti verso paesi terzi (decisione di esecuzione (UE) 2021/914).

**TIA.** Valutazione d'impatto del trasferimento: analisi del diritto e delle prassi del paese terzo.

**Trasferimento.** Trasmissione o messa a disposizione di dati personali a un soggetto in un paese terzo, anche tramite accesso da remoto.

# Soluzioni delle domande di autoverifica

## Capitolo 1
1. Non pubblicare i dati sanitari: il divieto di diffusione dell'art. 2-septies, c. 8, e i principi del GDPR prevalgono; la norma regionale va interpretata in modo conforme o disapplicata se incompatibile; coinvolgere DPO e ufficio legale.
2. Perché consente di conciliare l'accesso pubblico ai documenti con la protezione dei dati: le norme sulla trasparenza operano dentro il sistema del GDPR.
3. Il GDPR per le attività amministrative (es. accertamento di violazioni al Codice della strada) e il D.lgs. 51/2018 per la prevenzione e la repressione dei reati.
4. Proposta in negoziato: posizione del Consiglio del 21 ottobre 2026, Parlamento senza posizione; nessuna modifica in vigore.

## Capitolo 2
1. Contitolarità: decisione congiunta di finalità e mezzi essenziali (criteri, piattaforma, conservazione). Titolare-responsabile: un ente svolge il servizio per conto degli altri seguendo le loro istruzioni.
2. Di norma no: se gestisce il servizio in proprio verso gli utenti, con margini decisionali, è titolare dei dati degli utenti per quel servizio.
3. Il consigliere, che ha usato i dati per finalità estranee al mandato e li ha diffusi illecitamente; l'ente deve valutare se le sue misure di accesso erano adeguate.
4. Che l'obbligo di informare sui destinatari si valuta dalla prospettiva del titolare al momento della raccolta: anche se per il destinatario i dati possono non essere personali, il titolare deve indicarlo.

## Capitolo 3
1. Descrizione sistematica; necessità e proporzionalità; rischi per i diritti e le libertà; misure.
2. Perché le finalità amministrative e quelle di prevenzione e repressione dei reati hanno regimi, basi, tempi e accessi diversi.
3. Ad esempio: fatta dopo la decisione; rischi per l'ente invece che per le persone; nessuna analisi delle alternative; parere del DPO assente; nessun riesame.
4. Quando, nonostante le misure, il rischio residuo resta elevato (art. 36).

## Capitolo 4
1. Consente di attribuire compiti e funzioni a persone designate (es. dirigenti); non sposta la titolarità né la responsabilità esterna dell'ente.
2. Perché determina mezzi e misure dei trattamenti: il DPO finirebbe per sorvegliare le proprie scelte (conflitto di interesse).
3. Ad esempio: RPD interno nelle more di quello esterno; RPD unico per più enti; allineamento tra contratto, designazione e comunicazione al Garante; risorse e coinvolgimento.
4. Quando lo consentono la struttura organizzativa e la dimensione degli enti (art. 37, par. 3), garantendo risorse e coinvolgimento effettivo in ciascun ente.

## Capitolo 5
1. Dal momento in cui l'ente ha una ragionevole certezza che si è verificata una violazione di dati personali; un breve periodo di indagine è ammesso.
2. Notifica al Garante entro 72 ore; comunicazione agli interessati se il rischio è elevato; segnalazione all'ACN entro 24 ore e notifica entro 72 ore (L. 90/2024); denuncia all'autorità giudiziaria.
3. Perché, se la comunicazione individuale richiede sforzi sproporzionati, l'art. 34, par. 3, lett. c consente una comunicazione pubblica ugualmente efficace.
4. Ciascun titolare, per i propri dati; il fornitore deve fornire le informazioni.

## Capitolo 6
1. Sì: l'accesso da remoto da un paese terzo rende disponibili i dati a un soggetto in quel paese.
2. Di verificare caso per caso il livello di protezione del paese terzo e, se necessario, adottare misure supplementari.
3. In vigore, confermato dal Tribunale (T-553/23, 3 settembre 2025); appello C-703/25 P pendente.
4. Ad esempio: cifratura con chiavi gestite dall'ente; accessi di supporto solo su autorizzazione e tracciati; minimizzazione dei dati di diagnostica.

## Capitolo 7
1. Quando la decisione del terzo (o dell'ente) dipende in modo determinante da quel punteggio (C-634/21).
2. Conoscibilità e comprensibilità; non esclusività della decisione algoritmica; non discriminazione.
3. Una spiegazione comprensibile della procedura e dei criteri applicati nel suo caso, con il loro peso; la possibilità di contestare e di ottenere un riesame umano.
4. Perché ricorrono più criteri: valutazione o punteggio, decisioni automatizzate con effetti giuridici, dati sensibili e interessati vulnerabili.

## Capitolo 8
1. Sì: l'Italia ha scelto di applicarle (art. 83, par. 7).
2. Che la sanzione richiede dolo o colpa del titolare, ma la persona giuridica risponde delle violazioni del proprio personale senza bisogno di identificare la persona fisica responsabile.
3. No: deve provare il danno e il nesso causale; ma il danno immateriale non può essere subordinato a una soglia di gravità (C-300/21).
4. Quando la sua condotta, con dolo o colpa grave, ha causato il danno erariale, e la Corte dei conti lo accerta.

# Per approfondire

## Fonti normative
- Regolamento (UE) 2016/679 (GDPR): http://data.europa.eu/eli/reg/2016/679/oj
- D.lgs. 30 giugno 2003, n. 196 (Codice privacy), su Normattiva: artt. 2-ter, 2-sexies, 2-septies, 2-octies, 2-undecies, 2-quaterdecies, 140-bis e ss., 152, 166, 167-168.
- D.lgs. 18 maggio 2018, n. 51 (attuazione della direttiva (UE) 2016/680).
- Regolamento (UE) 2025/2518, norme procedurali per l'applicazione del GDPR: http://data.europa.eu/eli/reg/2025/2518/oj
- D.lgs. 4 settembre 2024, n. 138 (recepimento NIS2) e L. 28 giugno 2024, n. 90 (cybersicurezza), su Normattiva.
- D.l. 8 ottobre 2021, n. 139, art. 9 (anche per la sospensione dei sistemi di riconoscimento facciale), su Normattiva.
- D.lgs. 18 agosto 2000, n. 267 (TUEL), art. 43; L. 14 gennaio 1994, n. 20, art. 1, come modificato dalla L. 7 gennaio 2026, n. 1.
- Regolamento (UE) 2024/1689 (AI Act) e L. 23 settembre 2025, n. 132.
- Decisione di esecuzione (UE) 2021/914 (clausole contrattuali tipo per i trasferimenti); decisione di adeguatezza UE-USA del 10 luglio 2023 (Data Privacy Framework).

## Giurisprudenza
- CGUE, C-311/18, Facebook Ireland e Schrems (Schrems II), 16 luglio 2020.
- CGUE, C-300/21, Österreichische Post, 4 maggio 2023.
- CGUE, C-683/21, Nacionalinis visuomenės sveikatos centras, 5 dicembre 2023.
- CGUE, C-807/21, Deutsche Wohnen, 5 dicembre 2023.
- CGUE, C-634/21, SCHUFA Holding (Scoring), 7 dicembre 2023.
- CGUE, C-203/22, Dun & Bradstreet Austria, 27 febbraio 2025.
- CGUE, C-413/23 P, EDPS c. SRB, 4 settembre 2025.
- Tribunale UE, T-553/23, Latombe c. Commissione, 3 settembre 2025; appello C-703/25 P (pendente).
- Consiglio di Stato, sez. VI, n. 2270 dell'8 aprile 2019 e n. 8472 del 13 dicembre 2019.

## Documenti del Garante, dell'EDPB e di altre autorità
- Garante, Documento di indirizzo su designazione, posizione e compiti del RPD in ambito pubblico, provv. n. 186 del 29 aprile 2021 (doc. web 9589104).
- Garante, Elenco delle tipologie di trattamenti soggetti a DPIA, provv. n. 467 dell'11 ottobre 2018.
- EDPB, Linee guida 07/2020 su titolare e responsabile; 9/2022 sulla notifica dei data breach; 3/2019 sulla videosorveglianza; 01/2025 sulla pseudonimizzazione (versione per la consultazione).
- EDPB, Raccomandazioni 01/2020 sulle misure supplementari per i trasferimenti.
- EDPB-GEPD, Parere congiunto 2/2026 sulla proposta Digital Omnibus.
- Gruppo di lavoro Art. 29, WP248 rev.01 sulla DPIA.
- ANAC, Piano nazionale anticorruzione 2018 (rapporti tra RPCT e RPD).
- ACN, Guida alla notifica degli incidenti al CSIRT Italia.
