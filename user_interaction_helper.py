import json



prompt_obj_dict = {}

type_dict = {"float" : float, "str" : str, "int" : int, "bool" : bool}


def request_user_inputs():

    create_prompt_dict()

    print("Hi there, I'll help you calculate compound interest, but first I'll need a couple of pieces of information from you.")


    for prompt_obj in prompt_obj_dict.values():

        bad_input = True

        while bad_input:

            user_input = input(f'{prompt_obj.prompt}: ')

            bad_input, validator_result = user_input_validator(user_input, prompt_obj)

            if not bad_input:
                prompt_obj.value = validator_result


            else:
                print(f"Bad value - we need a {prompt_obj.type}. Try again.")






def create_prompt_dict():


    with open("data_inputs.json", "r") as inputs_file:

        data = json.load(inputs_file)

        for json_obj in data["prompts"]:

            prompt_obj = Prompt_Obj(json_obj["name"], json_obj["type"], json_obj["prompt"], json_obj["options"], json_obj["required"], json_obj["value"])

            prompt_obj_dict[prompt_obj.name] = prompt_obj




def user_input_validator(user_input, prompt_obj):


    bad_input = True
    validated_value = None


    if prompt_obj.name == 'compounding_freq':

        compounding_freq_option_keys = []

        # prompt_obj.options is a list of dicts. For each dict object
        for dict in prompt_obj.options:
            # find the key and add it to the list
            for key in dict.keys():
                compounding_freq_option_keys.append(key)

        # if the user input isn't in the list, its no good
        if user_input not in compounding_freq_option_keys:
            return bad_input, validated_value



    try:

        validated_value = type_dict[prompt_obj.type](user_input)

        print(f'prompt_obj.type - {prompt_obj.type} validated_value - {type(validated_value)}')

        bad_input = False

    except Exception as e:

        print(e)




    return bad_input, validated_value





class Prompt_Obj:
    def __init__(self, name, type, prompt, options, required, value):
        self.name = name
        self.type = type
        self.prompt = prompt
        self.options = options
        self.required = required
        self.value = value

