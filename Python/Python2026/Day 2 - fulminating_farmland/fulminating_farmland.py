import numpy as np
import requests as req


def submit_answer(answer, level):
    cookies = {"session": open("../../credentials", "r").readlines()[0]}
    response = req.post(
        url=f'https://adventofcode.com/2026/day/2/answer',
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
    
class Robot:
    def __init__(self, program):
        """Reads puzzle input"""
        self.path_pattern = ["r","o","y","g","b","v"]
        self.program = [i for i in program]
        self.cur_pos = 0
        self.program_progress = 0
        self.distance_travelled = 0
        self.next_waypoint = 0
        self.current_waypoint = "r"
        


    
    def update_pos(self):
        self.current_waypoint = self.program[self.program_progress]
        self.program_progress +=1

    def find_next_waypoint(self):
        self.current_waypoint = self.path_pattern.index(self.current_waypoint)
        self.next_waypoint = self.path_pattern.index(self.program[self.program_progress])

    def traverse_distance(self):
        # Check if it loops a whole round
        if self.current_waypoint == self.next_waypoint:
            self.distance_travelled += 6

        # Check if i it is forward in list
        elif self.program[self.program_progress] in self.path_pattern[self.current_waypoint:] and self.current_waypoint!=self.next_waypoint:
            self.distance_travelled += abs(self.next_waypoint - self.current_waypoint)

        # Pattern is behind current post
        else:
            self.distance_travelled += len(self.path_pattern[self.current_waypoint:] + self.path_pattern[:self.next_waypoint])

        
    def find_furthes_waypoint(self):
        for i in self.path_pattern:
            pass



        

def task1(data):
    """Write the code for task 1 here"""
    robot = Robot(program=data[0])
    path_pattern = ["r","o","y","g","b","v"]
    
    

    for i in robot.program:
        robot.find_next_waypoint()

        robot.traverse_distance()
        
        robot.update_pos()

    return robot.distance_travelled

        

        

def task2(data):
    """Write the code for task 2 here"""
    program = [i for i in data[0]]
    robot = Robot(program=program)

    


    distance = 0
    new_arrangement = {}
    for i in program:
        if i not in new_arrangement.keys():
            new_arrangement[i] = 1
        else:
            new_arrangement[i] += 1
    
    for idx, i in enumerate(new_arrangement):
        if idx == 0:
            distance += new_arrangement[i] * 6
        else:
            distance += ((new_arrangement[i]-1) * 6) + 5

    return distance


    


def main():
    puzzle_input = Data(["puzzle_input.txt", "test_input.txt"])

    print(task1(puzzle_input.data["test_input"]))
    print(task1(puzzle_input.data['puzzle']))

    print(task2(puzzle_input.data["test_input"]))  # Set example answer here
    #print(task2(puzzle_input.data['puzzle']))


main()
