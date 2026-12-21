# Festival di Sanremo, FantaSanremo e turismo in città (2015–2025)

Progetto di Data Visualization dedicato all'analisi dell'evoluzione del **Festival di Sanremo** nel periodo **2015–2025**, mettendo a confronto tre dimensioni:
1. l'impatto **turistico reale** sul Comune di Sanremo (arrivi, presenze e tipologia di strutture ricettive);
2. la **popolarità mediatica e digitale** (ascolti TV, share e interesse di ricerca su Google Trends);
3. il ruolo dell'avvento del **FantaSanremo** (dal 2020 in poi) come fenomeno partecipativo digitale.

## Domande di ricerca

* **Q1 – Turismo reale:** Come sono cambiati gli arrivi e le presenze turistiche (e il peso tra esercizi alberghieri ed extra-alberghieri) a Sanremo dal 2015 al 2025?
* **Q2 – Media vs. territorio:** La crescita di share TV e interesse digitale negli stessi anni si riflette in un aumento proporzionale delle presenze turistiche in città?
* **Q3 – Effetto FantaSanremo:** Dal periodo di esplosione del gioco (2020–2022) al 2025 si osserva uno scalino più marcato nello share e nell'interesse digitale rispetto al periodo 2015–2019?

## Struttura della repository

```text
Data-Visualization/
├── README.md                  # Panoramica del progetto, domande Q1–Q3 e metodo
├── raw/                       # Dati originali scaricati, mai modificati
├── sources/
│   └── README.md              # URL, data di download, licenze e limiti delle fonti
├── transformations/           # Copie di lavoro (v2, v3...), script di pulizia e CSV uniti
├── charts/                    # Grafici finali e relativi CSV aggregati
└── ai-conversations/          # Link/trascrizioni delle chat AI (Appendix A)