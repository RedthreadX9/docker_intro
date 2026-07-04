FROM ros:jazzy

# Auto-source the ROS 2 setup bash script whenever a container starts
RUN echo "source /opt/ros/jazzy/setup.bash" >> /root/.bashrc

# Default to an interactive bash shell on startup
CMD ["/bin/bash"]
