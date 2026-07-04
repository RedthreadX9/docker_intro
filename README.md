
* task1/ - A basic Python script that prints system info from inside a container.
* task2/ - Two Python scripts (a sensor simulator and a logger) that share data using a Docker volume.
* task3/ - A Dockerfile for ROS 2 Jazzy that automatically sets up the environment when you open it.

---

## How to Run the Code

### Task 1: System Info Script
To build the image and run the script, run this command in your terminal:
cd task1 && docker build -t robot_info:1.0 . && docker run --rm robot_info:1.0

### Task 2: Sensor and Logger Cluster
To start both the sensor simulator and the logger at the same time with their shared volume, run:
cd task2 && docker compose up --build

(Press Ctrl + C when you want to stop them)[cite: 1]

### Task 3: ROS 2 Jazzy Environment
To build the custom ROS 2 Jazzy image that handles the setup sourcing automatically, run:
cd task3 && docker build -t ros-autosource:latest .
