# BI Analytics Assignment 3, Group 090

CRISP-DM data analytics project for 188.429 Business Intelligence, TU Wien, WS 2026.

| Role | Name | MatNr. |
|---|---|---|
| Person A | Sebastian Hoch | 12450450 |
| Person B | Lukas Maier | 12450449 |

## Dataset

OkCupid Profiles: 59,946 user profiles, 31 columns.

- Source: https://www.kaggle.com/datasets/andrewmvd/okcupid-profiles
- Paper: Kim and Escobedo-Land (2015), Journal of Statistics Education 23(2), https://doi.org/10.1080/10691898.2015.11889737

## Setup

```bash
pip install -r requirements.txt
```

```bash
python get_data.py
```

## Report

The notebook writes the figures and numbers of the report to `report/generated/`. After a run is committed, `./sync_report.sh <path to the local Overleaf clone>` copies them into the Overleaf project and pushes them.

## License

- Code: MIT, see `LICENSE`.
- Drawing, project model, provenance, figures and texts: CC BY 4.0, see `LICENSE-CC-BY-4.0.md`.
- The dataset is not part of this repository and has no open license. `get_data.py` downloads it from Kaggle, and its use rests on the permission granted by OkCupid (Kim and Escobedo-Land, 2015).
