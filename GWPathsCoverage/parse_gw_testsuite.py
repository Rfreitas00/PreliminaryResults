input_file = open('Testinium.txt', 'r', encoding='utf-8')
output_file = open('CoffeeMachine_formatted.txt', 'w', encoding='utf-8')

lines = input_file.readlines()
line_counter = 0

curr_path = []

for line in lines:
    line_counter += 1
    line = line.replace('{"currentElementName":"', "")
    line = line.replace('"}', "")

    element = line.strip()

    if element == "v_NoCoffee":
        curr_path.append(element)
        if len(curr_path) > 1:
            formatted_path = " -> ".join(curr_path)
            output_file.write(formatted_path + "\n\n")
        curr_path = [element]
    else:
        curr_path.append(element)

input_file.close()
output_file.close()


