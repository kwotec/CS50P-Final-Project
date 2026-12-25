# Capital Budgeting: Net Present Value(NPV) and Profitability Index(PI) Evaluator (SGD)
    #### Video Demo:
    #### Description:
    You may wonder if a project is worth investing in, which can be answered with this program! 
    This is a corporate finance tool written in Python,and it evaluates capital allocation decisions in Singapore dollars (S$). Applying the time value of money, the program discounts projected annual cash inflow at the firm's weighted average cost of capital (WACC) hurdle rates, and then outputs three valuation metrics:

    'NPV' states the profit left over after subtracting the starting cost, measuring dollar value added to the firm

    'PI' shows how much value you get back for every S$1 spent, which is usseful for ranking projects under capital rationing

    'Decision' decides whether to accept, reject or break even on the project, depending on the NPV rate

    Files:
    1) project.py - Runs the program in main() using three helper functions:
    - 'calculate_npv' converts future yearly cash into today's dollars and subtracts the initial outlay
    - 'calculate_profitability_index' compares today's value of future cash against initial outlay
    - 'recommend_project' returns Accept if NPV is above 0, Reject if below 0, or indifferent if equal to 0.
    2) test_project.py - checks that all three functions return the right answers and catch bad inputs using pytest.
    3) requirements.txt - not required as program only uses built-in Python features
