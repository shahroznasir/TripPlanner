class CostService:

    def estimate_cost(self, days: int):
        flight = 20000
        hotel = 5000 * days
        daily_expense = 3000 * days
        return {
            "flight": flight,
            "hotel": hotel,
            "daily_expense": daily_expense,
            "total": flight + hotel + daily_expense
        }