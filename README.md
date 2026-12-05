# Mathematicians' Reactions to AI-Generated Math Manuscripts

Hackathon project: analysis of mathematicians' public reactions to OpenAI's release
of AI-generated math manuscripts (release date: 2026-10-06).

## Run (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_pipeline.py
python -m pytest -q
streamlit run app.py
```

## Pipeline

```
data/raw/items.csv
      |
      v
[s1_collect]  -> data/out/s1_register.csv  (+ s1_rejected.csv)
      |
      v
[s2_classify] -> data/out/s2_classified.csv
      |
      v
[s3_label]    -> data/out/s3_labeled.csv
      |   check (vs data/raw/manual_labels.csv) -> data/out/s3_agreement.json
      v
[s4_results]  -> data/out/s4_r1_sentiment.csv, data/out/s4_r2_impact.csv
      |
      v
app.py (Streamlit dashboard)
```

All paths and label sets live in `config.py`. See `src/README.md` for stage ownership.

## Team contributions

- **P1:**
- **P2:**
- **P3:**
- **P4:**
