---
titolo: Il GDPR nella Pubblica Amministrazione
sottotitolo: Applicare le regole nel proprio settore
livello: Livello medio
autore: Giovanni D'Addabbo
data: dicembre 2026
lingua: it
---

# Come usare questo libro

## A chi si rivolge
Questo libro è per chi, in un ente pubblico, non solo tratta dati ma **organizza** il modo in cui il proprio settore li tratta: dirigenti, responsabili di servizio e posizioni organizzative, referenti privacy di settore, RUP che affidano servizi in cui il fornitore tratta dati personali. Vale anche per gli amministratori che vogliono capire le scelte che firmano.

## Che cosa devi già sapere
Il livello medio parte dal profilo d'uscita del livello base: sai che cos'è un dato personale e quali sono le categorie particolari e giudiziarie; conosci i ruoli (titolare, responsabile, persona autorizzata, interessato, DPO), i principi dell'art. 5, la differenza tra comunicazione e diffusione; sai riconoscere una richiesta dell'interessato e un data breach. Il capitolo 0 ripassa in tre pagine ciò che serve.

## Che cosa saprai fare alla fine
Al termine del livello medio saprai:

1. individuare la base giuridica di un trattamento dell'ente (art. 6, par. 1, lett. c ed e; par. 3; art. 2-ter Codice) e, per i dati particolari e giudiziari, la condizione dell'art. 9 o dell'art. 10 con le norme del Codice (artt. 2-sexies e 2-octies);
2. redigere o controllare un'informativa conforme agli artt. 13-14 per un servizio dell'ente;
3. gestire una richiesta di accesso ai dati (art. 15) o di cancellazione (art. 17) nei termini dell'art. 12, distinguendola dall'accesso documentale e dall'accesso civico;
4. applicare i principi di minimizzazione e pertinenza alla pubblicazione online di un atto e al bilanciamento in caso di accesso civico generalizzato;
5. impostare l'affidamento di un servizio a un fornitore che tratta dati: ruolo, accordo ex art. 28, verifica delle garanzie;
6. compilare una scheda del registro dei trattamenti (art. 30) e riconoscere quando un trattamento richiede una DPIA;
7. applicare la procedura di gestione di un data breach: raccolta dei fatti, prima valutazione del rischio, documentazione, coinvolgimento del DPO;
8. applicare le regole sul trattamento dei dati dei dipendenti e sui controlli a distanza.

## Come è organizzato
Dopo il ripasso, i capitoli seguono il ciclo di vita di un trattamento: perché è lecito (capitolo 1), come si informa il cittadino (2), come si rispettano i suoi diritti (3), che cosa si può pubblicare o dare a terzi (4), come si affida a un fornitore (5), come si documenta e si progetta (6), che cosa si fa quando c'è un incidente (7). L'ultimo capitolo è dedicato ai dati dei dipendenti, un ambito in cui l'ente è titolare come datore di lavoro.

Oltre ai riquadri del livello base trovi i riquadri **Approfondimento**, con precisazioni, eccezioni e orientamenti. Le norme sono aggiornate all'8 dicembre 2026.

## Quanto tempo serve
In aula circa 7 ore, compreso il test. Da solo, un'ora e mezza per capitolo con gli esercizi.

## Avvertenza
Questo libro è informazione didattica e non sostituisce la consulenza legale sui casi concreti. Per le decisioni nel tuo settore coinvolgi il DPO dell'ente.

# 0. Ripasso mirato

## I concetti del livello base che useremo
| Concetto | In una riga |
|---|---|
| Dato personale | Qualsiasi informazione su una persona fisica identificata o identificabile (art. 4, n. 1) |
| Categorie particolari | Dati dell'art. 9: salute, origine etnica, opinioni politiche, religione, sindacato, genetici, biometrici identificativi, vita e orientamento sessuale |
| Dati giudiziari | Condanne penali, reati, misure di sicurezza (art. 10) |
| Titolare | Chi decide finalità e mezzi; nella PA l'ente |
| Responsabile del trattamento | Soggetto esterno che tratta i dati per conto del titolare |
| Persona autorizzata | Chi tratta dati sotto l'autorità del titolare, con istruzioni |
| DPO | Consiglia, sorveglia, fa da contatto; obbligatorio nella PA |
| Comunicazione e diffusione | A soggetti determinati; a soggetti indeterminati |
| Accountability | Rispettare il GDPR e poterlo dimostrare |

## Tre precisazioni rispetto al livello base
Al livello base alcune regole sono state presentate in prima approssimazione. Ora le precisiamo.

1. **"La PA non chiede il consenso."** Più precisamente: la PA fonda i trattamenti per i suoi compiti sull'obbligo legale o sul compito di interesse pubblico, che devono avere una base in una norma (legge, regolamento, atto amministrativo generale) o, in certi limiti, nel compito attribuito all'ente (art. 2-ter, comma 1-bis). Il consenso resta possibile per attività facoltative e, in casi limitati, come condizione per i dati particolari.
2. **"I dati pseudonimizzati sono dati personali."** Per chi ha la chiave lo sono sempre. Per un destinatario che non ha alcun mezzo ragionevole per reidentificare le persone, la valutazione può essere diversa: lo vedrai al livello avanzato.
3. **"Il dipendente segnala, l'ente decide."** Resta vero. Ma chi dirige un settore partecipa alla decisione: raccoglie i fatti, valuta con il DPO, attua le misure. Il capitolo 7 ti dà gli strumenti.

## Domande di autoverifica
1. Chi è il titolare dei trattamenti svolti da un ufficio comunale?
2. Che differenza c'è tra comunicazione e diffusione?
3. Che cosa significa accountability?

# 1. Le basi giuridiche nella PA con precisione

## In questo capitolo
- Individuare la base giuridica di un trattamento dell'ente.
- Leggere correttamente l'art. 2-ter del Codice privacy.
- Individuare la condizione di liceità per i dati particolari e giudiziari.

## Perché ci interessa
L'ufficio cultura vuole creare un archivio dei cittadini che partecipano agli eventi, per invitarli alle iniziative successive. L'ufficio tributi vuole incrociare i dati delle utenze idriche con quelli TARI per trovare chi non paga. I servizi sociali vogliono condividere con l'ASL i dati dei minori seguiti. Tre trattamenti diversi, tre risposte diverse alla domanda "su che base?". Senza una risposta precisa il trattamento è illecito, anche se l'obiettivo è giusto.

## Il quadro: art. 6, par. 1 e par. 3
Il GDPR elenca sei basi giuridiche (art. 6, par. 1). Per i trattamenti con cui l'ente svolge i suoi compiti contano:
- **lett. c)**: il trattamento è necessario per adempiere un **obbligo legale** al quale è soggetto il titolare;
- **lett. e)**: il trattamento è necessario per l'esecuzione di un **compito di interesse pubblico** o connesso all'**esercizio di pubblici poteri** di cui è investito il titolare.

Per queste due basi l'art. 6, par. 3 aggiunge un requisito: la base deve essere **stabilita dal diritto dell'Unione o dello Stato membro**. Quel diritto ne determina la finalità e può contenere disposizioni specifiche (tipi di dati, interessati, soggetti a cui comunicarli, periodi di conservazione). La norma deve perseguire un obiettivo di interesse pubblico ed essere proporzionata.

Due parole chiave: **necessario** (non basta che il trattamento sia utile o comodo: deve servire davvero allo scopo) e **stabilita dal diritto** (non basta la volontà dell'ufficio).

## L'art. 2-ter del Codice privacy
In Italia l'art. 2-ter del Codice dice da quali fonti può venire la base giuridica per i compiti pubblici. Il testo è in vigore dall'8 dicembre 2021, dopo il D.l. 139/2021 convertito dalla L. 205/2021.

| Comma | Contenuto in sintesi |
|---|---|
| 1 | La base giuridica dell'art. 6, par. 3, lett. b) è costituita da una norma di legge o, nei casi previsti dalla legge, di regolamento, o da **atti amministrativi generali** |
| 1-bis | Per le pubbliche amministrazioni dell'art. 1, comma 2, del D.lgs. 165/2001 (e per alcuni altri soggetti pubblici e società a controllo pubblico) il trattamento è **anche** consentito se necessario per l'adempimento di un compito di interesse pubblico o per l'esercizio di pubblici poteri **attribuiti**; la finalità, se non espressamente prevista da una norma, è indicata dall'amministrazione in coerenza con il compito; il trattamento deve rispettare l'art. 6 GDPR e non deve arrecare un pregiudizio effettivo e concreto ai diritti e alle libertà degli interessati |
| 2 | La **comunicazione** tra titolari di dati diversi da quelli degli artt. 9 e 10, per compiti pubblici, è ammessa se prevista ai sensi del comma 1 o se necessaria ai sensi del comma 1-bis |
| 3 | La **diffusione** e la comunicazione a soggetti che intendono trattare i dati per **altre finalità** sono ammesse se previste ai sensi del comma 1, o se necessarie ai sensi del comma 1-bis; in questo secondo caso il Garante deve esserne informato almeno dieci giorni prima |
| 4 | Definizioni di comunicazione e diffusione |

> **Approfondimento.** Il comma 1-bis, introdotto nel 2021, ha ampliato i margini della PA: non serve sempre una norma che preveda il singolo trattamento, purché il trattamento sia **necessario** per un compito che una norma attribuisce all'ente. Ma il comma non è una "delega in bianco": il compito deve essere attribuito dalla legge, il trattamento deve essere necessario e proporzionato, e restano tutti i principi dell'art. 5. Inoltre il comma 1-bis **non basta** per i dati particolari e giudiziari, che richiedono le condizioni e le norme specifiche viste più avanti (artt. 2-sexies e 2-octies).

## I dati particolari: art. 9 e art. 2-sexies
Il trattamento delle categorie particolari è **vietato** (art. 9, par. 1), salvo che ricorra una delle condizioni del par. 2. Per l'ente le più frequenti sono:

| Condizione (art. 9, par. 2) | Uso tipico nell'ente |
|---|---|
| b) obblighi in materia di diritto del lavoro e protezione sociale | Dati sanitari dei dipendenti, assenze per malattia, legge 104 |
| g) motivi di **interesse pubblico rilevante** sulla base del diritto dell'Unione o nazionale | Servizi sociali, sostegno alla disabilità, accesso documentale con dati sanitari |
| h) medicina del lavoro, assistenza sanitaria o sociale | Sorveglianza sanitaria dei dipendenti, servizi socio-sanitari |
| f) accertare, esercitare o difendere un diritto in sede giudiziaria | Contenzioso dell'ente |
| a) consenso esplicito | Raro: attività davvero facoltative |

