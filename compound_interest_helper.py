

def calc_compound_interest(principal, interest_rate, num_years, compounding_freq, rate_range = None, periodic_contribution = None):


    # CI = (P(1 +  (r / 100)) ** nt)
    # CI = principal(1 + (interest_rate / 100) ** (num_years * componding_freq))

    CI = principal * (1 + (interest_rate / (100 * compounding_freq))) ** (num_years * compounding_freq)

    print(CI)



def calc_compound_interest_loop(principal, interest_rate, num_years, compounding_freq, periodic_contribution = None, compounding_freq_conversion = None):

    if compounding_freq_conversion is not None:
        
        # Compounding_freq_conversion is a list of dicts / key value pairs
        # Convenient for json, but a little tricky to access.  Gotta pull out the right value
        # We'll take the key value pair and use the key (compounding freq string) to get the associated val and re assign it
        for obj in compounding_freq_conversion:
            if compounding_freq in obj:
                print(obj)
                compounding_freq = int(obj[compounding_freq])

              #  print(f'compounding_freq type -- ', type(compounding_freq))


    total_periods = compounding_freq * num_years
    interest_rate_per_period = (interest_rate / 100.00) / compounding_freq
    current_total = principal

   # print(f'interest_rate_per_period - {interest_rate_per_period}')

    for period in range(1, total_periods + 1):
        current_total += ((current_total + periodic_contribution) * (1 + interest_rate_per_period)) - current_total
        current_total = round(current_total, 10)
       # print(f'current_total in {period} - {current_total}')


    return current_total