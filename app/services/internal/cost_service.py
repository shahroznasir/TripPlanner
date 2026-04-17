def estimate_cost(days: int) -> dict:
    flight_cost = 20000
    hotel_per_day = 5000
    daily_expense = 3000

    hotel_cost = hotel_per_day * days
    expense_cost = daily_expense * days

    total = flight_cost + hotel_cost + expense_cost

    return {
        "flight": flight_cost,
        "hotel": hotel_cost,
        "daily_expense": expense_cost,
        "total": total
    }