import json
import scraper
from model import sharp_signal


def calculate_clv(opening, closing):
    if not closing or closing == 0:
        return 0
    return (opening - closing) / closing


def run_clv():

    with open("data/picks.json", "r") as f:
        picks = json.load(f)

    current_matches = scraper.load_matches()

    results = []

    for p in picks:

        match = next((m for m in current_matches if m["Match"] == p["Match"]), None)

        if not match:
            continue

        pick = p["Pick"]

        if pick == "HOME":
            closing = match["Odds_H"]
        elif pick == "AWAY":
            closing = match["Odds_A"]
        elif pick == "OVER":
            closing = match["Odds_Over"]
        else:
            closing = 1.90

        clv = calculate_clv(p["Opening_Odds"], closing)
        signal = sharp_signal(p["Opening_Odds"], closing)

        results.append({
            "Match": p["Match"],
            "Pick": pick,
            "Opening": p["Opening_Odds"],
            "Closing": closing,
            "CLV": clv,
            "Sharp": signal
        })

    return results