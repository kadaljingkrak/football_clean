import numpy as np
from scipy.stats import poisson

def expected_goals(attack, defense):
    return attack * 0.6 + defense * 0.4

def compute_xg(match):
    home_attack = np.mean(match["Home_Last5"])
    away_attack = np.mean(match["Away_Last5"])

    home_def = np.mean(match["Home_Concede5"])
    away_def = np.mean(match["Away_Concede5"])

    xg_h = expected_goals(home_attack, away_def)
    xg_a = expected_goals(away_attack, home_def)

    return xg_h, xg_a

def btts_prob(xg_h, xg_a):
    from scipy.stats import poisson

    prob = 0
    for h in range(1,6):
        for a in range(1,6):
            prob += poisson.pmf(h, xg_h) * poisson.pmf(a, xg_a)
    return prob

def win_prob(xg_h, xg_a):
    home, draw, away = 0, 0, 0

    for h in range(6):
        for a in range(6):
            p = poisson.pmf(h, xg_h) * poisson.pmf(a, xg_a)
            if h > a:
                home += p
            elif h == a:
                draw += p
            else:
                away += p

    return home, draw, away

def over_prob(xg_total, line):
    prob = 0
    for g in range(6):
        if g > line:
            prob += poisson.pmf(g, xg_total)
    return prob

def edge(prob, odds):
    if odds <= 1:
        return 0
    return (prob - (1 / odds)) * 0.65

def handicap_prob(xg_h, xg_a, handicap=0):

    from scipy.stats import poisson

    prob = 0

    for h in range(6):
        for a in range(6):
            p = poisson.pmf(h, xg_h) * poisson.pmf(a, xg_a)

            if (h - a) > handicap:
                prob += p

    return prob

def line_movement_signal(open_odds, current_odds):

    if open_odds is None or current_odds is None:
        return 0

    move = (open_odds - current_odds) / open_odds

    if move > 0.05:
        return 1   # sharp money
    elif move < -0.05:
        return -1  # reverse line
    return 0

def sharp_signal(open_odds, current_odds):

    if not open_odds or not current_odds:
        return 0

    move = (open_odds - current_odds) / open_odds

    if move > 0.05:
        return 1
    elif move < -0.05:
        return -1

    return 0