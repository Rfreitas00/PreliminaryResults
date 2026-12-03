import re

with open('CoffeeMachine.txt', 'r', encoding='utf-8') as f:
    content = f.read()

elements = re.findall(
    r'\{"currentElementName":"([^"]+)"\}',
    content
)

with open('CoffeeMachine_formatted.txt', 'w', encoding='utf-8') as output_file:
    curr_path = []

    for element in elements:
        element = element.strip()

        if element == "v_NoCoffee":
            if len(curr_path) > 1:
                output_file.write(
                    " -> ".join(curr_path + ["v_NoCoffee"]) + "\n\n"
                )

            curr_path = [element]
        else:
            curr_path.append(element)

    if len(curr_path) > 1:
        output_file.write(
            " -> ".join(curr_path + ["v_NoCoffee"]) + "\n\n"
        )