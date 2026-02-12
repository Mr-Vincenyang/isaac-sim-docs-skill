# Robot Simulation[#](#robot-simulation "Link to this heading")

The Robot Simulation section provides information on tools that you will need to move a robot. The lowest level of control is joint control. For the next level up, we separated the controllers by the robot types, for they represent the three types of controllers we provide in Isaac Sim:

* **Wheeled Robots**: use controllers that are based on universal formulas and require very few robot-specific parameters as inputs.
* **Manipulators**: use controllers that are based on complex optimization, therefore the same robot performing the same task could use many variety of controllers, each with a different optimization method. They often require the robot models in the optimization process.
* **Policy Controlled Robots**: uses controllers that are trained using reinforcement learning. They also has a much looser definition “controllers”, for they can have task and path planners embedded as well.

## Joint Level Control[#](#joint-level-control "Link to this heading")

* [Articulation Controller](./articulation_controller.md)

## Wheeled Robots[#](#wheeled-robots "Link to this heading")

* [Mobile Robot Controllers](./mobile_robot_controllers.md)

## Manipulators[#](#manipulators "Link to this heading")

* [Motion Generation](./manipulators/motion_generation_overview.md)
* [Surface Gripper Extension](./ext_isaacsim_robot_surface_gripper.md)
* [Grasp Editor](./grasp_editor.md)

## Policy Controlled Robots[#](#policy-controlled-robots "Link to this heading")

* [Reinforcement Learning Policies Examples in Isaac Sim](./ext_isaacsim_robot_policy_example.md)

### Tips and Deep Dives[#](#tips-and-deep-dives "Link to this heading")

* [Robot Simulation Tips](./robot_simulation_tips.md)
* [Useful Links](./robot_simulation_core_concepts.md)

On this page