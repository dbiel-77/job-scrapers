# Job Scraper for Provincial Government Opportunities

This repository contains a small scraper for collecting government job postings from provincial and territorial job boards across Canada.

## What it does
- Uses a curated list of provincial and territory government job URLs.
- Scrapes each source for job-related links using heuristic filtering.
- Exports results to `scraped_jobs.csv`.
- Includes youth-friendly and government-only sources.

## Setup
1. Create a Python virtual environment if desired.
2. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```

## Run
```powershell
python scrape_jobs.py
```

To limit scraping to specific provinces:
```powershell
python scrape_jobs.py --province Ontario --province Alberta
```

To change output file:
```powershell
python scrape_jobs.py --output provincial_jobs.csv
```

## Notes
- The script is intentionally broad to support many provincial sources.
- Some government pages use JavaScript or advanced portals, so extraction is best-effort.
- Use the output CSV as a starting point and refine sources or parsing rules for the strongest provincial spread.