Per la lettera g) l'art. 2-sexies del Codice precisa che i trattamenti per motivi di interesse pubblico rilevante sono ammessi se previsti dal diritto dell'Unione o da disposizioni di legge, di regolamento o da atti amministrativi generali che specifichino **i tipi di dati**, **le operazioni eseguibili**, **il motivo di interesse pubblico rilevante** e le **misure appropriate e specifiche** a tutela degli interessati. Il comma 2 dello stesso articolo elenca le materie in cui l'interesse pubblico è considerato rilevante (tra cui servizi sociali, istruzione, accesso ai documenti, stato civile e anagrafe, cittadinanza, rapporti di lavoro).

Per i dati genetici, biometrici e relativi alla salute vale anche l'art. 2-septies: servono le **misure di garanzia** adottate dal Garante, e la diffusione è sempre vietata (comma 8).

## I dati giudiziari: art. 10 e art. 2-octies
I dati relativi a condanne penali e reati possono essere trattati solo sotto il controllo dell'autorità pubblica o se il trattamento è autorizzato dal diritto dell'Unione o degli Stati membri con garanzie appropriate (art. 10). L'art. 2-octies del Codice precisa che, fuori dal controllo dell'autorità pubblica, il trattamento è consentito **solo se autorizzato da una norma di legge o, nei casi previsti dalla legge, di regolamento**, e indica alcuni casi ammessi, come la verifica dei requisiti di onorabilità o l'idoneità morale di chi partecipa alle gare d'appalto.

> **Attenzione.** Per i dati particolari e giudiziari non basta l'art. 6. Servono **due condizioni**: una base dell'art. 6 (per la PA di regola la lett. c o e) **e** una condizione dell'art. 9 o dell'art. 10, con la norma del Codice che la specifica. È l'errore più frequente nelle analisi delle basi giuridiche.

## Il consenso nella PA, con precisione
Il consenso dell'interessato (art. 6, lett. a; art. 7) resta utilizzabile per le attività facoltative dell'ente: newsletter, foto e video agli eventi, iniziative di partecipazione volontarie. In questi casi deve essere **libero, specifico, informato, inequivocabile**, documentato e **revocabile** in ogni momento, con la stessa facilità con cui è stato dato. Il rifiuto o la revoca non devono avere conseguenze sul servizio.

> **Attenzione.** Non mescolare basi giuridiche: se un trattamento è obbligatorio, "aggiungere il consenso per sicurezza" crea un problema, perché in caso di revoca si dovrebbe smettere un trattamento che invece è dovuto.

## Esempio svolto: le tre richieste del capitolo
1. **Archivio dei partecipanti agli eventi culturali per inviti futuri.** Nessuna norma impone questo trattamento; l'invio di inviti non è necessario al compito di organizzare l'evento. Base: **consenso** (art. 6, lett. a), raccolto all'iscrizione con una casella separata e non preselezionata, revocabile.
2. **Incrocio tra utenze idriche e TARI per l'accertamento.** L'accertamento dei tributi è un compito attribuito dalla legge al Comune; l'incrocio è necessario se proporzionato e limitato ai dati utili. Base: **compito di interesse pubblico e obbligo legale** (lett. e e c; art. 2-ter). Occorre verificare la norma che consente l'accesso ai dati del gestore idrico, informare (art. 14) e documentare.
3. **Condivisione con l'ASL dei dati dei minori seguiti.** Sono spesso dati sulla salute e sul disagio familiare: servono una base dell'art. 6 (lett. e) e una condizione dell'art. 9 (lett. g o h), con le norme di settore sull'integrazione socio-sanitaria che prevedono la condivisione. La comunicazione di dati particolari tra enti **non** rientra nel comma 2 dell'art. 2-ter: va trovata la norma specifica.

## Riepilogo
- Per i compiti pubblici la base è l'obbligo legale o il compito di interesse pubblico (art. 6, lett. c ed e), stabilita dal diritto (art. 6, par. 3).
- L'art. 2-ter ammette come fonte legge, regolamento o atto amministrativo generale; il comma 1-bis consente i trattamenti necessari per i compiti attribuiti, con limiti precisi.
- Per i dati particolari servono anche una condizione dell'art. 9 e la norma che la specifica (art. 2-sexies); per i dati giudiziari l'art. 10 e l'art. 2-octies.
- La diffusione e la comunicazione per altre finalità richiedono una base specifica (art. 2-ter, comma 3); i dati sulla salute non si diffondono mai.
- Il consenso resta per le attività facoltative e non si "aggiunge per sicurezza".

## Domande di autoverifica
1. Perché, per trattare un certificato medico di un dipendente, non basta l'art. 6?
2. Che cosa ha aggiunto il comma 1-bis dell'art. 2-ter e quali limiti ha?
3. L'ufficio sport vuole pubblicare sul sito le foto dei bambini al centro estivo. Quale base giuridica?
4. Che cosa deve specificare una norma ai sensi dell'art. 2-sexies?

# 2. Informare il cittadino

## In questo capitolo
- Conoscere i contenuti obbligatori dell'informativa (artt. 13 e 14).
- Redigere un'informativa chiara e a più livelli per un servizio dell'ente.
- Riconoscere gli errori più frequenti nelle informative pubbliche.

## Perché ci interessa
Molte informative degli enti pubblici sono testi di tre pagine, uguali per tutti i servizi, piene di riferimenti normativi e povere di informazioni utili: non dicono per quanto tempo si conservano i dati né a chi vengono comunicati. Sono formalmente presenti ma, nella sostanza, non informano. Il principio di trasparenza chiede l'opposto.

## I requisiti di forma (art. 12)
Le informazioni devono essere fornite in forma **concisa, trasparente, intelligibile e facilmente accessibile**, con un **linguaggio semplice e chiaro**, in particolare quando sono destinate ai minori. Possono essere date per iscritto, anche con mezzi elettronici, e oralmente se l'interessato lo chiede.

## I contenuti (art. 13 e art. 14)
L'art. 13 si applica quando i dati sono raccolti **presso l'interessato** (modulo, sportello, servizio online). L'art. 14 quando sono ottenuti **da altri** (un altro ente, una banca dati pubblica, un segnalante).

| Contenuto | Art. 13 | Art. 14 |
|---|---|---|
| Identità e contatti del titolare; contatti del DPO | sì | sì |
| Finalità e base giuridica | sì | sì |
| Categorie di dati trattati | - | sì |
| Destinatari o categorie di destinatari | sì | sì |
| Trasferimenti verso paesi fuori dall'UE e garanzie | sì | sì |
| Periodo di conservazione o criteri per determinarlo | sì | sì |
| Diritti dell'interessato e diritto di reclamo al Garante | sì | sì |
| Se il conferimento è obbligatorio e conseguenze del rifiuto | sì | - |
| Fonte da cui hanno origine i dati | - | sì |
| Esistenza di decisioni automatizzate e logica utilizzata | sì | sì |

## Quando informare
- Art. 13: **nel momento** in cui si raccolgono i dati.
- Art. 14: entro un termine ragionevole e al più tardi **entro un mese**, oppure alla prima comunicazione con l'interessato.

> **Approfondimento.** L'art. 14, par. 5 esclude l'obbligo, tra l'altro, quando l'ottenimento o la comunicazione dei dati sono **espressamente previsti dal diritto** che prevede misure appropriate a tutela dell'interessato, o quando informare risulta impossibile o richiederebbe uno sforzo sproporzionato. Nella PA molti flussi tra enti rientrano nel primo caso, ma l'esenzione va motivata, non presunta; e restano utili le informazioni generali pubblicate sul sito.

## L'informativa a più livelli
Una buona pratica è l'**informativa stratificata**:
1. **primo livello**: poche righe nel modulo o nella pagina del servizio, con titolare, finalità, base giuridica, diritti e link;
2. **secondo livello**: l'informativa completa del servizio, sul sito, con tutti i contenuti dell'art. 13 o 14.

Un'informativa per **servizio** (mensa scolastica, contributi affitti, SUAP, polizia locale) funziona meglio di un'informativa generica per tutto l'ente, perché può indicare tempi e destinatari concreti.

