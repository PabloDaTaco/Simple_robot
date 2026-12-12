import mujoco
import mujoco.viewer
import numpy as np

model = mujoco.MjModel.from_xml_path("robot.xml")
data = mujoco.MjData(model)

mujoco.mj_resetData(model, data)
mujoco.mj_forward(model, data)

print("Servo 1:", np.rad2deg(data.joint("servo1").qpos))
print("Servo 2:", np.rad2deg(data.joint("servo2").qpos))

mujoco.viewer.launch(model, data)