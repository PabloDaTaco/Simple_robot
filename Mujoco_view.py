import mujoco
import mujoco.viewer
import time

model = mujoco.MjModel.from_xml_path("robot.xml")
data = mujoco.MjData(model)

with mujoco.viewer.launch_passive(model, data) as viewer:

    counter = 0

    while viewer.is_running():

        mujoco.mj_step(model, data)

        if counter % 100 == 0:

            accel = data.sensor("accelerometer").data
            gyro = data.sensor("gyroscope").data
            orientation = data.sensor("orientation").data

            servo1 = data.sensor("servo1_pos").data
            servo2 = data.sensor("servo2_pos").data

            print("Accelerometer:", accel)
            print("Gyroscope:", gyro)
            print("Orientation:", orientation)
            print("Servo 1:", servo1)
            print("Servo 2:", servo2)
            print("--------------------------")

        counter += 1

        viewer.sync()
        time.sleep(model.opt.timestep)