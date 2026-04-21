def estimate_cost(days: int):
    flight = 20000
    hotel = 5000 * days
    expense = 3000 * days
    total = flight + hotel + expense
    return {
        "flight": flight,
        "hotel": hotel,
        "daily_expense": expense,
        "total": total
    }