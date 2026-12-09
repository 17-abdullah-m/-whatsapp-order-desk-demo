"""Turn a simulated chat order into a priced draft or a stock question."""


def decide(d):
    item = d["stock"].get(d["product"])
    quantity = d["quantity"]
    if not item or quantity < 1:
        return {"reply": "Please choose an available product and a positive quantity."}
    available, price = item
    if quantity > available:
        return {"reply": f"Only {available} available. Would you like fewer units?"}
    return {"reply": "Please confirm this order.", "units": quantity, "total_pkr": quantity * price}
