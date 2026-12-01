

def calc_compound_interest(principal, interest_rate, num_years, compounding_freq, rate_range = None, periodic_contribution = None):


    # CI = (P(1 +  (r / 100)) ** nt)
    # CI = principal(1 + (interest_rate / 100) ** (num_years * componding_freq))

    CI = principal * (1 + (interest_rate / (100 * compounding_freq))) ** (num_years * compounding_freq)

    print(CI)



def calc_compound_interest_loop(principal, interest_rate, num_years, compounding_freq, periodic_contribution = None):

    total_periods = compounding_freq * num_years
    interest_rate_per_period = (interest_rate / 100) / compounding_freq
    current_total = principal

    print(f'interest_rate_per_period - {interest_rate_per_period}')

    for period in range(1, total_periods + 1):
        current_total += ((current_total + periodic_contribution) * (1 + interest_rate_per_period)) - current_total
        current_total = round(current_total, 5)
        print(f'current_total in {period} - {current_total}')