# -*- coding: utf-8 -*-
"""
Created on Wed Nov 26 11:25:19 2025

@author: John
"""

from enum import Enum
from typing import List, NamedTuple, Callable, Optional
import random
from math import sqrt
from generic_search import dfs, Node, node_to_path

class Cell(str, Enum):
    empty = " "
    blocked = "X"
    start = "S"
    goal = "G"
    Path = "*"
    
class MazeLocation(NamedTuple):
    row : int
    column : int
    
class Maze:
    def __init__(self, rows: int=10, columns: int=10, sparsness: float=0.2,
                 start: MazeLocation=MazeLocation(0,0),
                 goal: MazeLocation=MazeLocation(0,0), border: bool=True)->None:
        #intialise basic instance variables
        if border == True:
            rows = rows + 1
            columns = columns + 1
            
        def set_start(self):
            if border == True:
                start_locale: MazeLocation  = MazeLocation(start.row+1,
                                                         start.column+1)
            else:
                start_locale: MazeLocation = start
            return start_locale
        
        def set_goal(self):
            if goal.row == 0 and goal.column == 0 or start==goal:
                if border == True:
                    goal_locale: MazeLocation = MazeLocation(rows-2,
                                                             columns-2)
                else:
                    goal_locale: MazeLocation = MazeLocation(rows-1,
                                                             columns-1)
            else:
                goal_locale: MazeLocation = MazeLocation(goal.row, 
                                                         goal.column)
            
            if goal_locale.row==0 and border==True:
                goal_locale: MazeLocation = MazeLocation(goal_locale.row+1,
                                                         goal_locale.column)
                
            if goal_locale.row == rows-1 and border==True:
                goal_locale: MazeLocation = MazeLocation(goal_locale.row-1, 
                                                         goal_locale.column)
                
            if goal_locale.column==0 and border==True:
                goal_locale: MazeLocation = MazeLocation(goal_locale.row,
                                                         goal_locale.column+1)
                
            if goal_locale.column == columns-1 and border==True:
                goal_locale: MazeLocation = MazeLocation(goal_locale.row,
                                                         goal_locale.column-1)
            
            if goal_locale.row == self.start.row and goal_locale.column==self.start.column:
                goal_locale: MazeLocation = MazeLocation(rows-2, columns-2)
                
            return goal_locale
        
        

            
        #Intialising the number of rows, columns and start and goal locations
        self._rows: int = rows
        self. _columns: int = columns
        self.start: MazeLocation = set_start(self)
        self.goal: MazeLocation = set_goal(self)
        
        #populating the maze grid with empty cells
        self._grid: List[List[Cell]] = [[Cell.empty for c in range(columns)
                                         ]for r in range(rows)]
        #populate the bocked cells
        self._randomly_fill(rows, columns, sparsness)
        
        #fill the start and goal locations
        self._grid[self.start.row][self.start.column] = Cell.start
        self._grid[self.goal.row][self.goal.column] = Cell.goal
        
        #build the blocked border
        if border == True:
            for c in range(columns):
                self._grid[0][c] = Cell.blocked
                self._grid[-1][c] = Cell.blocked
            for r in range(rows):
                self._grid[r][0] = Cell.blocked
                self._grid[r][-1] = Cell.blocked
    
    
    def _randomly_fill(self, rows: int, columns: int, sparsness: float):
        for row in range(rows):
            for column in range(columns):
                if random.uniform(0,1)<sparsness:
                    self._grid[row][column] = Cell.blocked
                    
    def __str__(self) -> str:
        output: str = ""
        for row in self._grid:
            output +="".join([c.value for c in row]) +"\n"
        return output
    
    
    #maze solved condition
    def goal_test(self, m1: MazeLocation)->bool:
        return m1 == self.goal
    
    
    #function that determines if th epaths from a grid point are avliable for traversal
    def succesors(self, m1: MazeLocation)->List[MazeLocation]:
        locations:List[MazeLocation]=[]
        if m1.row + 1 < self._rows and self._grid[m1.row+1][m1.column] != Cell.blocked:
            locations.append(MazeLocation(m1.row + 1, m1.column))     
        if m1.row-1 > 0 and self._grid[m1.row-1][m1.column] != Cell.blocked:
            locations.append(MazeLocation(m1.row - 1, m1.column))
        if m1.column +1 < self._columns and self._grid[m1.row][m1.column+1] != Cell.blocked:
            locations.append(MazeLocation(m1.row, m1.column+1))
        if m1.column-1 > 0 and self._grid[m1.row][m1.column-1] != Cell.blocked:
            locations.append(MazeLocation(m1.row, m1.column-1))
        return locations 
        
    def mark(self, path: List[MazeLocation]):
        for maze_location in path:
            self._grid[maze_location.row][maze_location.column] = Cell.Path
        self._grid[self.start.row][self.start.column]=Cell.start
        self._grid[self.goal.row][self.goal.column]=Cell.goal
    
    def clear(self, path: List[MazeLocation]):
        for maze_location in  path:
            self._grid[maze_location.row][maze_location.column]=Cell.empty
        self._grid[self.start.row][self.start.column]=Cell.start
        self._grid[self.goal.row][self.goal.column]=Cell.goal

if __name__== "__main__":    
    maze: Maze=Maze(20,40)
    print(maze)
        
    solution1: Optional[Node[MazeLocation]] = dfs(maze.start, maze.goal_test, maze.succesors)
    if solution1 is None:
        print("no solutions found")
    else:
        path1: List[MazeLocation]=  node_to_path(solution1)
        maze.mark(path1)
        print(maze)
        maze.clear(path1)
    