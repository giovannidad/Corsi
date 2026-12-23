---
titolo: Analista funzionale
sottotitolo: Test di verifica · Versione del docente
livello: Livello medio
---

## 1. Chiave rapida

| Domanda | Risposta | | Domanda | Risposta |
|---|---|---|---|---|
| 1 | C | | 11 | F |
| 2 | D | | 12 | V |
| 3 | A | | 13 | V |
| 4 | B | | 14 | F |
| 5 | C | | 15 | F |
| 6 | A | | 16-18 | Aperte (griglia) |
| 7 | D | | 19-20 | Esercizi (griglia) |
| 8 | B | | | |
| 9 | A | | | |
| 10 | C | | | |

## 2. Soluzioni commentate

### Sezione A (3 punti ciascuna)

**1. C.** Perimetro e prezzo fissi chiedono un quadro stabile; l'usabilità incerta e gli utenti disponibili chiedono iterazioni. A ignora l'incertezza; B ignora il vincolo contrattuale; D non risponde al contratto.

**2. D.** Potere basso e interesse alto: si tengono informati e si ascoltano (prove, prototipi, questionari). A è l'errore di sottovalutare gli utenti; B e C non rispondono all'esigenza di ascolto.

**3. A.** Il modello di Kano. MoSCoW classifica per indispensabilità; INVEST valuta le storie; Given-When-Then scrive i criteri.

**4. B.** Il timer di confine scatta se l'attività non si completa entro il tempo (per esempio sollecito dopo 15 giorni). A è la corsia; C l'evento di fine; D il flusso di messaggio.

**5. C.** Il diagramma di stato descrive stati e transizioni. A mostra attori e funzioni; B i messaggi nel tempo; D i concetti e le relazioni.

**6. A.** Con «fino a 6.000» e «da 6.000 a 12.000», il valore 6.000 appartiene a entrambe: serve una convenzione sulle soglie. B è falso come descrizione del difetto principale; D è l'errore tipico di chi non verifica la coerenza.

**7. D.** Il 95° percentile ≤ 3 s significa che il 95% delle richieste è completato in 3 secondi o meno (resta consentito che il 5% sia più lento, per questo si fissa spesso anche un massimo). A confonde con il massimo; B con la media; C inverte il significato.

**8. B.** 0,5% × 720 h = 3,6 ore. A sbaglia di dieci volte (5%); C raddoppia (1%); D divide per dieci (0,05%).

**9. A.** Definizione di idempotenza: importante per evitare doppi addebiti.

**10. C.** All'indietro: da un test o un elemento si risale al requisito e all'obiettivo (scoprendo lavoro superfluo). A, B e D non sono funzioni della tracciabilità.

### Sezione B (2 punti: 1 per V/F, 1 per la motivazione)

**11. F.** L'analisi non sparisce: si distribuisce in cicli, con storie e criteri di accettazione ben fatti.

**12. V.** Definizione della politica unica (U).

**13. V.** Definizione di riconciliazione, più un campione verificato a mano.

**14. F.** Ogni richiesta richiede analisi di impatto prima della decisione, qualunque sia l'autorevolezza di chi la propone.

**15. F.** Con le partizioni di equivalenza basta un valore per classe, più i valori limite; provare tutti i valori è impossibile.

## 3. Griglie di correzione

### Domanda 16 (10 punti): conflitto tra stakeholder
| Elemento atteso | Punti |
|---|---|
| Ascolta le due parti e ne identifica interessi e vincoli (norme contabili da verificare con la ragioneria) | 2 |
| Non decide da solo: propone alternative (credito anticipato con soglia minima, pagamento posticipato mensile, ecc.) | 2 |
| Espone costi e rischi di ciascuna (per esempio rischio di insoluti) | 2 |
| Usa uno strumento: workshop facilitato, criteri espliciti (MoSCoW, valore/sforzo, Kano) | 2 |
| Porta la scelta a chi ha l'autorità e registra decisione e decisore nel documento | 2 |

