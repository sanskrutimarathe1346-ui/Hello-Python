def rule_based_decision(trend, volume):
    if trend == "up" and volume == "high":
        return "BUY"
    elif trend == "down":
        return "SELL"
    else:
        return "HOLD"
