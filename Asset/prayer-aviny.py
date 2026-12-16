from datetime import datetime
import requests

try:
    from Asset import backend
except ImportError:
    import backend


BASE_URL = "https://prayer.aviny.com/api"
PRAYER_KEYS = ("Imsaak", "Sunrise", "Noon", "Sunset", "Maghreb", "Midnight")

city_code = "822"
data_name = "new_prayer"


def fetch_prayer_times(code: str = city_code, timeout: int = 10) -> dict:
    """Fetch today's prayer times JSON from the Aviny WebService for a city code."""
    response = requests.get(f"{BASE_URL}/prayertimes/{code}", timeout=timeout)
    response.raise_for_status()
    return response.json()


def get_cities(timeout: int = 10) -> list:
    """Fetch the list of supported cities and their codes from the Aviny API."""
    response = requests.get(f"{BASE_URL}/city", timeout=timeout)
    response.raise_for_status()
    return response.json()


def parse_jalali_date(today_str: str) -> str:
    """Convert Aviny 'Today' string (e.g. '1405/9/24 - 7:24 PM') to 'YYYY-MM-DD'."""
    date_part = today_str.split("-")[0].strip()
    year, month, day = date_part.split("/")
    return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"


def show_all_data(data_list: dict = None) -> list:
    """Return all top-level key/value pairs from the Aviny response."""
    if data_list is None:
        data_list = fetch_prayer_times()
    return list(data_list.items())[:14]


def show_all_prayer(owghat: dict = None) -> list:
    """Return [[name, HH:MM], ...] pairs for the six daily prayer times."""
    if owghat is None:
        owghat = fetch_prayer_times()
    return [[key, str(owghat[key])[:5]] for key in PRAYER_KEYS]


def prayer_database(owghat: dict = None) -> list:
    """Return [Imsaak, Sunrise, Noon, Sunset, Maghreb, Midnight] formatted as HH:MM."""
    if owghat is None:
        owghat = fetch_prayer_times()
    return [str(owghat[key])[:5] for key in PRAYER_KEYS]


def find_now_prayer(owghat: list = None):
    """Return the next upcoming [prayer_name, HH:MM] for today, or None if none remain."""
    if owghat is None:
        owghat = show_all_prayer()
    now = datetime.now()
    for pname, ptime in owghat:
        hour, minute = int(ptime[0:2]), int(ptime[3:5])
        if now.hour < hour or (now.hour == hour and now.minute < minute):
            return [pname, ptime]
    return None


def save_today_prayer(code: str = city_code, table_name: str = data_name) -> tuple:
    """Fetch today's prayer times from Aviny and store them in SQLite if not already saved."""
    data = fetch_prayer_times(code=code)
    pdate = parse_jalali_date(data["Today"])
    times = tuple(prayer_database(data))

    existing = backend.read_data(table_name, pdate)
    if existing:
        print(f"{pdate} already exists in '{table_name}': {existing[0]}", flush=True)
        return pdate, times, False

    backend.add_time(table_name, pdate, times)
    print(f"Saved {pdate} ({data.get('CityName', code)}): {times}", flush=True)
    return pdate, times, True


if __name__ == "__main__":
    print(f"Fetching today's prayer times from Aviny for city_code={city_code}...", flush=True)
    try:
        pdate, times, inserted = save_today_prayer(city_code, data_name)
        next_prayer = find_now_prayer(list(zip(PRAYER_KEYS, times)))
        print(f"Date: {pdate} | Next prayer: {next_prayer}", flush=True)
    except (requests.RequestException, KeyError, ValueError) as exc:
        print(f"Error fetching Aviny prayer times: {exc}", flush=True)
