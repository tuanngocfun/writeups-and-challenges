**Project: BubbleRob Remote Control with GUI (CoppeliaSim + Python ZMQ API)**

---

### 1. Overview

This project demonstrates how to control a simulated mobile robot (BubbleRob) in **CoppeliaSim** using Python through the **ZeroMQ Remote API**. Two different GUI controllers were developed using **PySide6**, each providing a different level of interactivity and control over the robot’s motion.

---

### 2. Objective

The main objectives of this exercise were:

* To establish communication between Python and CoppeliaSim via the ZeroMQ Remote API.
* To understand robot actuation through motor joint handles.
* To build a Python-based GUI that can start, stop, and control the robot’s movement.

---

### 3. Tools & Dependencies

**Software requirements:**

* Ubuntu 24.04 or Windows 11
* CoppeliaSim v4.1.0 Edu
* Python 3.12
* Required Python packages:

  ```bash
  pip install pyzmq cbor PySide6 coppeliasim-zmqremoteapi-client
  ```

---

### 4. Scene Setup in CoppeliaSim

1. Open the original *BubbleRob* scene in CoppeliaSim.
2. **Delete all obstacles** (cylinders) to create an open workspace for direct manual control.
3. **Disable or delete the child scripts** attached to `/bubbleRob`. This prevents autonomous movement of the robot.
4. Save the scene as `bubbleRob_GUI.ttt`.
5. Start the CoppeliaSim ZMQ Remote API server (automatically launched when CoppeliaSim starts).

---

### 5. Code Explanation

#### 5.1 `gui_1.py`

A minimal GUI with two buttons: **Start** and **Stop**.

* **Start:** Begins the simulation and moves the robot forward.
* **Stop:** Sets both motor velocities to 0.0, halting the robot without stopping the simulation.
* Uses motor handles `/bubbleRob/leftMotor` and `/bubbleRob/rightMotor` for actuation.

#### 5.2 `gui_2.py`

An enhanced GUI for more control over BubbleRob’s movement.

* Buttons: ↑ (forward), ↓ (backward), ← (left), → (right), **Spin Left**, **Spin Right**, **Start**, **Stop**.
* Each button calls a method that sets joint target velocities accordingly.
* Allows directional control and on-the-fly movement during simulation.

---

### 6. How to Run

1. Activate your Python virtual environment:

   ```bash
   source venv/bin/activate
   ```
2. Launch CoppeliaSim and open `bubbleRob_GUI.ttt`.
3. Run either of the GUI scripts:

   ```bash
   python gui_1.py
   # or
   python gui_2.py
   ```
4. The GUI will appear — you can now control BubbleRob’s motion in real time.

---

### 7. Observations

* Removing the built-in scripts ensures that the robot stays idle until user input.
* The **Stop** button now correctly halts the robot’s motion, instead of stopping the entire simulation.
* The PySide6 GUI provides smooth and intuitive real-time control.

---

### 8. Future Improvements

* Add keyboard shortcuts for control (e.g., arrow keys).
* Add sensor feedback visualization in the GUI (distance or vision sensor).
* Integrate a motion planner or obstacle avoidance layer.

---

### 9. Acknowledgment

This exercise is part of the **Motion Planning and Robotics** module, focusing on integrating simulation environments with real-time control interfaces.

---

### README.md (for GitHub)

````markdown
# BubbleRob GUI Control (CoppeliaSim + Python ZMQ API)

This project provides two GUI-based control interfaces for the BubbleRob robot in CoppeliaSim using Python’s ZMQ Remote API.

## 📦 Requirements
- CoppeliaSim v4.1.0 Edu
- Python 3.10+
- Packages:
  ```bash
  pip install pyzmq cbor PySide6 coppeliasim-zmqremoteapi-client
````

## ⚙️ Setup

1. Open CoppeliaSim and load the scene `bubbleRob_GUI.ttt`.
2. Ensure all obstacles and internal scripts in `/bubbleRob` are deleted.
3. Run:

   ```bash
   python gui_1.py   # simple start/stop GUI
   python gui_2.py   # full control GUI
   ```

## 🎮 Features

* Real-time robot control
* Forward, backward, turn, and spin actions
* Simulation start/stop buttons

## 🧠 Notes

* Stop only halts the robot’s wheels, not the entire simulation.
* Useful for learning ZMQ Remote API and PySide6 integration.

## 📚 Author

Nguyen Tuan Ngoc – Master’s Student in Information Technology Systems
Vietnamese-German University (VGU)

```
```

