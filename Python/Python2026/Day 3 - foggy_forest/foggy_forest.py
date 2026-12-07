import numpy as np
import requests as req
import re


def submit_answer(answer, level):
    cookies = {"session": open("../../credentials", "r").readlines()[0]}
    response = req.post(
        url=f'https://adventofcode.com/2026/day/3/answer',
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
    data = [[x for x in i] for i in data]
    
    squares = 0
    for row_idx, row in enumerate(data):
        for col_idx, _ in enumerate(row):
            col = [i[col_idx] for i in data]
            if row[col_idx] == "#":
                right_pos = [(row_idx, i) for i, x in enumerate(row) if x == "#"][1:]
                down_pos = [(i, col_idx) for i, x in enumerate(col) if x == "#"][1:]
                diag_pos = [(i, x) for i, x in zip(range(row_idx+1, len(data)), range(col_idx+1, len(row))) if data[i][x]=="#"]
                
                # Check how many of them are squares. Distance must be equal for each element we find
                right_dist = {i - col_idx for _, i in right_pos}
                down_dist  = {i - row_idx for i, _ in down_pos}
                diag_dist  = {i - row_idx for i, _ in diag_pos}

                squares += len(right_dist & down_dist & diag_dist)
    
    return squares





#self.path_pattern.index(self.current_waypoint)


def task2(data):
    """Write the code for task 2 here"""
    # Find all coords that has "#"
    points = [(r, c) for r, row in enumerate(data) for c, x in enumerate(row) if x=="#"]
    points_set = set(points)
    
    squares = 0

    # Loop through all points instead so we don't have to find them each time
    for pos1 in range(len(points)):
        for pos2 in range(pos1+1, len(points)):
            (row1, col1) = points[pos1]
            (row2, col2) = points[pos2]
            # Get edge distances
            dist_row, dist_col = row2 - row1, col2-col1

            # Check each point in each distance and direction and see if it mathces a points
            if(row1 - dist_col, col1 + dist_row) in points_set and (row2 - dist_col, col2 + dist_row) in points_set:
                squares += 1

            # Check each point in each distance and direction and see if it mathces a points
            if(row1 + dist_col, col1 - dist_row) in points_set and (row2 + dist_col, col2 - dist_row) in points_set:
                squares += 1
        
    return squares // 4


            




def main():
    puzzle_input = Data(["puzzle_input.txt", "test_input.txt"])

    print(task1(puzzle_input.data["test_input"]))
    print(task1(puzzle_input.data['puzzle']))

    print(task2(puzzle_input.data["test_input"]))  # Set example answer here
    print(task2(puzzle_input.data['puzzle']))


main()