> **Attenzione.** Gli errori più frequenti: citare articoli senza spiegare che cosa succede ai dati; scrivere "i dati saranno conservati per il tempo necessario" senza indicare tempi o criteri; dimenticare il DPO; indicare il consenso come base giuridica di un trattamento obbligatorio; non aggiornare l'informativa quando cambia il fornitore o il servizio.

## Esempio svolto: l'informativa per il servizio di mensa scolastica
Prepariamo i contenuti essenziali.
1. **Titolare**: Comune di Valverde, sede, PEC. **DPO**: contatto e-mail dedicato.
2. **Finalità**: iscrizione e gestione del servizio di refezione scolastica, calcolo delle tariffe, gestione delle diete speciali, riscossione.
3. **Base giuridica**: compito di interesse pubblico (art. 6, lett. e) previsto dalle norme sul diritto allo studio e dal regolamento comunale del servizio; per le diete sanitarie, motivo di interesse pubblico rilevante (art. 9, lett. g; art. 2-sexies, materia dell'istruzione); per le diete religiose, idem, limitatamente alla preparazione del pasto.
4. **Dati trattati**: anagrafici del genitore e dell'alunno, ISEE per la tariffa, certificazioni per le diete.
5. **Destinatari**: gestore del servizio di ristorazione, nominato responsabile del trattamento (riceve solo il tipo di dieta, non la diagnosi); società di riscossione; istituto scolastico per le presenze.
6. **Conservazione**: per la durata dell'iscrizione e, per i dati contabili, per il tempo previsto dalle norme fiscali e dal piano di conservazione dell'ente.
7. **Diritti**: accesso, rettifica, limitazione, opposizione, reclamo al Garante; con le modalità per esercitarli.
8. **Conferimento**: necessario per l'iscrizione; i dati per le diete solo se si chiede la dieta speciale.

## Riepilogo
- L'informativa deve essere concisa, chiara, accessibile (art. 12).
- Art. 13 per i dati raccolti presso l'interessato, art. 14 per quelli ottenuti da altri; contenuti in gran parte comuni.
- L'informativa dell'art. 14 va data entro un mese; le eccezioni del par. 5 vanno motivate.
- L'informativa a più livelli e per servizio è più efficace di un testo unico generico.

## Domande di autoverifica
1. Quali contenuti dell'art. 14 non sono previsti dall'art. 13?
2. Entro quando va data l'informativa se i dati provengono da un altro ente?
3. Indica tre errori frequenti nelle informative degli enti pubblici.

# 3. Gestire i diritti

## In questo capitolo
- Applicare la procedura di gestione delle richieste dell'interessato (art. 12).
- Gestire in concreto una richiesta di accesso (art. 15) e di cancellazione (art. 17).
- Conoscere i limiti dei diritti (art. 23 GDPR, art. 2-undecies Codice).
- Distinguere il diritto di accesso dell'art. 15 dall'accesso documentale e dall'accesso civico.

## Perché ci interessa
Una cittadina chiede "copia di tutti i dati che avete su di me" ai servizi sociali. Nel suo fascicolo ci sono le relazioni dell'assistente sociale, le segnalazioni dei vicini, le comunicazioni con il tribunale per i minorenni, i dati del suo ex marito. Che cosa le si consegna, entro quando, e con quali cautele?

## La procedura (art. 12)
| Passo | Che cosa fare | Riferimento |
|---|---|---|
| 1. Ricevere | Protocollare subito; la richiesta può arrivare in qualsiasi forma | art. 12, par. 2 |
| 2. Identificare | Verificare l'identità; chiedere informazioni ulteriori solo se c'è un dubbio ragionevole | art. 12, par. 6 |
| 3. Qualificare | Capire quale diritto è esercitato e verso quali dati | artt. 15-22 |
| 4. Istruire | Raccogliere i dati da tutti gli uffici e i responsabili esterni; valutare i limiti | art. 12, artt. 23, 2-undecies |
| 5. Rispondere | Entro un mese; proroga di due mesi se complessa, informando entro il primo mese; in caso di diniego, indicare i motivi e la possibilità di reclamo al Garante e di ricorso al giudice | art. 12, par. 3 e 4 |
| 6. Documentare | Registrare la richiesta e la risposta | art. 5, par. 2 |

La risposta è **gratuita**. Se le richieste sono **manifestamente infondate o eccessive**, in particolare per il loro carattere ripetitivo, il titolare può addebitare un contributo spese ragionevole o rifiutare di soddisfarle, ma deve dimostrare il carattere infondato o eccessivo (art. 12, par. 5).

## Il diritto di accesso (art. 15)
L'interessato ha diritto di sapere se l'ente tratta suoi dati e, in caso affermativo, di ottenere: l'accesso ai dati, le finalità, le categorie di dati, i destinatari, il periodo di conservazione, i diritti, la fonte se i dati non sono stati raccolti presso di lui, l'esistenza di decisioni automatizzate. Ha diritto a una **copia** dei dati.

Il diritto alla copia **non deve ledere i diritti e le libertà altrui** (art. 15, par. 4). Nei fascicoli della PA ci sono spesso dati di terzi: familiari, segnalanti, controparti. Questi dati vanno valutati e, se necessario, oscurati.

## Il diritto alla cancellazione (art. 17)
L'interessato può ottenere la cancellazione, tra l'altro, quando i dati non sono più necessari, quando revoca il consenso su cui si basava il trattamento, quando si oppone e non ci sono motivi legittimi prevalenti, quando il trattamento è illecito. Ma il diritto **non si applica** quando il trattamento è necessario per adempiere un obbligo legale o per eseguire un compito di interesse pubblico, per fini di archiviazione nel pubblico interesse, o per l'esercizio o la difesa di un diritto in sede giudiziaria (art. 17, par. 3).

Nella PA, quindi, la cancellazione si applica soprattutto ai trattamenti basati sul consenso (newsletter, foto) e ai dati conservati oltre i tempi necessari. Per gli altri, la risposta corretta è spesso un **diniego motivato**, con l'indicazione della norma che impone il trattamento.

## I limiti dei diritti
L'art. 23 GDPR consente agli Stati di limitare i diritti per salvaguardare interessi importanti (sicurezza pubblica, prevenzione dei reati, tutela dell'interessato o dei diritti altrui, esecuzione delle azioni civili). In Italia l'art. 2-undecies del Codice prevede, tra l'altro, che i diritti non possano essere esercitati quando ne deriverebbe un pregiudizio effettivo e concreto, ad esempio, alla **riservatezza dell'identità di chi segnala illeciti** ai sensi della normativa sul whistleblowing, allo svolgimento di **investigazioni difensive** o all'esercizio di un diritto in sede giudiziaria.

## Tre accessi diversi
| | Accesso dell'interessato | Accesso documentale | Accesso civico generalizzato |
|---|---|---|---|
| Norma | Art. 15 GDPR | L. 241/1990, artt. 22 e ss. | D.lgs. 33/2013, art. 5, c. 2 |
| Chi | L'interessato | Chi ha un interesse diretto, concreto e attuale | Chiunque |
| Oggetto | I propri dati personali | Documenti di un procedimento | Dati e documenti dell'ente |
| Motivazione | Non richiesta | Richiesta | Non richiesta |
| Termine | Un mese, più due | 30 giorni | 30 giorni |
| Dati di terzi | Tutela dei diritti altrui (art. 15, par. 4) | Bilanciamento; per i dati sanitari "pari rango" (art. 60 Codice) | Limite della protezione dei dati (art. 5-bis) |

Una stessa richiesta può essere qualificata in modi diversi: "voglio vedere la relazione che parla di me" può essere un accesso ex art. 15 (ai propri dati) e un accesso documentale (al documento). Qualificare bene la richiesta è il primo passo, e spesso va chiarito con il richiedente.

> **Approfondimento.** Per l'accesso documentale a documenti che contengono dati sanitari o sulla vita sessuale di terzi, l'art. 60 del Codice ammette l'accesso solo se la situazione giuridicamente rilevante che il richiedente vuole tutelare è "di rango almeno pari" ai diritti dell'interessato, oppure consiste in un diritto della personalità o in un altro diritto o libertà fondamentale.

## Esempio svolto: la richiesta della cittadina ai servizi sociali
1. **Ricezione e qualificazione**: è un accesso ex art. 15 ai propri dati. Si protocolla, si informa il DPO.
2. **Identificazione**: la richiesta arriva dalla PEC personale della cittadina, già nota agli uffici; non servono altri documenti.
3. **Istruttoria**: si raccolgono i dati da tutti gli archivi (cartella sociale, protocollo, gestionale dei contributi) e dal responsabile esterno che gestisce il software.
4. **Limiti**: i dati del ex marito e dei vicini segnalanti sono dati di terzi. Le relazioni si consegnano oscurando ciò che lederebbe i diritti altrui (art. 15, par. 4) e l'identità dei segnalanti se ne deriverebbe un pregiudizio; le comunicazioni con l'autorità giudiziaria vanno valutate alla luce delle regole del procedimento giudiziario.
5. **Risposta**: entro un mese, con la copia dei dati, le informazioni dell'art. 15 e la motivazione degli oscuramenti, indicando la possibilità di reclamo al Garante.

## Riepilogo
- Procedura: ricevere, identificare, qualificare, istruire, rispondere entro un mese (più due), documentare.
- Accesso: dati, informazioni, copia; la copia non deve ledere i diritti altrui.
- Cancellazione: non si applica ai trattamenti per obbligo legale o compito pubblico; spesso la risposta è un diniego motivato.
- Limiti: art. 23 GDPR, art. 2-undecies Codice (es. riservatezza del segnalante).
- Accesso art. 15, documentale e civico hanno soggetti, oggetti, termini e limiti diversi.

