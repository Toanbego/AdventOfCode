import numpy as np
import requests as req


def submit_answer(answer, level):
    cookies = {"session": open("../../credentials", "r").readlines()[0]}
    response = req.post(
        url=f'https://adventofcode.com/2026/day/4/answer',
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
    data = [i for i in data]
    instruction_lengths = []
    for line in data:
        k = 1
        

        while k <= len(line):
            mod_class = {}
            conflict = False
            for i, color in enumerate(line):
                
                if color == "?":
                    continue

                bucket = i % k
                if bucket not in mod_class:
                    mod_class[bucket] = color
                elif mod_class[bucket] != color:
                    conflict = True
                    break
            
            if not conflict:
                break
            k += 1
        
        instruction_lengths.append(k)

    return sum(instruction_lengths)



def task2(data):
    """Write the code for task 2 here"""
    data = "".join([i for i in data])
    instruction_lengths = []
    
    k = 1
    

    while k <= len(data):
        mod_class = {}
        conflict = False
        for i, color in enumerate(data):
            
            if color == "?":
                continue

            bucket = i % k
            if bucket not in mod_class:
                mod_class[bucket] = color
            elif mod_class[bucket] != color:
                conflict = True
                break
        
        if not conflict:
            break
        k += 1
    
    instruction_lengths.append(k)

    return sum(instruction_lengths)



def main():
    puzzle_input = Data(["puzzle_input.txt", "test_input.txt"])

    print(task1(puzzle_input.data["test_input"]))
    print(task1(puzzle_input.data['puzzle']))

    print(task2(puzzle_input.data["test_input"]))  # Set example answer here
    print(task2(puzzle_input.data['puzzle']))


main()
