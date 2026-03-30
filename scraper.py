import requests

API_KEY = "6ea48fc0d5e075752b903899787edd2a"  # 🔥 replace this

def get_odds():

    url = "https://api.the-odds-api.com/v4/sports/soccer/odds"

    params = {
        "apiKey": API_KEY,
        "regions": "eu",
        "markets": "h2h,totals"
    }

    res = requests.get(url, params=params)
    return res.json()

import random

def fake_form():
    return [random.randint(0,3) for _ in range(5)]

def load_matches():

    data = get_odds()

    matches = []

    for game in data:

        try:
            home = game["home_team"]
            away = game["away_team"]

            # 🔥 get odds
            bookmaker = game["bookmakers"][0]
            markets = bookmaker["markets"]

            h2h = next(m for m in markets if m["key"] == "h2h")
            totals = next(m for m in markets if m["key"] == "totals")

            odds = {o["name"]: o["price"] for o in h2h["outcomes"]}

            over = next(o for o in totals["outcomes"] if o["name"] == "Over")
            under = next(o for o in totals["outcomes"] if o["name"] == "Under")

            matches.append({
                "Match": f"{home} vs {away}",

                "Home_Last5": fake_form(),
                "Away_Last5": fake_form(),
                "Home_Concede5": fake_form(),
                "Away_Concede5": fake_form(),

                "Odds_H": odds.get(home),
                "Odds_D": odds.get("Draw"),
                "Odds_A": odds.get(away),

                "Line_OU": over["point"],
                "Odds_Over": over["price"],
                "Odds_Under": under["price"]
})

        except:
            continue

    return matches