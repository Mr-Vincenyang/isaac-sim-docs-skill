# Robot Simulation Tips[#](#robot-simulation-tips "Link to this heading")

How do I speed up the simulation?

You can speed up the simulation by reducing the number of objects in the scene, reducing the complexity of the objects in the scene, or reducing the number of simulation steps. For more information, see [Isaac Sim Performance Optimization Handbook](../reference_material/sim_performance_optimization_handbook.html#isaac-sim-performance-optimization-handbook) for more details.

My wheels are sliding or slipping on the ground.

You can try to add and adjust friction parameters to both the wheels and the ground. See [Adding Contact and Friction Parameters](../robot_setup_tutorials/tutorial_intro_assemble_robot.html#isaacsim-gui-add-physics-material) for instructions.

My gripper are not picking up the object.

* You can increase the friction parameters on both the fingers and object. See [Adding Contact and Friction Parameters](../robot_setup_tutorials/tutorial_intro_assemble_robot.html#isaacsim-gui-add-physics-material) for instructions.
* Use the Physics Authoring Toolbar (Tools > Physics Toolbar), especially the [Mass Distribution Tool](https://docs.omniverse.nvidia.com/kit/docs/omni_physics/latest/extensions/ux/source/omni.physx.supportui/docs/dev_guide/authoring_tools.html#mass-distribution-manipulator) to make sure the weight of the object and weight of the arms are reasonable.
* Increase the stiffness of your joints at the gripper.