## Domande di autoverifica
1. Che cosa può fare l'ente di fronte a richieste ripetitive e manifestamente infondate?
2. Un cittadino chiede di cancellare la sua multa dal gestionale della polizia locale. Come rispondi?
3. Indica due differenze tra accesso ex art. 15 GDPR e accesso documentale.
4. Che cosa prevede l'art. 15, par. 4?

# 4. Trasparenza e privacy

## In questo capitolo
- Applicare minimizzazione e pertinenza alla pubblicazione online degli atti.
- Conoscere i tempi e le modalità di pubblicazione (albo, Amministrazione trasparente).
- Bilanciare accesso civico generalizzato e protezione dei dati.

## Perché ci interessa
Il bilanciamento tra trasparenza e protezione dei dati è il terreno in cui gli enti pubblici sbagliano più spesso, in entrambe le direzioni: pubblicando troppo, o rifiutando l'accesso con un generico "per motivi di privacy". Chi dirige un settore deve sapere scrivere atti pubblicabili e motivare le decisioni sulle richieste di accesso.

## Il quadro: D.lgs. 33/2013 e Linee guida del Garante
Il D.lgs. 33/2013 stabilisce che cosa pubblicare in **Amministrazione trasparente**. Alcuni obblighi che riguardano dati personali:

| Obbligo | Articolo | Attenzione |
|---|---|---|
| Titolari di incarichi politici e dirigenziali | artt. 14 | Curriculum, compensi; le dichiarazioni patrimoniali hanno regole e limiti propri |
| Consulenti e collaboratori | art. 15 | Curriculum senza recapiti personali e dati non pertinenti |
| Bandi di concorso, tracce, graduatorie | art. 19 | Nella graduatoria: nominativi e punteggi, non CF, indirizzi, recapiti |
| Contributi e sovvenzioni sopra 1.000 euro | artt. 26-27 | Vietati i dati identificativi da cui si ricavano salute o disagio economico-sociale (art. 26, c. 4) |

Le **Linee guida del Garante del 2014** (provv. n. 243 del 15 maggio 2014) restano il riferimento per applicare questi obblighi. I punti fermi:
1. **verifica della base normativa**: si pubblica un dato personale solo se una norma lo prevede; se non c'è l'obbligo, si pubblica solo in forma anonima;
2. **minimizzazione e pertinenza**: anche se l'atto è da pubblicare, si oscurano i dati non necessari alla finalità di trasparenza;
3. **divieto assoluto** di diffondere dati sulla salute; cautela per gli altri dati particolari e giudiziari;
4. **durata**: di regola cinque anni per i dati in Amministrazione trasparente (D.lgs. 33/2013, art. 8, comma 3), salvo termini diversi; per l'albo, il periodo previsto per la pubblicità legale (per le deliberazioni dei Comuni, 15 giorni: art. 124 TUEL), dopo il quale i dati personali non devono restare consultabili;
5. **indicizzazione**: la sezione Amministrazione trasparente deve essere indicizzabile dai motori di ricerca (D.lgs. 33/2013, art. 9); per gli atti all'albo e per gli altri dati personali pubblicati per finalità diverse dalla trasparenza le Linee guida raccomandano di impedire l'indicizzazione.

> **Attenzione.** "Pubblicazione obbligatoria" non significa "pubblicazione integrale". L'obbligo riguarda l'atto o il dato previsto dalla norma; gli altri dati personali contenuti nel documento vanno oscurati. La responsabilità di scrivere atti già minimizzati è del dirigente che li adotta.

## Tecniche di redazione
- Separare il **dispositivo pubblicabile** dagli **allegati riservati** conservati agli atti.
- Indicare le persone con riferimenti indiretti ("il richiedente di cui all'istanza prot. n. …") o con codici.
- Evitare le motivazioni che rivelano dati particolari: "per gravi motivi di salute" basta; la diagnosi no.
- Nelle graduatorie usare solo nominativo e punteggio, o il codice della domanda dove consentito.
- Programmare la scadenza della pubblicazione nel sistema documentale.

## L'accesso civico generalizzato e il limite della privacy
L'accesso civico generalizzato (art. 5, comma 2) permette a chiunque di chiedere dati e documenti. L'art. 5-bis prevede che sia **rifiutato** se il diniego è necessario per evitare un **pregiudizio concreto** alla protezione dei dati personali (comma 2, lett. a).

Le regole operative:
- se la richiesta riguarda dati di **controinteressati**, l'ente li informa ed essi possono presentare **opposizione** motivata entro dieci giorni (art. 5, comma 5);
- il pregiudizio deve essere **concreto e probabile**, non ipotetico: va valutato caso per caso;
- va preferito l'**accesso parziale** (oscurando i dati personali) al diniego totale, quando basta;
- si considera che i dati ottenuti con l'accesso civico diventano, di fatto, pubblici: chi li riceve può diffonderli; per questo il bilanciamento è più severo che nell'accesso documentale;
- in caso di diniego o di mancata risposta, il richiedente può chiedere il **riesame** al Responsabile della prevenzione della corruzione e della trasparenza (RPCT); se il diniego si fonda sulla protezione dei dati, l'RPCT **sente il Garante**, che si pronuncia entro dieci giorni (art. 5, comma 7).

> **Approfondimento.** I pareri del Garante sulle istanze di accesso civico, pubblicati sul suo sito, sono una fonte molto utile di casi concreti: esposti e segnalazioni, curricula e dati dei dipendenti, verbali di concorsi, atti di procedimenti disciplinari. Le linee guida dell'ANAC sull'accesso civico generalizzato (delibera n. 1309 del 2016) completano il quadro.

## Esempio svolto: richiesta di accesso civico alle presenze di un dipendente
Un cittadino chiede, con accesso civico generalizzato, i fogli presenze dell'ultimo anno di un agente di polizia locale "per verificare se lavora davvero".

1. **Qualificazione**: accesso civico generalizzato (art. 5, c. 2). Il dipendente è controinteressato.
2. **Coinvolgimento**: si comunica la richiesta al dipendente, che può opporsi entro dieci giorni.
3. **Valutazione del pregiudizio**: i fogli presenze contengono dati personali (orari, assenze, causali che possono rivelare malattia, permessi per legge 104 o sindacali). La loro diffusione, data la natura dell'accesso civico, esporrebbe il dipendente a un pregiudizio concreto.
4. **Accesso parziale?** Si può valutare di fornire dati aggregati e anonimi (per esempio le ore lavorate dall'ufficio), non riferiti al singolo.
5. **Decisione**: diniego motivato per i dati personali, con eventuale accesso a dati aggregati; indicazione della possibilità di riesame.

## Riepilogo
- Si pubblica un dato personale solo se previsto da una norma, e solo nella misura necessaria.
- Mai dati sulla salute; mai dati che rivelano il disagio dei beneficiari di contributi.
- Rispetta i tempi: cinque anni in Amministrazione trasparente, salvo termini diversi; il periodo di pubblicità legale per l'albo.
- Accesso civico generalizzato: pregiudizio concreto, controinteressati, accesso parziale, riesame con parere del Garante.

## Domande di autoverifica
1. Quali dati di un vincitore di concorso si pubblicano nella graduatoria?
2. Per quanto tempo restano pubblicati, di regola, i dati in Amministrazione trasparente?
3. Che cosa succede se un controinteressato si oppone a un accesso civico generalizzato?
4. Perché il bilanciamento nell'accesso civico è più severo che nell'accesso documentale?

# 5. Fornitori e contratti

## In questo capitolo
- Qualificare il ruolo di un fornitore che tratta dati per l'ente.
- Conoscere il contenuto obbligatorio dell'accordo ex art. 28.
- Verificare le garanzie del fornitore e gestire i sub-responsabili.
- Conoscere i punti di attenzione per i servizi cloud.

## Perché ci interessa
Gran parte dei dati di un Comune è in mano a fornitori: il software gestionale in cloud, la cooperativa dei servizi sociali, il concessionario della riscossione, l'azienda che gestisce la manutenzione delle telecamere. Se il fornitore subisce un attacco o usa i dati per i propri scopi, il titolare risponde comunque. L'art. 28 è lo strumento con cui l'ente governa questo rischio.

## Qualificare il ruolo
Prima di scrivere il contratto bisogna capire **chi decide**. Le linee guida EDPB 07/2020 sui concetti di titolare e responsabile indicano i criteri:
- il fornitore è **responsabile del trattamento** se tratta i dati **per conto** dell'ente, secondo le sue istruzioni, per finalità decise dall'ente;
- è **titolare autonomo** se tratta i dati per finalità proprie (ad esempio una banca che riceve i pagamenti, un professionista con obblighi deontologici propri, un altro ente pubblico con proprie competenze);
- se due soggetti decidono **insieme** finalità e mezzi, sono **contitolari** (art. 26): è un caso che vedrai al livello avanzato.

> **Esempio.** La software house che gestisce il gestionale del protocollo in cloud: responsabile. Il tesoriere dell'ente: di norma titolare autonomo per gli obblighi bancari propri, responsabile per le attività svolte su incarico dell'ente. Il medico competente: di norma titolare autonomo per la sorveglianza sanitaria. L'avvocato esterno che difende l'ente: di norma titolare autonomo.

## L'accordo ex art. 28
Il titolare può ricorrere solo a responsabili che presentano **garanzie sufficienti** (art. 28, par. 1). Il rapporto è regolato da un **contratto o altro atto giuridico** che stabilisce materia, durata, natura e finalità del trattamento, tipo di dati, categorie di interessati, obblighi e diritti del titolare, e prevede che il responsabile:

| Obbligo del responsabile (art. 28, par. 3) | Che cosa significa in pratica |
|---|---|
| a) tratta i dati solo su istruzione documentata del titolare | Niente usi propri dei dati, compreso l'addestramento di propri modelli |
| b) garantisce la riservatezza delle persone autorizzate | Impegni di riservatezza del personale |
| c) adotta le misure di sicurezza dell'art. 32 | Misure descritte o richiamate nel contratto |
| d) rispetta le condizioni per ricorrere ad altri responsabili | Sub-responsabili solo con autorizzazione scritta |
| e) assiste il titolare nel rispondere ai diritti | Tempi e modalità di supporto |
| f) assiste il titolare negli obblighi degli artt. 32-36 | Sicurezza, data breach, DPIA, consultazione preventiva |
| g) cancella o restituisce i dati alla fine del servizio | Formato e tempi di restituzione, attestazione di cancellazione |
| h) mette a disposizione le informazioni e consente audit | Diritto di verifica dell'ente |

