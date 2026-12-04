import compound_interest_helper, user_interaction_helper



def get_output_string(principal, interest_rate, compounding_freq, num_years, periodic_contribution, compounded_result):


    return_string = (
                    f"For a starting principal of ${principal:,.2f} at {interest_rate}%, " 
                    f"compounding {compounding_freq} for {num_years} years, and "
                    f"contributing ${periodic_contribution:,.2f} {compounding_freq}, "
                    f"your total compounded amount is ${compounded_result:,.2f}"
                    )

    return return_string


def main():


    print('Welcome to the compound interest calc')

    user_interaction_helper.request_user_inputs()

    
    '''
   # Commenting this out, but leaving it as a reference.  This has been useful to pre-stage values when testing

    user_interaction_helper.create_prompt_dict()

    user_interaction_helper.prompt_obj_dict.get('principal').value = 100000
    user_interaction_helper.prompt_obj_dict.get('interest_rate').value = 7
    user_interaction_helper.prompt_obj_dict.get('num_years').value = 10
    user_interaction_helper.prompt_obj_dict.get('compounding_freq').value = 'weekly'
    user_interaction_helper.prompt_obj_dict.get('periodic_contribution').value = 1000

    user_interaction_helper.prompt_obj_dict.get('rate_range').value = 2

    
    '''


    compounded_result = 0



    '''
    This part below is a little messy.  Idea is --> after prompts from the json file are stored as objects, need to ensure we're feeding values of the
    right type into the calc_compound_interest_loop() function. This part could potentially be part of the create_prompt_dict() function, but for now I'm doing it here.

    Basic steps are: 

        Access the type_dict with the type property from a given object
        Use the type_dict to caste the value property of that same given object to the appropriate type.
        Assign it to a variable, since we'll be re using these values and they're painful to look at.
    '''


    principal = user_interaction_helper.type_dict[user_interaction_helper.prompt_obj_dict['principal'].type](user_interaction_helper.prompt_obj_dict['principal'].value)
    interest_rate = user_interaction_helper.type_dict[user_interaction_helper.prompt_obj_dict['interest_rate'].type](user_interaction_helper.prompt_obj_dict['interest_rate'].value)
    num_years = user_interaction_helper.type_dict[user_interaction_helper.prompt_obj_dict['num_years'].type](user_interaction_helper.prompt_obj_dict['num_years'].value)
    compounding_freq = user_interaction_helper.type_dict[user_interaction_helper.prompt_obj_dict['compounding_freq'].type](user_interaction_helper.prompt_obj_dict['compounding_freq'].value)
    periodic_contribution = user_interaction_helper.type_dict[user_interaction_helper.prompt_obj_dict['periodic_contribution'].type](user_interaction_helper.prompt_obj_dict['periodic_contribution'].value)

    compounding_freq_conversion = user_interaction_helper.prompt_obj_dict['compounding_freq'].options
    
    rate_range = user_interaction_helper.type_dict[user_interaction_helper.prompt_obj_dict['rate_range'].type](user_interaction_helper.prompt_obj_dict['rate_range'].value)

   # rate_range = 0

    if rate_range > 0:

       for calc in range(1,4):

            resulting_rate = 0

            if calc == 1:
                # Calculate with interest rate at lower bound of rate range

                resulting_rate = interest_rate - rate_range

                compounded_result = compound_interest_helper.calc_compound_interest_loop(principal, resulting_rate, num_years, compounding_freq, periodic_contribution, compounding_freq_conversion=compounding_freq_conversion)  
            elif calc == 2:
                # Calculate with interest rate *at* the target rate

                resulting_rate = interest_rate

                compounded_result = compound_interest_helper.calc_compound_interest_loop(principal, resulting_rate, num_years, compounding_freq, periodic_contribution, compounding_freq_conversion=compounding_freq_conversion)  
            elif calc == 3:
                # Calculate with interest rate at upper bound of rate range

                resulting_rate = interest_rate + rate_range

                compounded_result = compound_interest_helper.calc_compound_interest_loop(principal, resulting_rate, num_years, compounding_freq, periodic_contribution, compounding_freq_conversion=compounding_freq_conversion)  


          #  compounded_result = round(compounded_result, 2)

            result_string = get_output_string(principal, resulting_rate, compounding_freq, num_years, periodic_contribution, compounded_result)

            print(result_string)

          

    else:

        compounded_result = compound_interest_helper.calc_compound_interest_loop(principal, interest_rate, num_years, compounding_freq, periodic_contribution, compounding_freq_conversion=compounding_freq_conversion)


       # compounded_result = round(compounded_result, 2)

        result_string = get_output_string(principal, interest_rate, compounding_freq, num_years, periodic_contribution, compounded_result)

        print(result_string)



    




if __name__ == "__main__":
  main()