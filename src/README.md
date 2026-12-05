# Pipeline stages

| Folder         | Owner | Input -> Output                                              |
|----------------|-------|--------------------------------------------------------------|
| `s1_collect/`  | P2    | `RAW_ITEMS` -> `S1_OUT`, `S1_REJECTED`                       |
| `s2_classify/` | P3    | `S1_OUT` -> `S2_OUT`                                         |
| `s3_label/`    | P1    | `S2_OUT` -> `S3_OUT`; check: `S3_OUT` + `MANUAL_LABELS` -> `S3_AGREEMENT` |
| `s4_results/`  | P3    | `S3_OUT` -> `S4_R1`, `S4_R2`                                 |

Names in the table are constants in `config.py`.

## Rules

1. Each folder must have `run()` in `main.py`.
2. Owners can add any number of `.py` files in their own folder.
3. Always read paths from `config.py` (never hardcode paths).
4. Edit only your own folder.
