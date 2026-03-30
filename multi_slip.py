def build_multi_slips(bets):

    bets = sorted(bets, key=lambda x: (x["Edge"], x["Prob"]), reverse=True)

    strong = [b for b in bets if b["Edge"] >= 0.08]
    medium = [b for b in bets if 0.05 <= b["Edge"] < 0.08]
    weak = [b for b in bets if 0.02 <= b["Edge"] < 0.05]

    return {
        "SAFE": strong[:2],
        "MEDIUM": (strong + medium)[:3],
        "AGGRESSIVE": (strong + medium + weak)[:5]
    }