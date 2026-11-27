

def calc_compound_interest(principal, interest_rate, num_years, compounding_freq):


    # CI = (P(1 +  (r / 100)) ** nt)
    # CI = principal(1 + (interest_rate / 100) ** (num_years * componding_freq))

    CI = principal * (1 + (interest_rate / (100 * compounding_freq))) ** (num_years * compounding_freq)

    print(CI)



