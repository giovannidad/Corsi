---
titolo: Analista funzionale
sottotitolo: Test di verifica · Versione del docente
livello: Livello avanzato
---

## 1. Chiave rapida

| Domanda | Risposta | | Domanda | Risposta |
|---|---|---|---|---|
| 1 | B | | 11 | V |
| 2 | C | | 12 | F |
| 3 | D | | 13 | F |
| 4 | A | | 14 | V |
| 5 | B | | 15 | V |
| 6 | C | | 16-18 | Aperte (griglia) |
| 7 | D | | 19-20 | Casi (griglia) |
| 8 | A | | | |
| 9 | C | | | |
| 10 | B | | | |

## 2. Soluzioni commentate

### Sezione A (3 punti ciascuna)

**1. B.** 150.000 / 40.000 = 3,75 anni. A divide per 50.000 (errore sul beneficio); C usa 33.333; D inverte il rapporto (40.000/150.000 ≈ 0,27).

**2. C.** Misura un risultato per l'organizzazione. A, B e D sono indicatori di attività: misurano l'impegno, non il valore.

**3. D.** Definizione di contesto delimitato. A confonde con la struttura del team; B con lo schema dati; C con l'interfaccia.

**4. A.** Lo strato anticorruzione traduce il modello esterno per proteggere il proprio. B descrive il kernel condiviso; C e D non c'entrano.

**5. B.** Specifica un ritardo massimo misurabile e lo stato intermedio. A è irrealizzabile con esiti asincroni; C non è misurabile; D è una soluzione tecnica, non un comportamento.

**6. C.** «Imposta a Pagato» ripetuto produce lo stesso stato. A e B cambiano il valore a ogni ripetizione; D invia più mail.

**7. D.** L'inventario degli output è il primo passo: gli output sono ciò da cui altri dipendono. A è un progetto diverso; B espone a documentazione superata; C è un passo successivo e parziale.

**8. A.** Dati sulla salute di minori: si apre un punto aperto con responsabile e si coinvolge chi risponde della protezione dei dati. B rimanda troppo tardi; C è una decisione che non spetta all'analista; D è errato (esistono basi e deroghe).

**9. C.** Il minimo è condizione di ammissibilità, la miglioria è valutata con punteggio. A, B e D sono errate.

**10. B.** È una posizione; l'interesse può essere evitare gli insoluti. A confonde i termini; C e D sono altri concetti.

### Sezione B (2 punti: 1 per V/F, 1 per la motivazione)

**11. V.** Senza valore di partenza non si dimostra il miglioramento.

**12. F.** La difformità va segnalata, quantificata e decisa da chi ne ha l'autorità: cambia gli importi pagati.

**13. F.** I controlli automatici individuano solo una parte dei problemi; servono prove manuali e, se possibile, utenti reali.

**14. V.** Senza metodo di misura non si può dimostrare il mancato rispetto della soglia e quindi applicare la penale.

**15. V.** Si ottimizza la metrica anziché la qualità (legge di Goodhart, in sostanza).

## 3. Griglie di correzione

### Domanda 16 (10 punti): esito duplicato e mancante
| Elemento atteso | Punti |
|---|---|
| (a) Requisito: un esito con codice già registrato è ignorato senza modificare il saldo, e registrato come duplicato nell'audit | 2 |
| (a) Criterio GWT coerente (dato P-100 già registrato, quando arriva di nuovo, allora il saldo non cambia e il duplicato è tracciato) | 2 |
| (b) Requisito: se l'esito non arriva entro 24 ore, il sistema interroga la piattaforma o apre una verifica manuale e lo stato resta «in elaborazione» | 2 |
| (b) Criterio GWT coerente (dato pagamento senza esito da 24 ore, quando scade il tempo, allora parte la verifica e l'ufficio è avvisato) | 2 |
| Spiega che senza identificativo univoco non si distingue un duplicato da un nuovo pagamento dello stesso importo | 2 |

Errori: soluzioni tecniche («usare una coda») al posto del comportamento (-1); criteri non osservabili (-1).

### Domanda 17 (10 punti): big bang e interessi
| Elemento atteso | Punti |
|---|---|
| Posizioni: dirigente «spegnere a gennaio, un solo giorno»; responsabile scuola «non rischiare errori». Interessi: dirigente (costi del doppio sistema, scadenze, finanziamento); responsabile (continuità del servizio, niente errori sugli importi) | 3 |
| Tre opzioni con pro e contro (per esempio per fasi, parallelo per un mese, strangler sulla funzione iscrizione) | 3 |
| Criteri oggettivi (rischio, costo del doppio esercizio, vincoli di finanziamento, esperienze di altri enti, dati di una prova in parallelo) | 2 |
| Registrazione nel registro delle decisioni: contesto, opzioni, scelta, motivazione, decisore, data | 2 |

### Domanda 18 (10 punti): revisione tra pari
| Elemento atteso | Punti |
|---|---|
| Preparazione (documento con anticipo, lista di controllo, revisore diverso dagli autori) | 2 |
| Commenti per gravità (bloccanti, importanti, di forma) e chiusura del ciclo con risposta e decisione | 2 |
| Lista di controllo coerente (ambiguità, completezza, coerenza, verificabilità, tracciabilità, fattibilità, terminologia) | 2 |
| Due commenti ben formulati (specifici, con proposta) e due da evitare (vaghi, personali) | 2 |
| Due antipattern pertinenti (per esempio specifica-soluzione, requisito orfano, ignorare l'eccezione, documento cimitero) | 2 |

### Domanda 19 (15 punti): business case e legacy

**a) (4 punti).** Beneficio netto annuo = 1.200 × 30 + 4.000 − 12.000 = 36.000 + 4.000 − 12.000 = **28.000 €**. Payback = 90.000 / 28.000 ≈ **3,2 anni**. (2 punti per il beneficio netto, 2 per il payback; -1 se i costi annui non sono sottratti.)

**b) (5 punti).** Il payback (3,2 anni) supera la soglia di 3: il progetto, così com'è, non passa (1 punto). Tre azioni oneste, per esempio: ridurre il perimetro (togliere funzioni «Could»); condividere il servizio con altri enti per dividere i costi; dichiarare i benefici non monetari (qualità del servizio, tempi per il cittadino, conformità) e lasciare la valutazione a chi decide; verificare le ipotesi (da dove vengono le 1.200 ore?). Ogni azione motivata e senza gonfiare i benefici: 1,3 punti ciascuna (si valuta fino a 4). Si toglie 1 punto se propone di aumentare i benefici senza fondamento.

