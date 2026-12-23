---
titolo: Analista funzionale
sottotitolo: Test di verifica · Versione del docente
livello: Livello base
---

## 1. Chiave rapida

| Domanda | Risposta | | Domanda | Risposta |
|---|---|---|---|---|
| 1 | B | | 11 | F |
| 2 | D | | 12 | V |
| 3 | A | | 13 | F |
| 4 | C | | 14 | F |
| 5 | B | | 15 | V |
| 6 | D | | 16-18 | Aperte (griglia) |
| 7 | A | | 19-20 | Esercizi (griglia) |
| 8 | C | | | |
| 9 | B | | | |
| 10 | C | | | |

## 2. Soluzioni commentate

### Sezione A (3 punti ciascuna)

**1. B.** L'analista funzionale descrive *che cosa* il sistema deve fare, in modo verificabile. A è analisi tecnica; C è sviluppo; D è project management.

**2. D.** «Un cruscotto con grafici a torta» è una soluzione già scelta: dice come, non perché. Si risale al bisogno chiedendo a che cosa serve. A sarebbe l'errore di chi prende la richiesta per il bisogno; B e C non c'entrano.

**3. A.** È l'unica con soglia e criterio misurabili (2 secondi, 95%). B, C e D usano parole vaghe (veloce, facile, adeguato) che non si possono verificare.

**4. C.** Contiene due funzioni distinte (inviare conferma, bloccare l'account): vanno separate in due requisiti. A, B e D dicono una sola cosa.

**5. B.** Invita a raccontare ed è aperta. A, C e D sono chiuse: ammettono un sì/no o un dato puntuale.

**6. D.** Ogni lacuna si registra come punto aperto con responsabile. A e B introducono assunzioni non dichiarate, che diventano difetti nascosti; C sposta il problema a valle, dove costa di più.

**7. A.** Il gateway esclusivo sceglie un solo percorso. B descrive il parallelo; C l'evento di fine; D la corsia.

**8. C.** Verbo + oggetto. A è troppo generico; B è un sostantivo; D è una frase descrittiva, non il nome di un'attività.

**9. B.** L'attore è un ruolo esterno al sistema. A è interno al sistema; C è una persona, non un ruolo; D è una parte del sistema.

**10. C.** Ha il formato «Come… voglio… in modo da…». A è un requisito, B un compito tecnico, D ha come «utente» il sistema.

### Sezione B (2 punti: 1 per V/F, 1 per la motivazione)

**11. F.** È l'inverso: la funzionale dice *che cosa*, la tecnica *come*.

**12. V.** Definizione di requisito non funzionale (prestazioni, sicurezza, accessibilità...).

**13. F.** Un caso d'uso comprende scenario principale e scenari alternativi ed eccezioni: sono la parte più preziosa.

**14. F.** È una divisione per strati tecnici: le parti non danno valore da sole. Si divide per valore e per flusso.

**15. V.** Le regole cambiano più spesso, discendono da norme o scelte organizzative e vanno ritrovate con facilità.

## 3. Griglie di correzione

### Domanda 16 (10 punti): caso d'uso
| Elemento atteso | Punti |
|---|---|
| Nome (verbo + oggetto), attore principale (Genitore) e obiettivo | 2 |
| Precondizioni coerenti (per esempio utente autenticato, importo da pagare) | 1 |
| Scenario principale di almeno 5 passi, alternando azione dell'attore e risposta del sistema | 3 |
| Scenario di pagamento rifiutato: il sistema mostra l'esito, non registra il pagamento, propone di riprovare | 2 |
| Un secondo scenario alternativo o eccezione sensato (per esempio abbandono, servizio non disponibile) | 1 |
| Postcondizioni | 1 |

Errori che fanno perdere punti: più azioni in un solo passo; attore indicato come persona (invece di ruolo); solo percorso felice.

### Domanda 17 (10 punti): intervista
| Elemento atteso | Punti |
|---|---|
| Obiettivo dell'intervista | 2 |
| Materiale e interlocutore preparati (moduli, documenti, ruolo) | 2 |
| Una domanda aperta e una chiusa con esempio appropriato | 3 |
| Domande su eccezioni, volumi o vincoli (almeno una citata) | 1 |
| Dopo: verbale da far correggere, punti aperti/assunzioni registrate | 2 |

Punteggio parziale: 1 punto se l'elemento è citato ma generico.

### Domanda 18 (10 punti): glossario e modello del dominio
| Elemento atteso | Punti |
|---|---|
| Glossario: un solo termine per concetto, evita fraintendimenti | 3 |
| Modello del dominio: concetti reali, attributi, relazioni e cardinalità | 3 |
| Differenza con lo schema del database: il modello è indipendente dalla tecnologia, lo schema è la realizzazione fisica (tabelle, chiavi, indici) | 3 |
| Esempio breve | 1 |

### Domanda 19 (15 punti): requisiti
**Soluzione di riferimento** (sono possibili varianti):

| ID | Requisito | Tipo | Soglia proposta | MoSCoW |
|---|---|---|---|---|
| R1 | Il sistema deve permettere all'utente autenticato di prenotare un libro | Funzionale | | Must |
| R2 | Il sistema deve permettere all'utente di ritirare un libro prenotato registrandone il ritiro | Funzionale | | Must |
| R3 | Il sistema deve rispondere a ogni ricerca nel catalogo in meno di 3 secondi per il 95% delle richieste (proposta da concordare) | Non funzionale | 3 s, 95% | Should |
| R4 | Un utente al primo accesso deve riuscire a prenotare un libro in meno di 5 minuti (proposta da concordare) | Non funzionale | 5 min | Should |

| Parte | Punti |
|---|---|
| a) almeno tre requisiti singolari, nella forma «Il sistema deve…», con prenotare e ritirare separati | 5 (1,5 per requisito corretto fino a 5) |
| b) classificazione corretta; soglie misurabili dichiarate come proposta | 5 |
| c) priorità MoSCoW con motivazione coerente | 5 |