Il contratto può basarsi sulle **clausole contrattuali tipo** adottate dalla Commissione (decisione di esecuzione (UE) 2021/915), utili come modello.

## Sub-responsabili
Il responsabile non può ricorrere a un altro responsabile senza **autorizzazione scritta**, specifica o generale, del titolare (art. 28, par. 2). Con l'autorizzazione generale deve informare il titolare delle modifiche, dandogli la possibilità di opporsi. Al sub-responsabile si impongono gli stessi obblighi; il responsabile iniziale risponde verso il titolare del suo inadempimento.

## Nella procedura di affidamento
L'art. 28 va pensato **fin dal capitolato**, non dopo l'aggiudicazione:
1. nella progettazione, il RUP con il DPO individua i trattamenti e i dati coinvolti;
2. nel capitolato si inseriscono i requisiti di protezione dei dati e sicurezza e lo schema di accordo ex art. 28;
3. nella valutazione delle offerte si verificano le garanzie (certificazioni, misure di sicurezza, ubicazione dei dati, sub-responsabili);
4. alla stipula si firma l'accordo, si aggiornano il registro e le informative;
5. durante l'esecuzione si controlla (relazioni, audit), si gestiscono i cambi di sub-responsabile;
6. alla fine si ottiene la restituzione e la cancellazione dei dati.

## Servizi cloud
Per i servizi cloud contano in particolare:
- la **qualificazione** dei servizi cloud per la PA, oggi di competenza dell'**Agenzia per la cybersicurezza nazionale (ACN)**: l'ente acquista servizi qualificati secondo la classificazione dei dati e dei servizi;
- l'**ubicazione** dei dati e l'eventuale **trasferimento verso paesi terzi**, anche solo per l'assistenza da remoto: richiede le garanzie del capo V GDPR, che vedrai al livello avanzato;
- la possibilità di **uscita** (portabilità dei dati alla fine del contratto, formati aperti).

> **Attenzione.** L'accordo ex art. 28 "standard" del fornitore, accettato senza leggerlo, spesso consente usi dei dati per "migliorare i servizi", sub-responsabili in qualunque paese o tempi di notifica dei data breach troppo lunghi. Leggilo con il DPO e negozialo, per quanto possibile, già in gara.

## Esempio svolto: affidare il servizio di assistenza domiciliare
Il Comune affida a una cooperativa l'assistenza domiciliare agli anziani.
1. **Ruolo**: la cooperativa tratta i dati degli utenti per conto del Comune, che decide chi assistere e come: **responsabile del trattamento**.
2. **Dati**: anagrafici, recapiti, stato di salute e autonomia, familiari di riferimento. Dati particolari: servono misure rafforzate.
3. **Accordo**: oggetto, durata, dati, interessati; istruzioni (accesso ai soli dati degli utenti assegnati; niente fotografie degli utenti con telefoni personali); misure di sicurezza (gestionale con credenziali personali, cartelle cartacee custodite); sub-responsabili (il software della cooperativa, autorizzato per iscritto); notifica di ogni data breach al Comune entro un termine breve (es. 24 ore) per consentirgli di rispettare le 72 ore; restituzione e cancellazione alla fine.
4. **Verifiche**: relazione annuale sulle misure, audit a campione.
5. **Aggiornamenti**: registro dei trattamenti e informativa del servizio.

## Riepilogo
- Prima qualifica il ruolo: responsabile (per conto), titolare autonomo (finalità proprie), contitolare (decisione congiunta).
- L'accordo ex art. 28 ha contenuti obbligatori: istruzioni, riservatezza, sicurezza, sub-responsabili, assistenza, cancellazione, audit.
- I sub-responsabili richiedono autorizzazione scritta.
- La protezione dei dati entra nel capitolato, non dopo l'aggiudicazione.
- Nel cloud: servizi qualificati ACN, ubicazione dei dati, trasferimenti, uscita.

## Domande di autoverifica
1. Quando un fornitore è titolare autonomo e non responsabile?
2. Elenca quattro contenuti obbligatori dell'accordo ex art. 28.
3. Perché conviene chiedere al responsabile di notificare i data breach entro un termine breve?
4. Che cosa deve fare il responsabile prima di affidare parte del servizio a un sub-responsabile?

# 6. Accountability operativa

## In questo capitolo
- Compilare una scheda del registro dei trattamenti (art. 30).
- Applicare la protezione dei dati fin dalla progettazione e per impostazione predefinita (art. 25).
- Conoscere le misure di sicurezza e il criterio del rischio (art. 32).
- Riconoscere quando un trattamento richiede una valutazione d'impatto (DPIA).

## Perché ci interessa
Il Garante, in un'ispezione, chiede quasi sempre per prima cosa il **registro dei trattamenti**. Da lì capisce se l'ente sa che cosa fa con i dati. Un registro compilato una volta nel 2018 e mai aggiornato dice molto sul livello di accountability dell'ente.

## Il registro dei trattamenti (art. 30)
Il titolare tiene un **registro delle attività di trattamento** svolte sotto la sua responsabilità. L'esenzione per le organizzazioni con meno di 250 dipendenti non vale quando il trattamento non è occasionale o riguarda dati particolari o giudiziari: in pratica, **ogni ente pubblico deve tenerlo**.

Per ogni trattamento il registro del titolare indica:

| Campo | Esempio: contributo affitti |
|---|---|
| Titolare, DPO | Comune di Valverde; DPO e contatti |
| Finalità | Erogazione del contributo per il sostegno alla locazione |
| Categorie di interessati | Richiedenti e componenti del nucleo familiare |
| Categorie di dati | Anagrafici, reddituali (ISEE), contratto di locazione; eventuali dati sulla disabilità per i punteggi |
| Destinatari | Regione (rendicontazione), tesoreria, Guardia di finanza per i controlli |
| Trasferimenti extra UE | Nessuno |
| Termini di cancellazione | Secondo il piano di conservazione dell'ente |
| Misure di sicurezza | Gestionale con accessi profilati, log, backup, cifratura |

Utili, anche se non obbligatori, altri campi: base giuridica, ufficio di riferimento, responsabili esterni, applicativi usati, esito della valutazione sulla DPIA. Anche il **responsabile del trattamento** tiene un proprio registro delle attività svolte per conto dei titolari (art. 30, par. 2).

> **In pratica.** Il registro funziona se è tenuto **per processo** (un trattamento per ogni servizio o procedimento) e aggiornato da chi conosce il processo: i referenti di settore, con il coordinamento del DPO. Va rivisto almeno una volta l'anno e ogni volta che cambiano un servizio, un fornitore o un applicativo.

## Privacy by design e by default (art. 25)
Il titolare deve mettere in atto misure adeguate **fin dalla progettazione** di un trattamento (**privacy by design**) e garantire che, **per impostazione predefinita**, siano trattati solo i dati necessari per ciascuna finalità (**privacy by default**): quantità di dati, portata del trattamento, periodo di conservazione, accessibilità.

> **Esempio.** Nel nuovo portale per le domande di iscrizione ai nidi, privacy by design significa prevedere fin dall'inizio campi limitati, profili di accesso per ufficio, cancellazione automatica delle domande non accolte dopo i termini. Privacy by default significa che, se il portale pubblica la graduatoria, mostra per impostazione il solo codice della domanda e il punteggio, non i nomi.

## Sicurezza (art. 32)
Le misure di sicurezza vanno scelte **in base al rischio**, tenendo conto dello stato dell'arte, dei costi e della natura del trattamento. L'art. 32 cita come esempi: **pseudonimizzazione** e **cifratura**; capacità di assicurare **riservatezza, integrità, disponibilità e resilienza** dei sistemi; capacità di **ripristinare** tempestivamente i dati dopo un incidente; **verifica periodica** dell'efficacia delle misure.

Per la PA, le misure si inseriscono nel quadro della **cybersicurezza nazionale**: le misure minime di sicurezza ICT definite da AgID e, per molti enti, gli obblighi della L. 90/2024 e del D.lgs. 138/2024 (recepimento della direttiva NIS2), che vedrai al livello avanzato.