**c) (6 punti).** Effetto annuo: 800 × 0,25 × 10 = **2.000 €** (2 punti). Direzione: il vecchio sistema arrotondava *all'ingiù*, quindi le famiglie pagavano di meno e l'ente incassava circa 2.000 € in meno all'anno (1 punto). Trattamento: scoperta e quantificazione; non correggere né replicare in silenzio; portare la decisione a chi ne ha l'autorità (ragioneria, dirigente) con le opzioni: mantenere, correggere, formalizzare con regolamento; segnalare la difformità e registrarla come regola e punto aperto (3 punti).

### Domanda 20 (15 punti): estratto di capitolato

**a) (8 punti, quattro problemi circa 2 ciascuno).**

| Frase | Problema | Riscrittura (valori da concordare) |
|---|---|---|
| «elevata sicurezza dei dati dei minori» | Non misurabile | Accesso ai dati di un alunno consentito solo a genitore o delegato; ogni accesso registrato nell'audit; test di sicurezza con esiti documentati prima del rilascio |
| «interfaccia moderna» | Gusto, non requisito | Eliminare; sostituire con requisiti di accessibilità verificabili (tastiera, etichette, errori) secondo le norme e linee guida vigenti da verificare |
| «assistenza qualificata» | Non misurabile; nessuna penale applicabile | Richieste bloccanti prese in carico entro 2 ore lavorative nel 95% dei casi, misurato mensilmente; qualifica del personale dichiarata in offerta |
| «conforme alle norme» | Quali norme? Quali versioni? | Elenco chiuso e datato di norme e linee guida, con rimando al testo vigente |

**b) (4 punti).** Tre domande tra: base giuridica del trattamento; finalità e possibile riuso; chi può accedere ai dati sulle allergie; tempi di conservazione e cancellazione; misure di protezione; ruoli (titolare e responsabile del trattamento) e contratto con il fornitore; necessità di una DPIA. Indicare come destinatario il responsabile della protezione dei dati e/o il titolare (1,3 punti per domanda).

**c) (3 punti).** Esempio: requisiti minimi: sicurezza degli accessi e audit; conformità a norme di accessibilità; livello di assistenza di base. Migliorie valutate: tempi di assistenza migliori della soglia, funzioni aggiuntive di supporto all'utente dimostrate con prova. Si valuta la coerenza della motivazione (ammissibilità contro valutazione a punteggio).

## 4. Valutazione
- Soglia di superamento: **70/100**.
- Fasce: 70-79 sufficiente; 80-89 buono; 90-100 ottimo.
- Poiché non esiste un livello successivo, il punteggio indica la padronanza raggiunta; sotto 70 si consiglia di ripassare i capitoli indicati e di applicare il metodo a un caso reale con una revisione tra pari.

## 5. Matrice di copertura

| Obiettivo del livello | Domande | Capitolo del libro |
|---|---|---|
| 1. Valutare un progetto in termini di valore (obiettivi, indicatori, business case) | 1, 2, 11, 19a, 19b | 1 |
| 2. Progettare linguaggio condiviso e contesti con event storming | 3, 4 | 2 |
| 3. Valutare l'effetto di vincoli architetturali sulla specifica | 5, 6, 16 | 3 |
| 4. Reverse engineering di un sistema legacy e strategia di sostituzione | 7, 12, 17, 19c | 4 |
| 5. Integrare sicurezza, privacy, DPIA e accessibilità | 8, 13, 20b | 5 |
| 6. Valutare un capitolato e redigere requisiti di acquisizione | 9, 14, 20a, 20c | 6 |
| 7. Diagnosticare ambiguità e progettare una strategia di negoziazione | 10, 17 | 7 |
| 8. Impostare la qualità dell'analisi e guidare un team | 15, 18 | 8 |

## 6. Indicazioni dopo il test
| Domande sbagliate | Capitolo da ripassare |
|---|---|
| 1, 2, 11, 19a, 19b | 1 |
| 3, 4 | 2 |
| 5, 6, 16 | 3 |
| 7, 12, 17, 19c | 4 |
| 8, 13, 20b | 5 |
| 9, 14, 20a, 20c | 6 |
| 10 | 7 |
| 15, 18 | 8 |

Dopo il test, il docente può proporre ai partecipanti una discussione su un caso reale portato da loro e la stesura di un piano di sviluppo di sei mesi (capitolo 8).
