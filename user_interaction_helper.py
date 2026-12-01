import json


prompt_obj_list = []

prompt_obj_dict = {}


def request_user_inputs():

    create_prompt_list()

    print("Hi there, I'll help you calculate compound interest, but first I'll need a couple of pieces of information from you.")


    for prompt_obj in prompt_obj_dict.values:

        bad_input = True

        while bad_input:

            user_input = input(f'{prompt_obj.prompt}: ')

            bad_input = user_input_validator(user_input, prompt_obj)

            if not bad_input:
                prompt_obj.value = user_input
            else:
                print(f"Bad value - we need a {prompt_obj.type}. Try again.")






def create_prompt_list():


    with open("data_inputs.json", "r") as inputs_file:

        data = json.load(inputs_file)

        for json_obj in data["prompts"]:

            prompt_obj = Prompt_Obj(json_obj["name"], json_obj["type"], json_obj["prompt"], json_obj["options"], json_obj["required"], json_obj["value"])

         #   prompt_obj_list.append(prompt_obj)

            prompt_obj_dict[prompt_obj.name] = prompt_obj




def user_input_validator(user_input, prompt_obj):

    type_dict = {"float" : float, "str" : str, "int" : int, "bool" : bool}


    bad_input = True


    if isinstance(type_dict[prompt_obj.type](user_input), type_dict[prompt_obj.type]):
        bad_input = False


    return bad_input





class Prompt_Obj:
    def __init__(self, name, type, prompt, options, required, value):
        self.name = name
        self.type = type
        self.prompt = prompt
        self.options = options
        self.required = required
        self.value = value

