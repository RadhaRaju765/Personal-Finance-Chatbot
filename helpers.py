from typing import Dict


class FinancialCalculator:
    """Helper class for financial calculations"""

    def calculate_metrics(self, profile: Dict) -> Dict:
        """Calculate key financial metrics based on user profile"""

        income = profile.get("monthly_income", 0)
        expenses = profile.get("monthly_expenses", 0)
        age = profile.get("age", 30)

        # Savings calculation
        savings = income - expenses
        savings_rate = (savings / income * 100) if income > 0 else 0

        # Emergency fund target (6 months of expenses)
        emergency_fund_target = expenses * 6
        months_to_build = (emergency_fund_target / savings) if savings > 0 else float("inf")

        # Retirement corpus projection
        retirement_age = 60
        years_to_retirement = max(0, retirement_age - age)
        monthly_investment = max(0, savings * 0.7)  # invest 70% of savings

        # Future value calculation (SIP formula with 12% annual return assumption)
        if years_to_retirement > 0 and monthly_investment > 0:
            monthly_rate = 0.12 / 12
            total_months = years_to_retirement * 12
            future_value = monthly_investment * (((1 + monthly_rate) ** total_months - 1) / monthly_rate)
        else:
            future_value = 0

        return {
            "monthly_savings": round(savings, 0),
            "savings_rate": round(savings_rate, 1),
            "emergency_fund_target": round(emergency_fund_target, 0),
            "months_to_build_ef": round(months_to_build, 1) if months_to_build != float("inf") else "∞",
            "recommended_investment": round(monthly_investment, 0),
            "retirement_corpus": round(future_value, 0),
            "years_to_retirement": years_to_retirement,
        }

    def calculate_sip_returns(self, monthly_amount: float, years: int, annual_return: float = 0.12) -> Dict:
        """Calculate SIP (Systematic Investment Plan) returns"""

        monthly_rate = annual_return / 12
        total_months = years * 12

        # Future value of SIP
        if monthly_rate > 0:
            future_value = monthly_amount * (((1 + monthly_rate) ** total_months - 1) / monthly_rate)
        else:
            future_value = monthly_amount * total_months

        total_invested = monthly_amount * total_months
        total_returns = future_value - total_invested

        return {
            "future_value": round(future_value, 0),
            "total_invested": round(total_invested, 0),
            "total_returns": round(total_returns, 0),
            "return_percentage": round((total_returns / total_invested * 100), 1) if total_invested > 0 else 0,
        }