# ETL Project

A minimal, modular Python ETL pipeline demonstrating clean separation of the three ETL stages.

## Structure

| File | Stage |
|---|---|
| `extract.py` | Read raw data from `input.csv` |
| `transform.py` | Clean and transform the extracted data |
| `load.py` | Write the transformed output |
| `main.py` | Orchestrates extract → transform → load |

## Usage

```bash
python main.py
```

## License

GPL-3.0 — see [LICENSE](LICENSE).
