# Owghat-py (`Asset`)

A Python utility and SQLite data store for fetching, storing, and querying Islamic prayer times (*Owghat-e Shar'i*) using Jalali dates.

## Overview

This directory contains scripts for:
- Fetching daily prayer times (`Imsaak`, `Sunrise`, `Noon`, `Sunset`, `Maghreb`, `Midnight`) from Iranian prayer-time APIs (`api.keybit.ir` and `prayer.aviny.com`).
- Storing and querying prayer times in a local SQLite database (`new_prayer.db`) keyed by Jalali date (`YYYY-MM-DD`).
- Checking today's prayer times and calculating the time remaining until the next upcoming prayer.

## Project Structure

| File / Directory | Description |
| :--- | :--- |
| `backend.py` | SQLite helper module for `new_prayer.db` (`create_database`, `add_time`, `drop_table`, `read_data`). Automatically ensures the `new_prayer` table exists when imported. |
| `oprayer.py` | Offline prayer-time lookup module (`show_prayer()`) that reads today's Jalali date from `new_prayer.db`, prints all prayer times, and computes the time remaining until the next prayer. |
| `prayer.py` | Populates `new_prayer.db` for year `1404` by querying `https://api.keybit.ir/owghat` (configured for coordinates `lat=36.210356`, `long=57.678625` — Sabzevar). Also includes helper functions (`show_all_prayer`, `show_prayer_time`, `find_now_prayer`). |
| `prayer-aviny.py` | Alternative API client that fetches prayer times from `https://prayer.aviny.com/api/prayertimes/<city_code>` (configured with `city_code = "822"`). |
| `get.py` | Small script testing `https://api.keybit.ir/owghat` with `city="سبزوار"`. |
| `get-test.py` | Small script testing `https://api.keybit.ir/ayamidanid`. |
| `CrDatabase.py` | Empty placeholder file (0 bytes). |
| `new_prayer.db` | SQLite database containing table `new_prayer` with 371 entries (`1404-01-02` to `1404-12-31`). |
| `old_database/` | Archived SQLite databases for previous years: `1401/new_praytime.db` (186 rows, `1401-07-01` to `1401-12-31`) and `1402/new_prayer.db` (370 rows, `1402-01-02` to `1402-12-31`). |

## Database Schema

All SQLite databases share the same table schema (`new_prayer`):

```sql
CREATE TABLE new_prayer (
    PDate TEXT PRIMARY KEY,
    Imsaak TEXT,
    Sunrise TEXT,
    Noon TEXT,
    Sunset TEXT,
    Maghreb TEXT,
    Midnight TEXT
);
```

- `PDate`: Jalali date formatted as `YYYY-MM-DD` (e.g., `1404-01-02`).
- Prayer time columns: 24-hour `HH:MM` strings (e.g., `04:16`).

## Requirements

- Python 3
- Standard library: `sqlite3`, `os`, `datetime`
- Third-party packages:
  - `requests` (used by `prayer.py`, `prayer-aviny.py`, `get.py`, `get-test.py`)
  - `persiantools` (used by `oprayer.py` for `persiantools.jdatetime.JalaliDate`)

Install dependencies with:

```bash
pip install requests persiantools
```

## Usage

### 1. Look up today's prayer times (offline)

`oprayer.py` imports `from Asset import backend`, so run Python from the **parent directory** of `Asset` (the repository root):

```bash
python3 -c "from Asset import oprayer; print(oprayer.show_prayer())"
```

> **Note:** Make sure `new_prayer.db` contains an entry for today's Jalali date (`YYYY-MM-DD`); otherwise `all_prayer[0]` in `oprayer.show_prayer()` will raise an `IndexError`.

### 2. Query the database directly with `backend.py`

```python
import backend

rows = backend.read_data("new_prayer", "1404-01-02")
print(rows)
```

### 3. Fetch and populate prayer times from the Keybit API

> **Warning:** Running `prayer.py` executes its top-level loop immediately, sending requests to `https://api.keybit.ir/owghat` and inserting rows with `1404-MM-DD` keys into `new_prayer.db` (which will fail with a primary key constraint error if those dates already exist).

To target a different location or Jalali year, update the coordinates (`long`, `lat`) and year prefix (`"1404-"`) in `prayer.py` before running:

```bash
python3 prayer.py
```

### 4. Fetch current prayer times from the Aviny API

```bash
python3 -i prayer-aviny.py
```

`prayer-aviny.py` fetches live data for `city_code = "822"` on import and provides `show_all_data()`, `show_all_prayer()`, `prayer_database()`, and `find_now_prayer()`.
