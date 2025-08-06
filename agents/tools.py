
def calculator_tool(input_str: str):
    try:
        return str(eval(input_str))
    except:
        return "Error in calculation"
