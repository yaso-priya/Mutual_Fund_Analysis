# Mutual Fund Analysis — Day 1

This starter project contains the ten supplied CSV datasets, a Pandas inspection script, a live NAV fetch script, and a short quality report.

## Project structure

```text
Mutual_Fund_Analysis_Day1/
├── data/
│   ├── raw/          # Ten provided CSVs; live_nav.csv is created by the API script
│   └── processed/
├── dashboard/
├── notebooks/
├── reports/
├── sql/
├── data_ingestion.py
├── live_nav_fetch.py
├── requirements.txt
└── .gitignore
```

## 1. Install dependencies (Windows PowerShell / VS Code terminal)

If a virtual environment is not already active:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Then install the packages:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If your VS Code prompt already begins with `(venv)` or `(.venv)`, your virtual environment is active; just run the two `pip` commands.

## 2. Inspect all ten supplied CSV files

```powershell
python data_ingestion.py
```

The script prints each CSV's shape, dtypes, and first five rows; explores fund houses, categories, sub-categories, and risk labels; checks fund-master AMFI codes against NAV history; and writes `reports/day1_data_quality_summary.md`.

The input loader accepts both the canonical names in this starter and the original downloaded names with long prefixes, provided they are in `data/raw/` and end with the expected filename (for example, `...-01_fund_master.csv`).

## 3. Fetch live NAV data

```powershell
python live_nav_fetch.py
```

This writes a combined CSV to `data/raw/live_nav.csv`. An internet connection is required. **Important:** when these assignment IDs were checked against current API metadata, five resolved to different funds; see `reports/live_api_code_mapping.md`. The script uses current name-verified codes, keeps the assignment IDs in a `brief_code` column, and stops if the API name no longer matches. If your instructor requires the literal IDs, ask which mapping to use before submitting.

## 4. Git commit and push

Check the project first:

```powershell
git status
```

Initialize Git only if this folder is not already a repository, then commit:

```powershell
git init
git add .
git commit -m "Day 1: Data ingestion complete"
git branch -M main
```

Create a **new empty** repository on GitHub in your browser (do not pre-add a README, `.gitignore`, or license). Then connect and push, replacing the placeholders with your GitHub username and repository name:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

If `git remote add origin` says `origin` already exists, use `git remote -v` to check it instead of adding another remote. Sign in through VS Code/Git Credential Manager if prompted; never paste a password or token into chat.

## Data note

AMFI scheme codes are numeric lookup identifiers. Their digits do not reliably encode a fund's house, category, or plan; use scheme metadata and validate code coverage against the NAV table.
