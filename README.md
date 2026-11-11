# ME450 Embedded Systems Homework 3
Author: Tyler Moran

## Overview
This package simulates a differential drive robot that can navigate obstacles in a simulated environment.

## Instructions
1. Use `ros2 launch diff_drive ddrive_rviz.launch.xml` to visualize the robot in RViz.
2. Run `export GZ_SIM_RESOURCE_PATH="$PWD/diff_drive/models:$GZ_SIM_RESOURCE_PATH"` to configure the model paths.
3. Use `gz sim diff_drive/worlds/ddrive.world.sdf` to launch the Gazebo world.

## Progress
1. Still need to complete the launch file, ROS-Gazebo bridge, and flip controller.