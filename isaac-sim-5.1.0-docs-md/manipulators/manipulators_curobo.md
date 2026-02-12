# cuRobo and cuMotion[#](#curobo-and-cumotion "Link to this heading")

Note

There are known issues with using NvBlox examples within cuRobo. This tutorial will be updated when cuRobo is updated to resolve these issues.

Note

This cuRobo tutorial is not supported on aarch64 platforms.

## Learning Objectives[#](#learning-objectives "Link to this heading")

[cuRobo](https://curobo.org) (also on [GitHub](https://github.com/NVlabs/curobo)) is a high-performance,
GPU-accelerated robotics motion generation library for robot manipulators, developed by NVIDIA Research.
It is a standalone Python library that interfaces directly with NVIDIA Isaac Sim, simplifying both testing in simulation
and deploying on physical robots.

[NVIDIA cuMotion](https://nvidia-isaac-ros.github.io/concepts/manipulation/index.html#nvidia-cumotion),
available as a Developer Preview in Isaac 3.0, is a production motion generation package for
manipulators. The current version leverages cuRobo as its backend, providing collision-free motion planning using a
plugin for [MoveIt 2](https://moveit.picknik.ai) and a set of supporting ROS 2 packages. For an example of using
cuMotion with NVIDIA Isaac Sim using the ROS 2 bridge, see the relevant
[section](./https://nvidia-isaac-ros.github.io/concepts/manipulation/cumotion_moveit/tutorial_isaac_sim.md)
of the Isaac ROS documentation. This example is somewhat limited in Isaac 3.0 but will be expanded in a future
release.

In the remainder of this tutorial, we focus on direct integration of cuRobo into NVIDIA Isaac Sim, covering cuRobo
installation and use, with examples for collision-free inverse kinematics, motion planning, and reactive
control (MPPI).

![../_images/isaac_tutorial_advanced_cuRobo.gif](../_images/isaac_tutorial_advanced_cuRobo.gif)

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisites**

* Complete the [Adding a Manipulator Robot](../core_api_tutorials/tutorial_core_adding_manipulator.html#isaac-sim-app-tutorial-core-adding-manipulator) tutorial prior to beginning this tutorial.

## Installation[#](#installation "Link to this heading")

Follow the [cuRobo installation instructions](./https://curobo.org/get_started/1_install_instructions.md) for
installing cuRobo and required libraries. cuRobo supports NVIDIA Isaac Sim 2022.2.1 and later. Follow the
[workstation installation instructions](../installation/install_workstation.html#isaac-sim-app-install-workstation) to install NVIDIA Isaac Sim.

## Examples[#](#examples "Link to this heading")

### Using Isaac Sim with cuRobo[#](#using-isaac-sim-with-curobo "Link to this heading")

In the cuRobo documentation, refer to the
[“Using Isaac Sim” section](./https://curobo.org/get_started/2b_isaacsim_examples.md) for an overview of how cuRobo
is interfaced to Isaac Sim, along with a series of standalone examples demonstrating collision checking, motion
generation, inverse kinematics, model-predictive control, and multi-arm reaching.

### Using Isaac Sim with cuRobo and nvblox[#](#using-isaac-sim-with-curobo-and-nvblox "Link to this heading")

In the cuRobo documentation, refer to the
[“Using with Depth Camera” section](./https://curobo.org/get_started/2d_nvblox_demo.md) for examples of
obstacle-aware motion generation in NVIDIA Isaac Sim, both with pre-generated signed distance fields (SDFs)
from [nvblox](https://github.com/nvidia-isaac/nvblox) and with online mapping leveraging nvblox with a
physical RealSense depth camera.

On this page