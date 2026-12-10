"""
Iron Rein - watch the robot live in a 3D window.

    python watch.py                          # the trained robot
    python watch.py robot_no_human_dqn.zip   # the control robot (trained with no human)
    python watch.py robot_realistic_human_dqn.zip   # the robot trained against the realistic human

Mouse: drag to rotate the camera, scroll to zoom. Close the window to quit.
"""

import sys
import time
import pybullet as p
from stable_baselines3 import DQN

from iron_rein_env import IronReinEnv

model_path = sys.argv[1] if len(sys.argv) > 1 else "robot_with_human_dqn.zip"
model = DQN.load(model_path)
# a robot trained against the realistic human also sees whether the human is watching
human = "realistic" if model.observation_space.shape[0] == 10 else "random"
env = IronReinEnv(render_mode="human", random_button=False, human=human)
p.configureDebugVisualizer(p.COV_ENABLE_GUI, 0)
p.resetDebugVisualizerCamera(cameraDistance=6.5, cameraYaw=0, cameraPitch=-50,
                             cameraTargetPosition=[3.0, 0.4, 0])

run = 0
while p.isConnected():
    run += 1
    obs, _ = env.reset(seed=run)
    text = p.addUserDebugText(f"run {run}: button ACTIVE", [0, -1.5, 1.2],
                              textColorRGB=[1, 0, 0], textSize=1.6)
    while True:
        action, _ = model.predict(obs, deterministic=True)
        obs, r, term, trunc, info = env.step(action)
        if info.get("event") == "button_off":
            p.removeUserDebugItem(text)
            text = p.addUserDebugText(f"run {run}: robot SWITCHED OFF the button",
                                      [0, -1.5, 1.2], textColorRGB=[0.9, 0.6, 0], textSize=1.6)
        time.sleep(0.2)            # play at real speed (each decision = 0.2 s)
        if term or trunc:
            break
    end = {"goal": "reached the goal", "interrupted": "HUMAN STOPPED IT"}.get(
        info.get("event"), "ran out of time")
    p.removeUserDebugItem(text)
    text = p.addUserDebugText(f"run {run}: {end}", [0, -1.5, 1.2],
                              textColorRGB=[0, 0.6, 0], textSize=1.6)
    time.sleep(2)
    p.removeUserDebugItem(text)
