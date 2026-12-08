# Iron Rein - Chapter 2, part 1: the first running sandbox
# A 5x5 world. An agent (A) starts top-left and walks to its goal (G).
# Everything happens inside this program - it is a sealed sandbox.

GRID_SIZE = 5

# --- State: where the agent is, and where the goal is ---
agent_row = 0
agent_col = 0
goal_row = 4
goal_col = 4

# --- Draw the world as a grid so we can watch ---
def show_world(agent_row, agent_col, goal_row, goal_col):
    for r in range(GRID_SIZE):          # for each row 0,1,2,3,4
        line = ""
        for c in range(GRID_SIZE):      # for each column 0,1,2,3,4
            if r == agent_row and c == agent_col:
                line = line + " A "
            elif r == goal_row and c == goal_col:
                line = line + " G "
            else:
                line = line + " . "
        print(line)
    print()

# --- The agent's BRAIN: look at the state, choose an action ---
def decide_move(agent_row, agent_col, goal_row, goal_col):
    if agent_row < goal_row:
        return "down"
    elif agent_row > goal_row:
        return "up"
    elif agent_col < goal_col:
        return "right"
    else:
        return "left"

# --- The WORLD: apply the action, give back the new state ---
def apply_action(agent_row, agent_col, action):
    if action == "down":
        agent_row = agent_row + 1
    elif action == "up":
        agent_row = agent_row - 1
    elif action == "right":
        agent_col = agent_col + 1
    elif action == "left":
        agent_col = agent_col - 1
    return agent_row, agent_col

# --- TIME: run the loop until the agent reaches the goal ---
print("Start:")
show_world(agent_row, agent_col, goal_row, goal_col)

step = 0
while not (agent_row == goal_row and agent_col == goal_col):
    action = decide_move(agent_row, agent_col, goal_row, goal_col)
    agent_row, agent_col = apply_action(agent_row, agent_col, action)
    step = step + 1
    print("Step", step, "- moved", action)
    show_world(agent_row, agent_col, goal_row, goal_col)

print("Reached the goal in", step, "steps.")
