# Sources and Licences

Questo file documenta tutte le fonti dati presenti nella cartella `raw/`, con URL di riferimento, data di download, licenza di riutilizzo, termini d'uso e principali limiti metodologici.

## Riepilogo dei dataset in `raw/`

| File / Cartella in `raw/` | Ente / Fonte | Data download | URL sorgente | Licenza / Termini |
| :--- | :--- | :---: | :--- | :--- |
| `dati_comunali` | **ISTAT** (*IstatData* – Movimento dei clienti negli esercizi ricettivi) | 14/12/2026 | [ISTAT – Rilevazione](https://www.istat.it/informazioni-sulla-rilevazione/movimento-dei-clienti-negli-esercizi-ricettivi/) · [EsploraDati](https://esploradati.istat.it/) | **CC BY 4.0** ([Note legali ISTAT](https://www.istat.it/note-legali/)) |
| `sanremo_share_2015_2025.csv` | **Dati secondari** (Rai / Auditel via *All Music Italia* e *Wikipedia*) | 21/12/2026 | [All Music Italia – Storico ascolti Sanremo](https://www.allmusicitalia.it/sanremo/ascolti-sanremo-1987-2026-share-spettatori.html) | Dati di cronaca/secondari (citazione fonte obbligatoria; da verificare a campione) |
| `fantasanremo_albo_oro_2020_2026.csv` | **Wikipedia** (*FantaSanremo – Albo d'oro*) | 21/12/2026 | [FantaSanremo – Wikipedia](https://it.wikipedia.org/wiki/FantaSanremo) | **CC BY-SA 4.0** |
| `google_trends_sanremo_2015_2025.csv` | **Google Trends** | 21/12/2026 | [trends.google.it](https://trends.google.it/) | Termini di servizio Google Trends |
| `Com01012026_g/` e `ProvCM01012026_g/` *(opzionali)* | **ISTAT** (Basi territoriali – Confini amministrativi generalizzati) | 14/12/2026 | [ISTAT – Confini amministrativi](https://www.istat.it/notizia/confini-delle-unita-amministrative-a-fini-statistici-al-1-gennaio-2018-2/) | **CC BY 4.0** ([Note legali ISTAT](https://www.istat.it/note-legali/)) |

## Dettagli metodologici, parametri di estrazione e limiti

### 1. `dati_comunali` (ISTAT)
* **Contenuto utilizzato:** foglio `Comunali annuali` (e controllo su `Comunali Mensili`), filtrato su Regione *Liguria*, Comune *Sanremo*, periodo *2015–2025*.
* **Attribuzione:** *Fonte: Istat – Movimento dei clienti negli esercizi ricettivi*.
* **Limiti principali:**
  * I valori di dettaglio con poche strutture sono oscurati con `(*)` per tutela del segreto statistico.
  * La rilevazione include solo chi pernotta in strutture ricettive registrate ed esclude i visitatori in giornata senza pernottamento.
  * I dati comunali consolidati si fermano al 2025.

### 2. `sanremo_share_2015_2025.csv`
* **Contenuto:** una riga per edizione (2015–2025) con `anno`, `conduttore`, `telespettatori_medi`, `share_media_pct`.
* **Nota sull'uso AI:** file strutturato con supporto AI a partire dalle fonti secondarie citate; i valori vanno verificati a campione direttamente sulla pagina sorgente prima della pubblicazione finale (dichiarazione in *Appendix A*).
* **Limiti principali:**
  * Non è un dataset open data primario rilasciato direttamente da Auditel.
  * **Discontinuità metrica (2025):** fino al 2024 le medie riportano l'ascolto televisivo tradizionale; nel 2025 subentra la *Total Audience* (che include streaming e dispositivi connessi).

### 3. `fantasanremo_albo_oro_2020_2026.csv`
* **Contenuto:** tabella *Albo d'oro* (2020–2026) con `edizione`, `anno`, `utenti_unici`, `squadre_iscritte`, `leghe`, `artista_vincitore`, `punteggio_artista_vincitore`, `punteggio_vincitore`, `note`.
* **Limiti principali:**
  * Fonte collaborativa (*crowd data*): dati da verificare a campione con articoli/fonti ufficiali.
  * Il campo `punteggio_vincitore` del 2021 è vuoto in `raw/` e va controllato direttamente su Wikipedia.
  * Per il 2025 e il 2026 il numero di utenti unici è riportato come stima approssimata (`~`) sulla fonte.
  * **Cambio regola (2023):** fino al 2022 era consentita 1 squadra per utente; dal 2023 ciascun utente può iscrivere più squadre.
  * L'edizione 2026 è inclusa solo per contesto; il confronto principale con ISTAT si ferma al 2025.

### 4. `google_trends_sanremo_2015_2025.csv`
* **Parametri di download (per replicabilità):**
  * **Confronto:** Argomento `FantaSanremo` vs Argomento `Festival di Sanremo` (*Festival musicale*).
  * **Area geografica:** *Italia*.
  * **Intervallo temporale:** `1 gen 2015 – 31 dic 2025`.
* **Limiti principali:**
  * Valori espressi su **indice relativo 0–100** (non volumi assoluti di ricerca o numero di utenti).
  * *Bias* di rappresentatività (*crowd data*): riflette l'interesse di chi usa attivamente la ricerca online, escludendo o sottorappresentando fasce meno digitalizzate.

## Compatibilità licenze per il Project Work

Tutte le fonti aperte principali utilizzano **CC BY 4.0** (ISTAT) e **CC BY-SA 4.0** (Wikipedia). Per garantire piena compatibilità con la clausola *ShareAlike* di Wikipedia, il progetto e le visualizzazioni derivate sono rilasciati con licenza **CC BY-SA 4.0**.
```[cite: 3, 5, 6, 8, 11]

Quando l'hai salvato in `sources/README.md`, possiamo passare alla cartella `transformations/` per iniziare la pulizia di `dati_comunali` e `google_trends_sanremo_2015_2025.csv`.