Errori: «sceglie il più forte»; decisione non registrata.

### Domanda 17 (10 punti): requisiti non funzionali misurabili
| Elemento atteso | Punti |
|---|---|
| Spiega che un requisito non misurabile non si può verificare né contrattualizzare | 2 |
| Primo requisito di sicurezza misurabile (per esempio: accesso ai dati di altri alunni sempre negato e registrato nell'audit) con soglia e metodo | 4 |
| Secondo requisito di sicurezza misurabile (per esempio: password o autenticazione con blocco dopo N tentativi; oppure nessuna vulnerabilità critica nel test di sicurezza prima del rilascio) con soglia e metodo | 4 |

Punteggio parziale: 2 punti per requisito se manca il metodo di verifica o la soglia.

### Domanda 18 (10 punti): integrazione con file
Sei aspetti qualsiasi fra: scopo e direzione; frequenza e orario; nome e posizione del file; formato (separatore, codifica, intestazioni, date, importi); significato dei campi (mappatura); gestione delle righe errate (scartare o rifiutare); segnalazione dell'esito; riconciliazione (conteggio righe, totale di controllo); sicurezza; responsabilità e contatti; volumi; che cosa succede se il file non arriva.

| Elemento | Punti |
|---|---|
| Sei aspetti pertinenti (1 punto ciascuno) | 6 |
| Spiegazione del perché per ciascuno (in totale) | 4 |

### Domanda 19 (15 punti): abbonamento della biblioteca

**a) Ambiguità e conflitti (4 punti, 1,3 ciascuno circa, almeno tre):**
1. «Fino a 18 anni» e «Da 18 a 65»: i 18 anni appartengono a entrambe le fasce.
2. «Da 18 a 65» e «Oltre i 65»: 65 è incluso? Quale regola si applica a 65?
3. Gli studenti universitari sotto i 30 anni hanno età tra 18 e 29 (oppure meno): si sovrappongono alla fascia 18-65 (20 euro) e la regola sullo studente dà 10: due risultati.
4. «Sotto i 30 anni»: l'età è in anni compiuti? A che data?
5. Non detto: studenti oltre i 65? Studenti minorenni (già gratuito)? Come si certifica lo stato di studente?

**b) Convenzioni e tabella (6 punti).** Assunzioni da confermare: A-1: «fino a 18 anni» significa minorenni (età < 18, gratuito); A-2: la fascia 18-65 include 65; A-3: oltre 65 significa età ≥ 66; A-4: studente universitario con età < 30 paga 10 euro, se maggiorenne (se è minorenne resta gratuito); A-5: se più regole si applicano, vale la più favorevole all'utente.

| Regola | Età | Studente universitario | Importo |
|---|---|---|---|
| 1 | < 18 | qualsiasi | 0 € |
| 2 | 18 ≤ età < 30 | sì | 10 € |
| 3 | 18 ≤ età ≤ 65 | no | 20 € |
| 4 | 30 ≤ età ≤ 65 | sì (non rilevante per l'importo) | 20 € |
| 5 | ≥ 66 | qualsiasi | 10 € |

Politica: unica (nessuna combinazione vera in più di una riga). Verifica di completezza: tutte le età da 0 in su e per studente sì/no sono coperte. Punti: assunzioni dichiarate (2), tabella corretta e coerente con le assunzioni (3), politica e controllo di completezza (1). Sono ammesse altre convenzioni purché coerenti e dichiarate.

**c) Casi di test (5 punti, almeno sei, circa 0,8 ciascuno).** Esempi, con le assunzioni sopra:

| Età | Studente | Atteso |
|---|---|---|
| 17 | no | 0 € |
| 18 | no | 20 € |
| 18 | sì | 10 € |
| 29 | sì | 10 € |
| 30 | sì | 20 € |
| 65 | no | 20 € |
| 66 | no | 10 € |
| 17 | sì | 0 € |

Si valutano: presenza dei valori limite (17/18, 29/30, 65/66) e coerenza dei risultati attesi con la tabella dello studente.

