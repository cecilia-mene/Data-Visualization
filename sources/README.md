# Sources and Licences

This file documents all data sources stored in the `raw/` folder, including reference URLs, download dates, reuse licences, terms of use, and main methodological limitations.

## Summary of Datasets in `raw/`

| File / Folder in `raw/` | Institution / Source | Download Date | Source URL | Licence / Terms |
| :--- | :--- | :---: | :--- | :--- |
| `dati_comunali` | **ISTAT** (*IstatData* – Occupancy of tourist accommodation establishments) | 14/12/2026 | [ISTAT – Survey](https://www.istat.it/informazioni-sulla-rilevazione/movimento-dei-clienti-negli-esercizi-ricettivi/) · [EsploraDati](https://esploradati.istat.it/) | **CC BY 4.0** ([ISTAT Legal Notice](https://www.istat.it/note-legali/)) |
| `sanremo_share_2015_2025.csv` | **Secondary data** (Rai / Auditel via *All Music Italia* and *Wikipedia*) | 21/12/2026 | [All Music Italia – Sanremo ratings history](https://www.allmusicitalia.it/sanremo/ascolti-sanremo-1987-2026-share-spettatori.html) | News/secondary data (mandatory source attribution; to be spot-checked) |
| `fantasanremo_albo_oro_2020_2026.csv` | **Wikipedia** (*FantaSanremo – Hall of Fame / Albo d'oro*) | 21/12/2026 | [FantaSanremo – Wikipedia](https://it.wikipedia.org/wiki/FantaSanremo) | **CC BY-SA 4.0** |
| `google_trends_sanremo_2015_2025.csv` | **Google Trends** | 21/12/2026 | [trends.google.it](https://trends.google.it/) | Google Trends Terms of Service |
| `Com01012026_g/` and `ProvCM01012026_g/` *(optional)* | **ISTAT** (Territorial bases – Generalized administrative boundaries) | 14/12/2026 | [ISTAT – Administrative boundaries](https://www.istat.it/notizia/confini-delle-unita-amministrative-a-fini-statistici-al-1-gennaio-2018-2/) | **CC BY 4.0** ([ISTAT Legal Notice](https://www.istat.it/note-legali/)) |

## Methodological Details, Extraction Parameters, and Limitations

### 1. `dati_comunali` (ISTAT)
* **Content used:** `Comunali annuali` sheet (with checks on `Comunali Mensili`), filtered for Region *Liguria*, Municipality *Sanremo*, period *2015–2025*.
* **Attribution:** *Source: Istat – Occupancy of tourist accommodation establishments (Movimento dei clienti negli esercizi ricettivi)*.
* **Main limitations:**
  * Detailed values with few establishments are suppressed with `(*)` to protect statistical confidentiality.
  * The survey only includes guests staying overnight in registered accommodation facilities and excludes day-trippers without an overnight stay.
  * Consolidated municipal data end in 2025.

### 2. `sanremo_share_2015_2025.csv`
* **Content:** one row per edition (2015–2025) with `anno` (year), `conduttore` (host), `telespettatori_medi` (average viewers), and `share_media_pct` (average audience share %).
* **Note on AI use:** file structured with AI assistance based on the cited secondary sources; values must be spot-checked directly on the source page prior to final publication (declared in *Appendix A*).
* **Main limitations:**
  * Not a primary open dataset released directly by Auditel.
  * **Metric discontinuity (2025):** up to 2024, averages reflect traditional television viewing; starting in 2025, *Total Audience* is introduced (which includes streaming and connected devices).

### 3. `fantasanremo_albo_oro_2020_2026.csv`
* **Content:** *Albo d'oro* (Hall of Fame) table (2020–2026) with `edizione`, `anno`, `utenti_unici`, `squadre_iscritte`, `leghe`, `artista_vincitore`, `punteggio_artista_vincitore`, `punteggio_vincitore`, and `note`.
* **Main limitations:**
  * Collaborative source (*crowd data*): figures should be spot-checked against news articles or official sources.
  * The `punteggio_vincitore` field for 2021 is empty in `raw/` and needs to be checked directly on Wikipedia.
  * For 2025 and 2026, the number of unique users is reported as an approximate estimate (`~`) on the source page.
  * **Rule change (2023):** up to 2022, only 1 team per user was allowed; from 2023 onward, each user can register multiple teams.
  * The 2026 edition is included for context only; the main comparison with ISTAT data ends in 2025.

### 4. `google_trends_sanremo_2015_2025.csv`
* **Download parameters (for reproducibility):**
  * **Comparison:** Topic `FantaSanremo` vs Topic `Festival di Sanremo` (*Music festival*).
  * **Geographic area:** *Italy*.
  * **Time range:** `Jan 1, 2015 – Dec 31, 2025`.
* **Main limitations:**
  * Values are expressed on a **relative 0–100 index** (