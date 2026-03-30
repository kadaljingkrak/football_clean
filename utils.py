def assign_tier(prob, edge):
    if prob >= 0.68 and edge >= 0.10:
        return "T1"
    elif prob >= 0.62 and edge >= 0.06:
        return "T2"
    return "T3"

def bet_size(prob, odds, bankroll, tier):
    edge = prob - (1 / odds)

    if edge <= 0:
        return 0

    kelly = (edge * odds) / (odds - 1)
    stake_pct = kelly * 0.5

    if tier == "T1":
        stake_pct *= 1.5
    elif tier == "T2":
        stake_pct *= 1.0
    else:
        stake_pct *= 0.6

    stake_pct = max(0.01, min(stake_pct, 0.06))

    return bankroll * stake_pct