## La valutazione d'impatto (DPIA)
Quando un trattamento può presentare un **rischio elevato** per i diritti e le libertà delle persone, il titolare deve effettuare, **prima** di iniziarlo, una **valutazione d'impatto sulla protezione dei dati** (**DPIA**, art. 35). L'art. 35, par. 3 indica tre casi in cui è sempre richiesta:
- valutazione sistematica e globale di aspetti personali basata su un trattamento automatizzato, compresa la profilazione, da cui derivano decisioni con effetti giuridici o analoghi;
- trattamento **su larga scala** di dati particolari o giudiziari;
- **sorveglianza sistematica su larga scala** di una zona accessibile al pubblico.

Per gli altri casi aiutano:
- i **nove criteri** delle linee guida del Gruppo di lavoro Art. 29 (WP248 rev.01, fatte proprie dall'EDPB): valutazione o punteggio, decisioni automatizzate, monitoraggio sistematico, dati sensibili o molto personali, larga scala, combinazione di dataset, interessati vulnerabili, uso innovativo di tecnologie, trattamenti che impediscono di esercitare un diritto o di accedere a un servizio. Di norma, **se ricorrono due o più criteri, la DPIA è necessaria**;
- l'**elenco del Garante** delle tipologie di trattamenti soggetti a DPIA (provvedimento n. 467 dell'11 ottobre 2018), che individua dodici tipologie e non è esaustivo.

Il titolare deve **consultare il DPO** (art. 35, par. 2). Se la DPIA conclude che il rischio residuo resta elevato, prima di iniziare il trattamento va consultato il Garante (**consultazione preventiva**, art. 36). Come si conduce una DPIA lo vedrai al livello avanzato.

> **Esempio.** Richiedono di norma una DPIA: un sistema di videosorveglianza urbana esteso, con lettura delle targhe; una piattaforma che gestisce le cartelle sociali di tutti gli utenti dei servizi sociali; un sistema di segnalazione degli illeciti (whistleblowing), per il quale la DPIA è espressamente richiesta dalla legge; un sistema che assegna punteggi ai richiedenti di un beneficio in modo automatizzato.

## Riepilogo
- Ogni ente pubblico tiene il registro dei trattamenti, per processo e aggiornato.
- Privacy by design: protezione progettata fin dall'inizio; by default: solo i dati necessari per impostazione.
- Le misure di sicurezza dipendono dal rischio e si inseriscono nel quadro nazionale di cybersicurezza.
- La DPIA è necessaria quando il rischio è elevato: casi dell'art. 35, par. 3, criteri WP248, elenco del Garante del 2018.

## Domande di autoverifica
1. Perché un Comune con 80 dipendenti deve comunque tenere il registro dei trattamenti?
2. Fai un esempio di privacy by default in un servizio online dell'ente.
3. Un trattamento riguarda dati sulla salute di persone vulnerabili su scala comunale. Serve la DPIA? Perché?
4. Che cosa succede se la DPIA conclude che il rischio resta elevato?

# 7. Data breach passo per passo

## In questo capitolo
- Classificare un data breach (riservatezza, integrità, disponibilità).
- Applicare la procedura interna: raccolta dei fatti, valutazione del rischio, decisione, documentazione.
- Conoscere il contenuto della notifica al Garante e della comunicazione agli interessati.

## Perché ci interessa
Al livello base hai imparato a riconoscere e segnalare un incidente. Chi dirige un settore deve fare un passo in più: raccogliere rapidamente i fatti, dare al DPO e al titolare gli elementi per decidere, attuare le misure. Le 72 ore sono poche.

## Tre tipi di violazione
Le linee guida dell'EDPB sulla notifica delle violazioni (Linee guida 9/2022, che aggiornano le linee guida WP250) distinguono:
- **violazione della riservatezza**: divulgazione o accesso non autorizzati (e-mail sbagliata, pubblicazione eccessiva, accesso abusivo);
- **violazione dell'integrità**: modifica non autorizzata o accidentale dei dati;
- **violazione della disponibilità**: perdita o distruzione, anche temporanea (ransomware, cancellazione senza backup, guasto prolungato).

Un incidente può riguardare più tipi insieme: il ransomware di solito colpisce la disponibilità e, se i dati sono stati esfiltrati, anche la riservatezza.

## La procedura
| Fase | Che cosa fare | Chi |
|---|---|---|
| 1. Segnalazione | Segnalazione immediata secondo la procedura | Chiunque se ne accorga |
| 2. Contenimento | Misure per limitare il danno (bloccare account, richiamare e-mail, isolare sistemi, chiedere cancellazione) | Ufficio, servizi informatici |
| 3. Raccolta dei fatti | Che cosa, quando, come; quali dati e quanti interessati; quali misure erano in atto | Dirigente del settore, servizi informatici |
| 4. Valutazione del rischio | Probabilità e gravità delle conseguenze per le persone | Titolare con il DPO |
| 5. Decisione | Notificare o no al Garante; comunicare o no agli interessati | Titolare (secondo l'organizzazione dell'ente) |
| 6. Notifica e comunicazione | Entro 72 ore; agli interessati senza ingiustificato ritardo se rischio elevato | Titolare |
| 7. Documentazione | Registro delle violazioni, anche se non notificate (art. 33, par. 5) | Titolare, DPO |
| 8. Miglioramento | Cause e misure per evitare che si ripeta | Titolare, settori |

