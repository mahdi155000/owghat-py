# Owghat-py

A Python utility and SQLite data store for fetching, storing, and querying Islamic prayer times (*Owghat-e Shar'i*) using Jalali dates (`YYYY-MM-DD`).

## Overview

This project provides:
- **Offline prayer-time lookup**: Reads today's Jalali date from a local SQLite database (`Asset/new_prayer.db`), prints daily prayer times (`Imsaak`, `Sunrise`, `Noon`, `Sunset`, `Maghreb`, `Midnight`), and calculates the time remaining until the next upcoming prayer.
- **API fetching & database population**: Scripts for retrieving prayer times from Iranian prayer-time APIs (`api.keybit.ir` and `prayer.aviny.com`) and storing them in SQLite.
- **Experimental GUI**: A minimal Kivy application stub (`main_kivy.py`).

## Project Structure

### Root Directory

| File / Directory | Description |
| :--- | :--- |
| `__main__.py` | Repository entry point. Imports `backend` and `oprayer` from `Asset` and prints the time remaining until the next prayer (`oprayer.show_prayer()[1]`). |
| `main_kivy.py` | Work-in-progress Kivy GUI prototype (`Main(App)`) displaying a `Label` with `prayer.find_now_prayer()` *(currently requires updates to `Asset/prayer.py` and the `find_now_prayer(owghat)` call to run standalone)*. |
| `new_prayer.db` | Root SQLite database containing table `new_prayer` with 48 entries (`1404-11-15` to `1404-12-31`). Note that `Asset/backend.py` reads from `Asset/new_prayer.db` rather than this file. |
| `a.db` | Early sample SQLite database containing table `prayer` with 2 sample rows (`07-19`, `07/19`). |
| `Asset/` | Core modules, API scripts, and prayer-time SQLite databases. |

### `Asset/` Directory

| File / Directory | Description |
| :--- | :--- |
| `backend.py` | SQLite helper module for `Asset/new_prayer.db` (`create_database`, `add_time`, `drop_table`, `read_data`). Automatically ensures the `new_prayer` table exists when imported. |
| `oprayer.py` | Offline prayer-time lookup module (`show_prayer()`) that reads today's Jalali date from `Asset/new_prayer.db`, prints all prayer times, and computes the time remaining until the next prayer. |
| `prayer.py` | Populates `Asset/new_prayer.db` for Jalali year `1405` by querying `https://api.keybit.ir/owghat` (configured for coordinates `lat=36.210356`, `long=57.678625` — Sabzevar). Also includes helper functions (`show_all_prayer`, `show_prayer_time`, `find_now_prayer`). |
| `prayer-aviny.py` | Aviny WebService API client (`https://prayer.aviny.com/api/prayertimes/<city_code>`, configured with `city_code = "822"`). Fetches today's prayer times, saves them to `Asset/new_prayer.db` via `backend`, and provides `fetch_prayer_times()`, `get_cities()`, `show_all_data()`, `show_all_prayer()`, `prayer_database()`, `find_now_prayer()`, and `save_today_prayer()`. |
| `get.py` | Small script testing `https://api.keybit.ir/owghat` with `city="سبزوار"`. |
| `get-test.py` | Small script testing `https://api.keybit.ir/ayamidanid`. |
| `CrDatabase.py` | Empty placeholder file (0 bytes). |
| `new_prayer.db` | Primary SQLite database used by `Asset/backend.py`, containing table `new_prayer` with 371 entries (`1404-01-02` to `1404-12-31`). |
| `old_database/` | Archived SQLite databases for previous years: `1401/new_praytime.db` (186 rows, `1401-07-01` to `1401-12-31`) and `1402/new_prayer.db` (370 rows, `1402-01-02` to `1402-12-31`). |

## Database Schema

All `new_prayer` databases share the same table schema (`a.db` uses the same columns under table name `prayer`):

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
  - `persiantools` (used by `Asset/oprayer.py` for `persiantools.jdatetime.JalaliDate`)
  - `requests` (used by `Asset/prayer.py`, `Asset/prayer-aviny.py`, `Asset/get.py`, `Asset/get-test.py`)
  - `kivy` *(optional, used only by `main_kivy.py`)*

Install core dependencies with:

```bash
pip install persiantools requests
```

## Usage

### 1. Look up today's prayer times (offline)

Run `__main__.py` from the repository root:

```bash
python3 __main__.py
```

Or invoke `Asset.oprayer` directly:

```bash
python3 -c "from Asset import oprayer; print(oprayer.show_prayer())"
```

> **Note:** Make sure `Asset/new_prayer.db` contains an entry for today's Jalali date (`YYYY-MM-DD`); otherwise `all_prayer[0]` in `oprayer.show_prayer()` will raise an `IndexError`. The included `Asset/new_prayer.db` covers `1404-01-02` through `1404-12-31`.

### 2. Query the database directly with `Asset.backend`

```python
from Asset import backend

rows = backend.read_data("new_prayer", "1404-01-02")
print(rows)
```

### 3. Fetch and populate prayer times from the Keybit API

> **Warning:** Running `Asset/prayer.py` executes its loop immediately, sending requests to `https://api.keybit.ir/owghat` and inserting rows with `1405-MM-DD` keys into `Asset/new_prayer.db` (which will fail with a primary key constraint error if those dates already exist).

Because `Asset/prayer.py` uses `import backend`, run it from inside `Asset/`. To target a different location or Jalali year, update the coordinates (`long`, `lat`) and year prefix (`"1405-"`) in `Asset/prayer.py` before running:

```bash
cd Asset && python3 prayer.py
```

### 4. Fetch and save today's prayer times from the Aviny API

```bash
python3 Asset/prayer-aviny.py
```

`Asset/prayer-aviny.py` fetches today's prayer times for `city_code = "822"`, saves them to `Asset/new_prayer.db` if not already present, and prints the next upcoming prayer. (Note: the Aviny API only returns today's prayer times and does not accept `month`/`day` query parameters.)
