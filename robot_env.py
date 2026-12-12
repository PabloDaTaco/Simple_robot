import mujoco
import gymnasium as gym
import numpy as np

from gymnasium import spaces
from pathlib import Path

def RobotEnv(Gym.Env):
    def __init__(self):
        super().__init__()

        xml_path = Path(__file__).parent / "robot.xml"

        self.model = mujoco.MjModel.from_xml_path(
            str(xml_path)
        )

        self.data=mujoco.MjData(self.model)

        self.action_space = spaces.Box(
            low=1.0,
            high=1.0,
            shape=(2,),
            dtype=np.float32
        )

        self.observation_space = spaces.Box(
            low=-np.inf,
            high=np.inf,
            shape=(10,),
            dtype=np.float32
        )

        self.frame_skip = 20
        self.max_steps = 500
        self.current_step = 0