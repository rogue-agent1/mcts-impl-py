#!/usr/bin/env python3
"""MCTS — Monte Carlo Tree Search with UCB1 selection."""
import math,random
class MCTSNode:
    def __init__(self,state,parent=None,move=None):
        self.state=state;self.parent=parent;self.move=move
        self.children=[];self.wins=0;self.visits=0;self.untried_moves=None
    def ucb1(self,c=1.414):
        if self.visits==0:return float('inf')
        return self.wins/self.visits+c*math.sqrt(math.log(self.parent.visits)/self.visits)
def mcts(root_state,get_moves,apply_move,is_terminal,get_result,iterations=1000):
    root=MCTSNode(root_state);root.untried_moves=list(get_moves(root_state))
    for _ in range(iterations):
        node=root;state=root_state
        # Selection
        while not node.untried_moves and node.children:
            node=max(node.children,key=lambda c:c.ucb1());state=apply_move(state,node.move)
        # Expansion
        if node.untried_moves:
            move=random.choice(node.untried_moves);node.untried_moves.remove(move)
            state=apply_move(state,move);child=MCTSNode(state,node,move)
            child.untried_moves=list(get_moves(state));node.children.append(child);node=child
        # Simulation
        sim_state=state
        while not is_terminal(sim_state):
            moves=get_moves(sim_state)
            if not moves:break
            sim_state=apply_move(sim_state,random.choice(moves))
        result=get_result(sim_state)
        # Backprop
        while node:node.visits+=1;node.wins+=result;node=node.parent
    return max(root.children,key=lambda c:c.visits).move if root.children else None
def main():
    print("MCTS ready (use with game interface)")
if __name__=="__main__":main()
