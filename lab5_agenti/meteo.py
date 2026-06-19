import argparse
import sys

import requests

API_BASE = "https://wttr.in"


def get_weather(city: str) -> dict:
    try:
        resp = requests.get(f"{API_BASE}/{city}?format=j1", timeout=10)
    except requests.exceptions.ConnectionError:
        print("Eroare: Nu s-a putut stabili conexiunea cu serviciul meteo.")
        sys.exit(1)
    except requests.exceptions.Timeout:
        print("Eroare: Nu s-a putut stabili conexiunea cu serviciul meteo.")
        sys.exit(1)

    if resp.status_code == 500 and "location not found" in resp.text.lower():
        print("Eroare: Orașul nu a fost găsit. Verifică dacă ai scris corect.")
        sys.exit(1)

    resp.raise_for_status()
    return resp.json()


def display_current_weather(city: str, data: dict) -> None:
    current = data["current_condition"][0]
    temp = current["temp_C"]
    desc = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]
    print(f"Vremea in {city}:")
    print(f"Temperatura: {temp}°C")
    print(f"Stare: {desc}")
    print(f"Umiditate: {humidity}%")


def display_forecast(city: str, data: dict) -> None:
    print(f"Prognoza pentru {city}:")
    for day in data["weather"]:
        date = day["date"]
        avg_temp = day["avgtempC"]
        desc = day["hourly"][0]["weatherDesc"][0]["value"]
        print(f"  {date}: {avg_temp}°C, {desc}")


def main() -> None:
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Aplicatie Meteo CLI")
    parser.add_argument("oras", nargs="?", help="Numele orasului")
    parser.add_argument("--prognoza", metavar="ORAS", help="Afișeaza prognoza pe 3 zile")
    args = parser.parse_args()

    if args.prognoza:
        city = args.prognoza
        data = get_weather(city)
        display_forecast(city, data)
    elif args.oras:
        city = args.oras
        data = get_weather(city)
        display_current_weather(city, data)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
