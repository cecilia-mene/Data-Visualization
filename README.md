# Tourism Pressure and Overtourism: Metropolis vs Alpine Municipalities (Milano–Cortina 2026)

This repository contains the raw data, data transformations, methodology, and chart data for the **Data Visualization** individual project work.

## Research Questions
* **Q1 (Primary):** Which Olympic territories (comparing Milan with Lombardy and Veneto mountain municipalities/provinces) recorded the highest tourism pressure index ($\text{Overnight stays} / \text{Resident population}$) in Q1 2026 compared to the pre-Olympic average (2023–2025)?
* **Q2 (Secondary – Composition):** Did the share of foreign tourists change compared to domestic tourists, or did the Games simply replace traditional ski tourism?
* **Q3 (Secondary – Accommodation type):** How is tourism pressure distributed between hotels (*esercizi alberghieri*) and non-hotel accommodation (*esercizi extra-alberghieri*, e.g., B&Bs, holiday rentals)?

## Repository Structure
* `raw/` — Original files downloaded directly from official portals (ISTAT and Regione Lombardia), kept completely unchanged.
* `sources/` — Detailed documentation of every data source, download date, licence, and Terms of Use verification (`sources/README.md`).
* `transformations/` — Scripts used to clean, filter, merge datasets via ISTAT administrative codes, and compute the tourism pressure index, along with the resulting merged CSV files.
* `charts/` — Final aggregated datasets behind each chart and exported chart images.
* `ai-conversations/` — Records of AI tool interactions used during the workflow (referenced in Appendix A of the project PDF).

## Licence
The original code, documentation, and visualisations in this repository are licensed under **CC BY 4.0** (compatible with the CC BY 4.0 licences of all underlying ISTAT and Regione Lombardia datasets).