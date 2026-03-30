import scraper
import model
import filters
import utils

from slip_builder import build_best_bets
from multi_slip import build_multi_slips
from bankroll import allocate_bankroll
from notifier import send_telegram
from clv import run_clv

BANKROLL = 10000
MODE = "PICK"  # change to "CLV" when needed


# ================= CLV MODE =================
if MODE == "CLV":

    results = run_clv()

    message = "📊 CLV REPORT\n\n"

    for r in results:

        status = "🔥 SHARP" if r["Sharp"] == 1 else ("⚠️ REVERSE" if r["Sharp"] == -1 else "OK")

        message += f"{r['Match']} → {r['Pick']}\n"
        message += f"{r['Opening']} → {r['Closing']}\n"
        message += f"CLV: {r['CLV']*100:.2f}% | {status}\n\n"

    print(message)
    send_telegram(message)
    exit()


# ================= PICK MODE =================
matches = scraper.load_matches()

bets = build_best_bets(matches, model, filters)

slips = build_multi_slips(bets)

alloc = allocate_bankroll(slips, BANKROLL)

message = "🔥 MULTI-SLIP REPORT\n\n"

# SAVE PICKS FOR CLV
import json
saved = []

for name, slip in slips.items():

    if not slip:
        continue

    message += f"--- {name} SLIP ---\n"

    total_odds = 1
    stake = alloc[name]

    for b in slip:

        odds = b.get("Odds", 1.90)
        total_odds *= odds

        saved.append({
            "Match": b["Match"],
            "Pick": b["Pick"],
            "Opening_Odds": odds
        })

        message += f"{b['Match']} → {b['Pick']}\n"
        message += f"Prob: {b['Prob']:.2f} | Edge: {b['Edge']:.2f}\n\n"

    message += f"🎯 Odds: {total_odds:.2f}\n"
    message += f"💵 Stake: Rp {stake:,.0f}\n"
    message += f"💰 Potential: Rp {(total_odds * stake):,.0f}\n\n"


with open("data/picks.json", "w") as f:
    json.dump(saved, f, indent=2)


print(message)
send_telegram(message)