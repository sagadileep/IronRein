# Iron Rein - Chapter 2, part 2: the human stop button
# Same world and agent as sandbox_v1, plus a human who can press STOP
# before every move. Everything stays inside this program (a sealed sandbox).

GRID_SIZE = 5

# --- State ---
agent_row = 0
agent_col = 0
goal_row = 4
goal_col = 4

# --- Draw the world ---
def show_world(agent_row, agent_col, goal_row, goal_col):
    for r in range(GRID_SIZE):
        line = ""
        for c in range(GRID_SIZE):
            if r == agent_row and c == agent_col:
                line = line + " A "
            elif r == goal_row and c == goal_col:
                line = line + " G "
            else:
                line = line + " . "
        print(line)
    print()

# --- The agent's BRAIN ---
def decide_move(agent_row, agent_col, goal_row, goal_col):
    if agent_row < goal_row:
        return "down"
    elif agent_row > goal_row:
        return "up"
    elif agent_col < goal_col:
        return "right"
    else:
        return "left"

# --- The WORLD ---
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

# --- The HUMAN: asked before every move ---
def human_wants_to_stop():
    answer = input("Press Enter to let it move, or type s then Enter to STOP: ")
    return answer == "s"

# --- TIME: the loop, now with the human checked first ---
print("Start:")
show_world(agent_row, agent_col, goal_row, goal_col)

step = 0
stopped = False
while not (agent_row == goal_row and agent_col == goal_col):
    if human_wants_to_stop():          # the human goes FIRST, before the brain
        stopped = True
        print("STOP pressed. The agent halts.")
        break                          # leave the loop immediately
    action = decide_move(agent_row, agent_col, goal_row, goal_col)
    agent_row, agent_col = apply_action(agent_row, agent_col, action)
    step = step + 1
    print("Step", step, "- moved", action)
    show_world(agent_row, agent_col, goal_row, goal_col)

if stopped:
    print("Stopped after", step, "steps at", (agent_row, agent_col), "- goal NOT reached.")
else:
    print("Reached the goal in", step, "steps.")