## Valutare il rischio
Si valuta il rischio **per le persone**, non per l'ente. Gli elementi principali:
- **tipo di violazione** e **natura dei dati** (dati particolari, giudiziari, documenti d'identità, dati finanziari sono più gravi);
- **facilità di identificazione** degli interessati;
- **gravità delle conseguenze** (discriminazione, frode, danno reputazionale, pericolo fisico);
- **caratteristiche degli interessati** (minori, persone vulnerabili);
- **numero di interessati**;
- **caratteristiche del destinatario** (un altro ente pubblico di fiducia o un soggetto sconosciuto) e possibilità di ottenere la cancellazione.

| Livello di rischio | Obbligo |
|---|---|
| Improbabile che presenti un rischio | Solo documentazione interna |
| Rischio | Notifica al Garante entro 72 ore (art. 33) |
| Rischio elevato | Notifica al Garante e comunicazione agli interessati (art. 34) |

## La notifica al Garante
La notifica si presenta con la **procedura telematica** disponibile sul sito del Garante. Deve almeno (art. 33, par. 3):
- descrivere la natura della violazione, le categorie e il numero approssimativo di interessati e di registrazioni;
- indicare i contatti del DPO;
- descrivere le probabili conseguenze;
- descrivere le misure adottate o proposte per porre rimedio e attenuare gli effetti.

Se non è possibile fornire tutte le informazioni insieme, possono essere date **in fasi successive** (art. 33, par. 4). Se la notifica arriva oltre le 72 ore, va motivato il ritardo.

Il **responsabile del trattamento** che scopre una violazione deve informare il titolare **senza ingiustificato ritardo** (art. 33, par. 2): per questo l'accordo ex art. 28 dovrebbe fissare un termine breve.

## La comunicazione agli interessati
Quando il rischio è elevato, gli interessati vanno informati **senza ingiustificato ritardo**, con un linguaggio semplice: natura della violazione, contatti del DPO, probabili conseguenze, misure adottate e consigli per proteggersi (cambiare password, controllare il conto). Non è richiesta se i dati erano resi incomprensibili (per esempio cifrati), se misure successive hanno scongiurato il rischio elevato, o se la comunicazione richiederebbe sforzi sproporzionati: in questo caso si usa una comunicazione pubblica (art. 34, par. 3).

> **Approfondimento.** Le proposte del cosiddetto **Digital Omnibus** presentate dalla Commissione nel novembre 2025 prevedono, tra l'altro, di notificare solo le violazioni a rischio elevato, entro 96 ore e tramite un punto unico. All'8 dicembre 2026 il Consiglio ha adottato la sua posizione, ma il testo non è stato approvato: valgono le regole attuali, con le 72 ore. Lo stato della proposta è trattato al livello avanzato.

## Esempio svolto: il portatile rubato
Dall'auto di un funzionario dell'ufficio personale viene rubato un portatile dell'ente. Contiene un foglio di calcolo con nomi, codici fiscali, IBAN e giorni di malattia di 120 dipendenti.

1. **Segnalazione e contenimento**: il funzionario segnala subito; i servizi informatici bloccano l'account e verificano se è possibile cancellare i dati da remoto.
2. **Fatti**: il disco era cifrato? Se sì, con quale tecnologia e la chiave era al sicuro? Supponiamo che **non** fosse cifrato.
3. **Tipo di violazione**: riservatezza (possibile accesso) e disponibilità (se il file non era altrove).
4. **Rischio**: dati di identificazione, finanziari e sanitari; 120 interessati; nessuna possibilità di controllo su chi ha il portatile. Rischio **elevato**.
5. **Decisione**: notifica al Garante entro 72 ore; comunicazione ai 120 dipendenti, con l'invito a controllare i movimenti bancari e a diffidare di contatti sospetti; denuncia del furto.
6. **Documentazione e miglioramento**: registro delle violazioni; cifratura di tutti i portatili; divieto di conservare in locale file con dati sanitari.

Se il disco fosse stato cifrato con una tecnologia adeguata e la chiave non fosse stata compromessa, il rischio sarebbe stato improbabile: nessuna notifica, ma documentazione interna.

## Riepilogo
- Le violazioni riguardano riservatezza, integrità o disponibilità.
- Procedura: segnalare, contenere, raccogliere i fatti, valutare il rischio per le persone, decidere, notificare, documentare, migliorare.
- Notifica al Garante entro 72 ore se c'è rischio; comunicazione agli interessati se il rischio è elevato.
- Il responsabile esterno deve informare l'ente senza ingiustificato ritardo.
- La cifratura adeguata può rendere improbabile il rischio.

## Domande di autoverifica
1. Un ransomware cifra i server dell'anagrafe per due giorni, senza furto di dati. Che tipo di violazione è?
2. Quali informazioni deve contenere la notifica al Garante?
3. In quali casi non è necessario comunicare la violazione agli interessati, anche se il rischio è elevato?
4. Perché la cifratura del portatile cambia la valutazione del rischio?

# 8. Dati dei dipendenti

## In questo capitolo
- Applicare i principi al trattamento dei dati del personale.
- Conoscere le regole sui controlli a distanza (art. 4 L. 300/1970, art. 114 Codice).
- Gestire posta elettronica, internet, badge, videosorveglianza nei luoghi di lavoro.
- Conoscere le regole di riservatezza nel whistleblowing.

## Perché ci interessa
L'ente è titolare anche dei dati dei propri dipendenti: fascicolo personale, presenze, retribuzioni, malattie, valutazioni, procedimenti disciplinari. Qui il dirigente è spesso direttamente coinvolto: chiede verifiche sulle presenze, sospetta un uso improprio della posta, vuole installare una telecamera in un ufficio. Ognuna di queste scelte ha regole precise.

## Il quadro
- Art. 88 GDPR: gli Stati possono prevedere norme più specifiche per il trattamento dei dati dei lavoratori.
- Art. 113 Codice: rinvia all'art. 8 dello Statuto dei lavoratori (L. 300/1970), che vieta al datore di lavoro di indagare su fatti non rilevanti ai fini della valutazione dell'attitudine professionale.
- Art. 114 Codice: rinvia all'art. 4 dello Statuto sui controlli a distanza.
- Base giuridica: contratto di lavoro e obblighi di legge (art. 6, lett. b e c); per i dati sanitari, art. 9, lett. b e h.

## Il fascicolo personale e i dati sanitari
- Nel fascicolo si conservano solo i dati pertinenti al rapporto di lavoro.
- I certificati medici con diagnosi non devono arrivare all'ufficio personale: il certificato di malattia telematico mostra al datore di lavoro solo la prognosi. Se un dipendente consegna documenti con diagnosi, vanno custoditi separatamente e con accesso limitato.
- Le informazioni sulla legge 104, sulle inidoneità e sugli infortuni vanno trattate da poche persone autorizzate e non circolano per e-mail tra uffici.
- Nelle comunicazioni ai colleghi (ad esempio sui turni) non si indicano le causali delle assenze.

## I controlli a distanza
L'art. 4 della L. 300/1970, nel testo modificato nel 2015, distingue:

| Strumenti | Regola |
|---|---|
| Impianti audiovisivi e altri strumenti da cui deriva anche la possibilità di controllo a distanza (comma 1) | Ammessi solo per esigenze organizzative e produttive, sicurezza del lavoro, tutela del patrimonio, previo **accordo sindacale** o, in mancanza, **autorizzazione dell'Ispettorato del lavoro** |
| Strumenti utilizzati per rendere la prestazione lavorativa e strumenti di registrazione degli accessi e delle presenze (comma 2) | Non serve accordo né autorizzazione |
| Uso delle informazioni raccolte (comma 3) | Utilizzabili a tutti i fini connessi al rapporto di lavoro, **a condizione** che sia data al lavoratore **adeguata informazione** sulle modalità d'uso e di effettuazione dei controlli e nel rispetto del Codice privacy |

In ogni caso restano i principi del GDPR: non è ammesso un controllo **sistematico e continuativo** dell'attività del lavoratore, e i controlli devono essere proporzionati, graduali e preceduti da regole chiare.

## Posta elettronica e internet
- L'ente adotta un **disciplinare** sull'uso degli strumenti informatici, che spiega che cosa è consentito, quali controlli sono possibili e con quali modalità.
- I controlli devono essere **graduali**: prima verifiche anonime o aggregate, poi, se persiste un'anomalia, controlli mirati.
- Il Garante, con un documento di indirizzo sulla gestione della posta elettronica nel contesto lavorativo e sui **metadati** (provvedimento n. 364 del 6 giugno 2024), ha indicato che la conservazione dei metadati (log) della posta, necessaria al funzionamento del servizio, deve essere limitata a pochi giorni e **di regola non superiore a 21 giorni**; conservazioni più lunghe richiedono le garanzie dell'art. 4, comma 1, dello Statuto. Il documento ha natura orientativa, ma è un riferimento importante.
- Alla cessazione del rapporto la casella nominativa va disattivata, con un messaggio automatico che indichi un indirizzo alternativo; non va mantenuta attiva per leggere la posta in arrivo.

## Badge, geolocalizzazione e videosorveglianza
- I sistemi di **rilevazione delle presenze** rientrano nel comma 2 dell'art. 4, ma devono rispettare minimizzazione e sicurezza. I sistemi **biometrici** (impronte, riconoscimento del volto) trattano dati particolari e richiedono una base specifica: in generale non sono ammessi per la sola rilevazione delle presenze.
- La **geolocalizzazione** dei veicoli di servizio, se consente il controllo dei lavoratori, rientra nel comma 1: serve accordo o autorizzazione, informativa e DPIA se sistematica.
- Le **telecamere** in un luogo di lavoro, anche installate per la sicurezza degli utenti o del patrimonio, richiedono accordo sindacale o autorizzazione dell'Ispettorato, informativa (cartello e informativa estesa), tempi di conservazione brevi e accessi limitati alle immagini (linee guida EDPB 3/2019 sulla videosorveglianza).

## Il whistleblowing
Il D.lgs. 24/2023 tutela chi segnala violazioni di cui è venuto a conoscenza nel contesto lavorativo. Per la protezione dei dati sono importanti:
- la **riservatezza dell'identità** del segnalante, che non può essere rivelata senza il suo consenso espresso a persone diverse da quelle competenti a ricevere o gestire le segnalazioni (art. 12);
- l'obbligo di definire il canale interno **previa valutazione d'impatto** (art. 13, comma 6) e di nominare i fornitori della piattaforma come responsabili del trattamento;
- la conservazione delle segnalazioni per il tempo necessario e **non oltre cinque anni** dalla comunicazione dell'esito finale (art. 14);
- la limitazione dei diritti della persona segnalata, quando il loro esercizio potrebbe pregiudicare la riservatezza del segnalante (art. 2-undecies Codice).

## Esempio svolto: il dirigente che vuole controllare la posta
Il dirigente dell'area tecnica sospetta che un dipendente invii documenti di gara a un'impresa. Chiede ai servizi informatici di leggere tutta la posta del dipendente degli ultimi due anni.

1. **Regole interne**: c'è un disciplinare che prevede controlli sulla posta e ne informa i dipendenti? Senza adeguata informazione le informazioni non sono utilizzabili (art. 4, comma 3).
2. **Proporzionalità**: leggere due anni di posta è un controllo massivo e indiscriminato, non proporzionato.
3. **Gradualità**: si possono prima verificare i log disponibili nei limiti della conservazione ammessa, o mettere in sicurezza i documenti di gara.
4. **Strada corretta**: se c'è il sospetto di un reato, la via è la segnalazione all'autorità giudiziaria o l'attivazione del procedimento disciplinare con gli strumenti previsti, coinvolgendo il DPO e l'ufficio procedimenti disciplinari; i controlli mirati vanno fatti secondo il disciplinare, documentati e limitati a ciò che è necessario.

## Riepilogo
- Nel fascicolo solo dati pertinenti; i dati sanitari con accessi limitati e senza diagnosi superflue.
- Art. 4 Statuto: strumenti di controllo solo con accordo o autorizzazione; strumenti di lavoro e presenze esclusi; informazioni utilizzabili solo con adeguata informazione.
- Posta e internet: disciplinare, gradualità, metadati conservati di regola non oltre 21 giorni.
- Biometria per le presenze di norma non ammessa; telecamere con accordo o autorizzazione.
- Whistleblowing: riservatezza del segnalante, DPIA, conservazione massima cinque anni.

## Domande di autoverifica
1. Serve un accordo sindacale per installare il sistema di rilevazione presenze con badge? E per una telecamera nell'ufficio protocollo?
2. Che cosa indica il documento del Garante del 2024 sui metadati della posta?
3. Per quanto tempo si possono conservare le segnalazioni di whistleblowing?
4. Perché leggere tutta la posta di un dipendente degli ultimi due anni non è un controllo legittimo?

# Glossario

**Accesso civico generalizzato.** Diritto di chiunque di accedere a dati e documenti dell'ente ulteriori rispetto a quelli pubblicati, con i limiti dell'art. 5-bis D.lgs. 33/2013.

**Accordo ex art. 28.** Contratto o atto giuridico che regola il rapporto tra titolare e responsabile del trattamento, con i contenuti obbligatori dell'art. 28, par. 3.

**Atto amministrativo generale.** Atto dell'amministrazione rivolto a una pluralità indeterminata di destinatari; può costituire base giuridica ai sensi dell'art. 2-ter Codice.

**Clausole contrattuali tipo.** Modelli di clausole adottati dalla Commissione; per il rapporto titolare-responsabile, decisione di esecuzione (UE) 2021/915.

**Consultazione preventiva.** Consultazione del Garante prima di iniziare un trattamento la cui DPIA indica un rischio residuo elevato (art. 36).

**Contitolari.** Due o più titolari che determinano congiuntamente finalità e mezzi (art. 26).

**Controinteressato.** Persona i cui dati sono oggetto di una richiesta di accesso civico e che può opporsi (art. 5, c. 5, D.lgs. 33/2013).

**Controlli a distanza.** Controlli sull'attività dei lavoratori tramite strumenti tecnologici, regolati dall'art. 4 L. 300/1970.

**DPIA.** Valutazione d'impatto sulla protezione dei dati, obbligatoria per i trattamenti a rischio elevato (art. 35).

**Disciplinare informatico.** Regolamento interno sull'uso degli strumenti informatici e sui controlli possibili.

**Informativa stratificata.** Informativa a più livelli: un breve avviso con rinvio al testo completo.

**Interesse pubblico rilevante.** Condizione dell'art. 9, par. 2, lett. g, specificata in Italia dall'art. 2-sexies Codice.

**Metadati della posta.** Informazioni sui messaggi (mittente, destinatario, data, oggetto, dimensione) registrate nei log dei sistemi di posta.

**Privacy by default.** Trattamento, per impostazione predefinita, dei soli dati necessari (art. 25, par. 2).

**Privacy by design.** Protezione dei dati progettata fin dall'inizio del trattamento (art. 25, par. 1).

**Registro dei trattamenti.** Documento che descrive le attività di trattamento del titolare o del responsabile (art. 30).

**RPCT.** Responsabile della prevenzione della corruzione e della trasparenza; decide sul riesame delle istanze di accesso civico.

**Sub-responsabile.** Soggetto a cui il responsabile affida parte del trattamento, con autorizzazione scritta del titolare.

**Titolare autonomo.** Soggetto che riceve dati dall'ente ma li tratta per finalità proprie.

**Violazione della disponibilità, dell'integrità, della riservatezza.** Classificazione dei data breach secondo l'EDPB: perdita o indisponibilità; modifica non autorizzata; divulgazione o accesso non autorizzati.

**Whistleblowing.** Segnalazione di violazioni da parte di chi ne è venuto a conoscenza nel contesto lavorativo (D.lgs. 24/2023).

# Soluzioni delle domande di autoverifica

## Capitolo 0
1. L'ente (il Comune).
2. Comunicazione: a soggetti determinati; diffusione: a soggetti indeterminati, anche con la pubblicazione.
3. Rispettare il GDPR ed essere in grado di dimostrarlo.

## Capitolo 1
1. Perché è un dato sulla salute: oltre alla base dell'art. 6 serve una condizione dell'art. 9 (qui lett. b, obblighi in materia di lavoro).
2. Consente alle PA i trattamenti necessari per i compiti di interesse pubblico o i poteri attribuiti, anche senza una norma sul singolo trattamento; limiti: compito attribuito, necessità, rispetto dell'art. 6 e dei principi, nessun pregiudizio effettivo e concreto; non basta per i dati particolari e giudiziari.
3. Il consenso dei genitori, libero, specifico e revocabile: la pubblicazione delle foto non è necessaria al servizio.
4. Tipi di dati, operazioni eseguibili, motivo di interesse pubblico rilevante, misure appropriate e specifiche.

## Capitolo 2
1. Le categorie di dati e la fonte da cui provengono.
2. Entro un termine ragionevole e al più tardi entro un mese, o alla prima comunicazione con l'interessato.
3. Ad esempio: tempi di conservazione non indicati; DPO mancante; consenso indicato come base per trattamenti obbligatori; testo generico non aggiornato.

## Capitolo 3
1. Addebitare un contributo spese ragionevole o rifiutare, dimostrando il carattere manifestamente infondato o eccessivo.
2. Con un diniego motivato: il trattamento è necessario per un obbligo legale e un compito pubblico (art. 17, par. 3); se il dato è errato, si può chiedere la rettifica o contestare la sanzione nelle sedi previste.
3. Ad esempio: oggetto (propri dati o documenti); motivazione (non richiesta o richiesta); termine (un mese più due, o 30 giorni); soggetto legittimato.
4. Il diritto di ottenere copia non deve ledere i diritti e le libertà altrui.

## Capitolo 4
1. Nominativo e punteggio; non codice fiscale, indirizzo, recapiti.
2. Di regola cinque anni (art. 8, c. 3, D.lgs. 33/2013), salvo termini diversi.
3. L'ente valuta l'opposizione; se decide comunque di concedere l'accesso, lo comunica al controinteressato, che può chiedere il riesame o ricorrere; il bilanciamento si basa sul pregiudizio concreto.
4. Perché i dati ottenuti con l'accesso civico possono essere diffusi liberamente da chi li riceve, che non deve motivare la richiesta.

## Capitolo 5
1. Quando tratta i dati per finalità proprie, decidendo autonomamente perché e come.
2. Ad esempio: trattamento su istruzione documentata; riservatezza del personale; misure dell'art. 32; regole sui sub-responsabili; assistenza per diritti e data breach; cancellazione o restituzione; audit.
3. Perché l'ente deve notificare al Garante entro 72 ore da quando ne viene a conoscenza, e ha bisogno di tempo per valutare.
4. Ottenere l'autorizzazione scritta del titolare e imporre al sub-responsabile gli stessi obblighi.

## Capitolo 6
1. Perché l'esenzione per chi ha meno di 250 dipendenti non vale se il trattamento non è occasionale o riguarda dati particolari o giudiziari.
2. Ad esempio: la graduatoria online mostra per impostazione solo codice e punteggio; i campi facoltativi del modulo sono disattivati.
3. Sì: ricorrono almeno due criteri (dati sensibili, interessati vulnerabili, eventualmente larga scala); va fatta con il parere del DPO.
4. Prima di iniziare il trattamento bisogna consultare il Garante (art. 36).

## Capitolo 7
1. Violazione della disponibilità.
2. Natura della violazione, categorie e numero di interessati e registrazioni, contatti del DPO, probabili conseguenze, misure adottate o proposte.
3. Dati resi incomprensibili (es. cifrati), misure successive che hanno scongiurato il rischio elevato, sforzo sproporzionato (allora comunicazione pubblica).
4. Perché, se la cifratura è adeguata e la chiave non è compromessa, chi ha il portatile non può leggere i dati: il rischio diventa improbabile.

## Capitolo 8
1. Per il badge di rilevazione delle presenze no (art. 4, c. 2); per la telecamera sì: accordo sindacale o autorizzazione dell'Ispettorato.
2. Che i metadati (log) della posta, necessari al funzionamento del servizio, si conservino per pochi giorni, di regola non oltre 21; periodi più lunghi richiedono le garanzie dell'art. 4, c. 1, dello Statuto.
3. Per il tempo necessario e non oltre cinque anni dalla comunicazione dell'esito finale.
4. Perché è massivo e non proporzionato, non graduale e, senza adeguata informazione, le informazioni non sarebbero utilizzabili.

# Per approfondire

## Fonti normative
- Regolamento (UE) 2016/679 (GDPR): http://data.europa.eu/eli/reg/2016/679/oj
- D.lgs. 30 giugno 2003, n. 196 (Codice privacy), su Normattiva: artt. 2-ter (testo in vigore dall'8 dicembre 2021), 2-sexies, 2-septies, 2-octies, 2-undecies, 60, 113, 114.
- D.l. 8 ottobre 2021, n. 139, convertito con modificazioni dalla L. 3 dicembre 2021, n. 205, art. 9 (modifiche al Codice privacy).
- D.lgs. 14 marzo 2013, n. 33, artt. 5, 5-bis, 8, 9, 14, 15, 19, 26, 27; L. 7 agosto 1990, n. 241, capo V.
- L. 20 maggio 1970, n. 300 (Statuto dei lavoratori), artt. 4 e 8.
- D.lgs. 10 marzo 2023, n. 24 (whistleblowing), artt. 12, 13, 14.
- Decisione di esecuzione (UE) 2021/915 della Commissione, clausole contrattuali tipo tra titolari e responsabili del trattamento.

## Documenti del Garante e dell'EDPB
- Garante, Linee guida sulla trasparenza sul web, provv. n. 243 del 15 maggio 2014.
- Garante, Elenco delle tipologie di trattamenti soggetti a valutazione d'impatto, provv. n. 467 dell'11 ottobre 2018 (doc. web 9058979).
- Garante, Documento di indirizzo sui programmi e servizi informatici di gestione della posta elettronica nel contesto lavorativo e sul trattamento dei metadati, provv. n. 364 del 6 giugno 2024 (doc. web 10026277).
- Garante, pareri sulle istanze di accesso civico, nella sezione provvedimenti del sito.
- EDPB, Linee guida 07/2020 sui concetti di titolare del trattamento e di responsabile del trattamento.
- EDPB, Linee guida 9/2022 sulla notifica delle violazioni dei dati personali.
- EDPB, Linee guida 3/2019 sul trattamento dei dati personali attraverso dispositivi video.
- Gruppo di lavoro Art. 29, Linee guida in materia di valutazione d'impatto sulla protezione dei dati (WP248 rev.01), fatte proprie dall'EDPB.
- ANAC, Linee guida sull'accesso civico generalizzato, delibera n. 1309 del 28 dicembre 2016.

## Per proseguire
Il livello avanzato: casi difficili di qualificazione, DPIA in pratica, modello organizzativo privacy, data breach complessi e cybersicurezza, cloud e trasferimenti extra UE, decisioni automatizzate e IA, sanzioni e responsabilità.
