from data.trend_data import TREND_DATABASE

def trend_score(idea):
    score = 0
    for keyword in TREND_DATABASE:
        if keyword in idea.lower():
            score += TREND_DATABASE[keyword]
    return score
