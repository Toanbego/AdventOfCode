import numpy as np
import requests as req


def submit_answer(answer, level):
    cookies = {"session": open("../../credentials", "r").readlines()[0]}
    response = req.post(
        url=f'https://adventofcode.com/2026/day/1/answer',
        cookies=cookies,
        data={"level": {level}, "answer": {answer}},
    )
    if "That's not the right answer" in response.text:
        print(f"{answer} is not correct level {level}")
    else:
        print(f"{answer} is the correct answer for level {level}")


class Data:

    def __init__(self, inputs):
        """Reads puzzle input"""
        self.data = {"test_input": self.parse_data(inputs[1]), f"puzzle": self.parse_data(inputs[0])}

    def parse_data(self, path):
        """This parses data"""
        file = open(path, "r")
        return [line.strip() for line in file.readlines()]
    


def task1(data):
    """Write the code for task 1 here"""
    inventory_list = [int(i) for i in data]
    inventory_dict = {}

    for i in inventory_list:
        if i not in inventory_dict.keys():
            inventory_dict[i] = 1
        else:
            inventory_dict[i] += 1

    # Finn kun tall
    numbers_only = []
    for i in inventory_dict:
        numbers_only.append(inventory_dict[i])
    
    # Sort så jeg kun får de 3 høyeste
    sorted_list = sorted(numbers_only)[-3:]

    # Ok, hvor er det i dict
    numbers_to_multiplicate = []
    for i in inventory_dict:
        if inventory_dict[i] in sorted_list:
            numbers_to_multiplicate.append(i) 

    return numbers_to_multiplicate[0] * numbers_to_multiplicate[1] * numbers_to_multiplicate[2]
    




def task2(data):
    """Write the code for task 2 here"""
    
    inventory_list = [int(i) for i in data]
    inventory_dict = {}

    for i in inventory_list:
        if i not in inventory_dict.keys():
            inventory_dict[i] = 1
        else:
            inventory_dict[i] += 1

    # Finn kun tall
    numbers_only = []
    for i in inventory_dict:
        numbers_only.append(inventory_dict[i])
    
    # Sort så jeg kun får de 3 høyeste
    sorted_list = sorted(numbers_only)[:3]

    # Ok, hvor er det i dict
    numbers_to_multiplicate = []
    for i in inventory_dict:
        if inventory_dict[i] in sorted_list:
            numbers_to_multiplicate.append(i) 

    return numbers_to_multiplicate[0] * numbers_to_multiplicate[1] * numbers_to_multiplicate[2]




def main():
    puzzle_input = Data(["puzzle_input.txt", "test_input.txt"])

    print(task1(puzzle_input.data["test_input"]))
    print(task1(puzzle_input.data['puzzle']))

    print(task2(puzzle_input.data["test_input"]))  # Set example answer here
    print(task2(puzzle_input.data['puzzle']))


main()