Errori: lasciare «veloce» o «facilmente» senza soglia (-2); requisiti ancora non singolari (-1 ciascuno); soglie presentate come fatti (-1).

### Domanda 20 (15 punti): processo e storia
**Soluzione di riferimento** (testuale):

```
Corsia Utente
  (Inizio) → [Chiedere il libro al banco]
Corsia Bibliotecario
  → [Cercare il titolo nel catalogo]
  → <X Libro disponibile?>
       sì → [Mettere da parte il libro] → [Annotare il nome dell'utente] → [Chiudere la richiesta] → (Fine: libro prenotato)
       no → [Proporre la lista d'attesa]
Corsia Utente
  → <X Accetta la lista d'attesa?>
       sì → Corsia Bibliotecario: [Inserire l'utente in lista d'attesa] → [Chiudere la richiesta] → (Fine: in lista d'attesa)
       no → Corsia Bibliotecario: [Chiudere la richiesta] → (Fine: nessuna prenotazione)
```

**Storia**: «Come utente della biblioteca, voglio prenotare un libro dal sito, in modo da non dovermi recare al banco per chiedere se è disponibile.»

- Libro disponibile: *Dato che* sono autenticato e il libro è disponibile, *quando* lo prenoto, *allora* il sistema lo mette da parte a mio nome e mi mostra la conferma.
- Libro non disponibile: *Dato che* il libro non è disponibile, *quando* chiedo di prenotarlo, *allora* il sistema mi propone la lista d'attesa e, se accetto, mi mostra la mia posizione.

| Parte | Punti |
|---|---|
| a) corsie corrette | 1 |
| a) attività nominate verbo + oggetto | 2 |
| a) due gateway esclusivi con uscite etichettate | 2 |
| a) eventi di inizio e fine su ogni percorso | 2 |
| b) storia nel formato «Come… voglio… in modo da…» con ruolo, obiettivo e beneficio | 3 |
| b) criteri Given-When-Then osservabili e coerenti con la storia (2,5 ciascuno) | 5 |

Errori: gateway senza etichette (-1); un percorso senza fine (-1); criteri non osservabili o con più azioni insieme (-1).

## 4. Valutazione
- Soglia di superamento: **60/100**.
- Fasce: 60-74 sufficiente; 75-89 buono; 90-100 ottimo.
- Punteggio per passare al livello medio: almeno 70/100, perché il livello medio presuppone di padroneggiare requisiti, BPMN e casi d'uso.

## 5. Matrice di copertura

| Obiettivo del livello | Domande | Capitolo del libro |
|---|---|---|
| 1. Distinguere analisi funzionale, tecnica e business analysis; ruolo dell'analista | 1, 11 | 1 |
| 2. Classificare bisogno, requisito, soluzione | 2 | 2 |
| 3. Scrivere requisiti funzionali e non funzionali verificabili | 3, 4, 12, 19 | 2 |
| 4. Condurre un'intervista e registrare esiti e punti aperti | 5, 6, 17 | 3 |
| 5. Rappresentare un processo in BPMN | 7, 8, 20a | 4 |
| 6. Redigere un caso d'uso e il diagramma | 9, 13, 16 | 5 |
| 7. Scrivere user story con INVEST e Given-When-Then | 10, 14, 20b | 6 |
| 8. Costruire modello del dominio, glossario e documento di analisi | 15, 18, 19 | 7, 8 |


## 6. Indicazioni dopo il test
| Domande sbagliate | Capitolo da ripassare |
|---|---|
| 1, 11 | 1 |
| 2, 3, 4, 12, 19 | 2 |
| 5, 6, 17 | 3 |
| 7, 8, 20a | 4 |
| 9, 13, 16 | 5 |
| 10, 14, 20b | 6 |
| 15, 18 | 7, 8 |

Chi supera 70 passa al livello medio; chi ottiene tra 60 e 69 ripassa i capitoli indicati e svolge di nuovo gli esempi del libro prima di proseguire.