### Domanda 20 (15 punti): ordine di un negozio online

**a) Transizioni (5 punti):**

| Da | Evento [guardia] | A |
|---|---|---|
| (inizio) | creazione ordine | Creato |
| Creato | pagamento ricevuto [importo corretto] | Pagato |
| Pagato | avvio preparazione [merce disponibile] | In preparazione |
| In preparazione | spedizione | Spedito |
| Spedito | consegna | Consegnato |
| Creato / Pagato | annullamento [secondo regole] | Annullato |

**b) Mancanze e ambiguità (4 punti, due da questo elenco o equivalenti):**
- L'annullamento da «Pagato»: richiede rimborso (non previsto tra gli stati).
- Annullamento da «In preparazione» o da «Spedito»: consentito? Con quali condizioni?
- Pagamento non ricevuto nel tempo: ordine che resta in «Creato» per sempre (manca un timer).
- Consegna fallita: manca la transizione da «Spedito» a un altro stato (reso al mittente).
- Pagamento parziale o doppio.

**c) Analisi di impatto del reso entro 14 giorni dalla consegna (6 punti, almeno cinque aree, circa 1,2 ciascuna):**

| Area | Domanda esempio |
|---|---|
| Requisiti e processo | Nuovi stati (Reso richiesto, Reso ricevuto, Rimborsato) e processi di verifica del prodotto |
| Regole | I 14 giorni sono di calendario o lavorativi? Da quando (consegna registrata)? Esclusioni per tipo di prodotto? |
| Dati | Serve la data di consegna affidabile; motivo del reso; stato del prodotto |
| Interfacce | Corriere per il ritiro; piattaforma di pagamento per il rimborso |
| Non funzionali e privacy | Audit delle operazioni di rimborso; conservazione dei dati |
| Test | Casi sul giorno 13, 14, 15 dopo la consegna; reso parziale |
| Persone e tempi | Formazione dell'assistenza clienti; modifica dei testi legali (da verificare con la consulenza) |

## 4. Valutazione
- Soglia di superamento: **65/100**.
- Fasce: 65-74 sufficiente; 75-89 buono; 90-100 ottimo.
- Punteggio consigliato per passare al livello avanzato: almeno 75/100, perché l'avanzato presuppone la padronanza di modelli, regole, requisiti non funzionali e tracciabilità.

## 5. Matrice di copertura

| Obiettivo del livello | Domande | Capitolo del libro |
|---|---|---|
| 1. Confrontare cascata, agile, ibrido e motivare la scelta | 1, 11 | 1 |
| 2. Pianificare elicitazione con più stakeholder e prioritizzare conflitti | 2, 3, 16 | 2 |
| 3. Modellare processi e comportamento con BPMN e UML | 4, 5, 20a, 20b | 3 |
| 4. Formalizzare regole con tabelle decisionali, completezza e coerenza | 6, 12, 19a, 19b | 4 |
| 5. Trasformare requisiti non funzionali in misurabili | 7, 8, 17 | 5 |
| 6. Specificare integrazioni e migrazioni a livello funzionale | 9, 13, 18 | 6 |
| 7. Tracciabilità e analisi di impatto | 10, 14, 20c | 7 |
| 8. Derivare casi di test e rivedere una specifica | 15, 19c, 19a | 8 |

## 6. Indicazioni dopo il test
| Domande sbagliate | Capitolo da ripassare |
|---|---|
| 1, 11 | 1 |
| 2, 3, 16 | 2 |
| 4, 5, 20a, 20b | 3 |
| 6, 12, 19a, 19b | 4 |
| 7, 8, 17 | 5 |
| 9, 13, 18 | 6 |
| 10, 14, 20c | 7 |
| 15, 19c | 8 |

Chi supera 75 passa al livello avanzato; chi ottiene tra 65 e 74 ripassa i capitoli indicati e rifà gli esempi svolti (tabella tariffa, mappatura, impatto di modifica) prima di proseguire.
