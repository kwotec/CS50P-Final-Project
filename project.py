#Finance related > Loan and Debt Service Analyser / HYSA Interest /
# Net Present Value, Profability Index Evaluation


def main():
    print("Capital Budgeting: Net Present Value(NPV) and Profitabilty Index(PI) Evaluator (SGD)")

    try:
        initial_cost= float(input("Initial investment outlay (S$):").strip())
        discount_rate= float(input("Discount rate / WACC (%):").strip())
        raw_flows= input("Future annual cash flows separated by commas (S$):").strip()
        cash_flows= [float(item.strip()) for item in raw_flows.split(",") if item.strip()]

        npv = calculate_npv(initial_cost, discount_rate, cash_flows)
        pi = calculate_profitability_index(npv, initial_cost)
        decision = recommend_project(npv)
    except ValueError as err:
        raise SystemExit(f"Input error: {err}")

    print(f"\nNet Present Value (NPV): S${npv:,.2f}")
    print(f"Profitability Index:    {pi:.2f}x")
    print(f"Decision: {decision}")



def calculate_npv(initial_cost, discount_rate, cash_flows):
    if initial_cost <= 0 or discount_rate <= -100 or not cash_flows:
        raise ValueError("Cost must be positive, rate > -100%, and cash flows non-empty.")
    r = discount_rate / 100
    pv_inflows = sum(cf / ((1 + r) ** year) for year, cf in enumerate(cash_flows, start=1))
    return round(pv_inflows - initial_cost, 2)





def calculate_profitability_index(npv, initial_cost):
    if initial_cost <= 0:
        raise ValueError("Initial cost is positive.")
    return round((npv + initial_cost) / initial_cost, 2)



def recommend_project(npv):
    if npv > 0:
        return "Accept (creates value)"
    if npv < 0 :
        return "Reject (destroys value)"
    return "Indifferent (breaks even)"


if __name__ == "__main__":
    main()
