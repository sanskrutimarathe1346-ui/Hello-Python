def stock_expert_system(price, trend, volume):
    if trend == "up" and volume == "high":
        return "BUY"
    elif trend == "down":
        return "SELL"
    else:
        return "HOLD"


print("Stock Market Expert System")

price = float(input("Enter current stock price: "))
trend = input("Enter market trend (up/down/stable): ").lower()
volume = input("Enter trading volume (high/low): ").lower()

decision = stock_expert_system(price, trend, volume)

print("Recommended Action:", decision)
