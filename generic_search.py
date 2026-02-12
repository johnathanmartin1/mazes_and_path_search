# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 10:58:46 2025

@author: John
"""

from __future__ import annotations
from typing import TypeVar, Iterable, Sequence, Generic, List, Callable, Set, Deque, Dict, Any, Optional
#from typing_extension import Protocol
from heapq import heappush, heappop
T=TypeVar('T')


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._container: List[T]=[]
        
    @property
    def empty(self) -> bool:
        return not self._container
    
    def push(self, item:T) -> None:
        self._container.append(item)
    
    def pop(self) -> T:
        return self._container.pop()
    
    def __repr__(self) -> str:
        return repr(self._container)
    
class Node(Generic[T]):
    def __init__(self, state:T, parent : Optional[Node], cost: float=0.0
                 , heuristic: float=0.0) -> None:
        self.state: T = state
        self.parent: Optional[Node]=parent
        self.cost: float= cost
        self.heuristic: float = heuristic
        
    def __lt__(self, other:Node) -> bool:
        return (self.cost + self.heuristic) < (other.cost+other.heuristic)

def dfs(initial:T, goal_test: Callable[[T],bool], succesors: Callable[[T], List[T]]) -> Optional[Node[T]]:
        #frontier is where we have yet to go
        frontier: Stack[Node[T]]= Stack()
        frontier.push(Node(initial, None))
        # explored is where we have been
        explored: Set[T] = {initial}
        
        #keep going while there is more to explore
        while not frontier.empty:
            current_node: Node[T] = frontier.pop()
            current_state: T =current_node.state
            if goal_test(current_state):
                return current_node
            for child in succesors(current_state):
                if child in explored:
                    continue
                explored.add(child)
                frontier.push(Node(child, current_node))
        return None
    
def node_to_path(node: Node[T]) -> List[T]:
    path: List[T] = [node.state]
    #work from end to satrt
    while node.parent is not None:
        node = node.parent
        path.append(node.state)
    path.reverse()
    return path