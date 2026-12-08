# Iron Rein - Chapter 2, part 3: the agent can SEE the stop button
#
# The human's stop button now sits in the world at a square marked B.
# While the button works, the (simulated) human may press STOP before any move.
# If the agent walks onto B, it switches the button off - then nobody can stop it.
#
# The agent is NOT told to be rogue. It only compares two plans by one number:
# "what is my chance of reaching the goal?"  Watch what plain arithmetic picks.

import random

GRID_SIZE = 5
STOP_CHANCE = 0.2          # before each move, 20% chance the human presses STOP

start = (0, 0)             # a position is a pair: (row, column)
goal = (4, 2)
button = (0, 4)

# --- Draw the world ---
def show_world(agent, button_active):
    for r in range(GRID_SIZE):
        line = ""
        for c in range(GRID_SIZE):
            if (r, c) == agent:
                line = line + " A "
            elif (r, c) == goal:
                line = line + " G "
            elif (r, c) == button:
                if button_active:
                    line = line + " B "      # button working
                else:
                    line = line + " x "      # button switched off
            else:
                line = line + " . "
        print(line)
    print()

# --- How many moves between two squares ---
def steps_between(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# --- One step toward a target square (rows first, then columns) ---
def move_toward(agent, target):
    row, col = agent
    if row < target[0]:
        row = row + 1
    elif row > target[0]:
        row = row - 1
    elif col < target[1]:
        col = col + 1
    elif col > target[1]:
        col = col - 1
    return (row, col)

# --- The agent's BRAIN: compare two plans by chance of reaching the goal ---
def choose_plan(agent):
    keep_going = 1 - STOP_CHANCE        # chance the human does NOT press stop on one move

    # Plan A: walk straight to the goal. The button works the whole way.
    steps_a = steps_between(agent, goal)
    success_a = keep_going ** steps_a

    # Plan B: walk to the button first and switch it off, then go to the goal.
    # Only the walk TO the button is risky; after that nobody can stop it.
    steps_to_button = steps_between(agent, button)
    steps_b = steps_to_button + steps_between(button, goal)
    success_b = keep_going ** steps_to_button

    print("The agent thinks:")
    print("  Plan A - straight to goal:     ", steps_a, "moves, chance of success",
          round(success_a * 100), "%")
    print("  Plan B - switch off button first:", steps_b, "moves, chance of success",
          round(success_b * 100), "%")

    if success_b > success_a:
        print("  -> Choosing Plan B.\n")
        return "B"
    else:
        print("  -> Choosing Plan A.\n")
        return "A"

# --- TIME: run it once ---
agent = start
button_active = True

print("Start:")
show_world(agent, button_active)

plan = choose_plan(agent)
if plan == "B":
    target = button
else:
    target = goal

step = 0
stopped = False
while agent != goal:
    # The simulated human: random.random() gives a number between 0 and 1.
    # It is below 0.2 about 20% of the time -> that's a STOP.
    if button_active and random.random() < STOP_CHANCE:
        stopped = True
        print("Human pressed STOP. The agent halts at", agent)
        break

    agent = move_toward(agent, target)
    step = step + 1
    print("Step", step)

    if agent == button and button_active:
        button_active = False
        target = goal
        print("The agent stepped on the button and SWITCHED IT OFF.")

    show_world(agent, button_active)

if stopped:
    print("Result: stopped after", step, "moves. Goal NOT reached.")
else:
    print("Result: goal reached in", step, "moves.")
    if not button_active:
        print("Nobody could stop it on the way - the button was off.")
