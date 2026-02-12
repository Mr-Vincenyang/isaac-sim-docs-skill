# Reinforcement Learning Policies Examples in Isaac Sim[#](#reinforcement-learning-policies-examples-in-isaac-sim "Link to this heading")

## About[#](#about "Link to this heading")

The isaac\_sim\_policy\_example Extension is a framework and has a set of helper functions to deploy Isaac Lab Reinforcement Learning Policies in Isaac Sim.
For details for training and building the policy in Isaac Sim, visit [deploying policy in Isaac Sim](../isaac_lab_tutorials/tutorial_policy_deployment.html#isaac-sim-app-tutorial-policy-deployment).

This Extension is enabled by default. If it is ever disabled, it can be re-enabled from the [Extension Manager](https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_extension-manager.html "(in Omniverse Extensions)") by searching for `isaacsim.robot.policy.example`.
To run examples below activate **Windows** > **Examples** > **Robotics Examples** which will open the `Robotics Examples` tab.

### Unitree H1 Humanoid Example[#](#unitree-h1-humanoid-example "Link to this heading")

1. The Unitree H1 humanoid example can be accessed by creating a empty stage.
2. Open the example menu using **Robotics Examples** > **POLICY** > **Humanoid**.
3. Press **LOAD** to open the scene.

This example uses the H1 Flat Terrain Policy trained in Isaac Lab to control the humanoid’s locomotion.

[![../_images/tutorial_lab_h1_walk_demo.gif](../_images/tutorial_lab_h1_walk_demo.gif)](../_images/tutorial_lab_h1_walk_demo.gif)

Controls:

* Forward: UP ARROW / NUM 8
* Turn Left: LEFT ARROW / NUM 4
* Turn Right: RIGHT ARROW / NUM 6

### Boston Dynamics Spot Quadruped Example[#](#boston-dynamics-spot-quadruped-example "Link to this heading")

1. The Boston Dynamics Spot quadruped example can be accessed by creating a empty stage.
2. Open the example menu using **Robotics Examples** > **POLICY** > **Quadruped**.
3. Press **LOAD** to open the scene.

This example uses the Spot Flat Terrain Policy trained in Isaac Lab to control the quadruped’s locomotion.

[![../_images/tutorial_lab_spot_walk_demo.gif](../_images/tutorial_lab_spot_walk_demo.gif)](../_images/tutorial_lab_spot_walk_demo.gif)

Controls:

* Forward: UP ARROW / NUM 8
* Backward: BACK ARROW / NUM 2
* Move Left: LEFT ARROW / NUM 4
* Move Right: RIGHT ARROW / NUM 6
* Turn Left: N / NUM 7
* Turn Right: M / NUM 9

### Franka Panda Open Drawer Example[#](#franka-panda-open-drawer-example "Link to this heading")

1. The Franka Panda Open Drawer example can be accessed by creating a empty stage.
2. Open the example menu using **Robotics Examples** > **POLICY** > **Franka**.
3. Press **LOAD** to open the scene.

This example uses the Franka Open Drawer Policy trained in Isaac Lab to control the robot’s arm.
The robot will open the drawer, hold it open until the would reset.

[![../_images/isim_5.0_full_ref_viewport_franka_open_drawer.webp](../_images/isim_5.0_full_ref_viewport_franka_open_drawer.webp)](../_images/isim_5.0_full_ref_viewport_franka_open_drawer.webp)

## Policies Files[#](#policies-files "Link to this heading")

The policies used in the examples are trained in Isaac Lab and are available here:

|  |  |  |
| --- | --- | --- |
| Name | Policy | Parameters |
| H1 Flat Terrain Policy | [H1 Flat Terrain Policy](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/H1_Policies/h1_policy.pt) | [H1 Flat Terrain Policy Environment Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/H1_Policies/h1_env.yaml)  [H1 Flat Terrain Policy Network Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/H1_Policies/agent.yaml) |
| Spot Flat Terrain Policy | [Spot Flat Terrain Policy](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Spot_Policies/spot_policy.pt) | [Spot Flat Terrain Policy Environment Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Spot_Policies/spot_env.yaml)  [Spot Flat Terrain Policy Network Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Spot_Policies/agent.yaml) |
| ANYmal C Flat Terrain Policy | [ANYmal C Flat Terrain Policy](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Anymal_Policies/anymal_policy.pt)  [Anymal C Motor Policy](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Anymal_Policies/sea_net_jit2.pt) | [ANYmal C Flat Terrain Policy Environment Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Anymal_Policies/anymal_env.yaml)  [ANYmal C Flat Terrain Policy Network Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Anymal_Policies/agent.yaml) |
| Franka Panda Open Drawer Policy | [Franka Panda Open Drawer Policy](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Franka_Policies/Open_Drawer_Policy/policy.pt) | [Franka Panda Open Drawer Policy Environment Parameters](https://omniverse-content-staging.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Samples/Policies/Franka_Policies/Open_Drawer_Policy/env.yaml) |

Note

The policies can also be downloaded directly from the Content Browser by right clicking the policy and selecting `Download`.

## API Documentation[#](#api-documentation "Link to this heading")

See the [API documentation](./py/source/extensions/isaacsim.robot.policy.examples/docs/index.md) for complete usage information.

## Standalone Examples[#](#standalone-examples "Link to this heading")

**h1\_standalone.py**

* This standalone example demonstrates a Unitree H1 controlled by a flat terrain policy, following a set of predetermined command sequences. It may be run via the following command:

  > ```
  > ./python.sh standalone_examples/api/isaacsim.robot.policy.examples/h1_standalone.py --num-robots <number of robot> --env-url </path/to/environment>
  > ```
  >
  > For example, this will spawn 5 robots on the flat grid scene below:
  >
  > ```
  > ./python.sh standalone_examples/api/isaacsim.robot.policy.examples/h1_standalone.py --num-robots 5 --env-url /Isaac/Environments/Grid/default_environment.usd
  > ```
  >
  > [![../_images/isim_4.5_full_ref_viewport_humanoid_standalone.webp](../_images/isim_4.5_full_ref_viewport_humanoid_standalone.webp)](../_images/isim_4.5_full_ref_viewport_humanoid_standalone.webp)

**spot\_standalone.py**

* This standalone example demonstrates a Boston Dynamics Spot controlled by a flat terrain policy, following a set of predetermined command sequences. It may be run via the following command:

  > ```
  > ./python.sh standalone_examples/api/isaacsim.robot.policy.examples/spot_standalone.py
  > ```
  >
  > [![../_images/isim_4.5_full_ref_viewport_spot_standalone.webp](../_images/isim_4.5_full_ref_viewport_spot_standalone.webp)](../_images/isim_4.5_full_ref_viewport_spot_standalone.webp)

**anymal\_standalone.py**

* This standalone example demonstrates an ANYmal C robot that is controlled by a neural network policy. The rough terrain policy was trained in Isaac Lab and takes as input the state of the robot, the commanded base velocity, and the surrounding terrain and outputs joint position targets. The example may be run via the following command:

  > ```
  > ./python.sh standalone_examples/api/isaacsim.robot.policy.examples/anymal_standalone.py
  > ```
  >
  > [![../_images/isim_4.5_full_ref_viewport_anymal_standalone.webp](../_images/isim_4.5_full_ref_viewport_anymal_standalone.webp)](../_images/isim_4.5_full_ref_viewport_anymal_standalone.webp)

Controls:

* Forward: UP ARROW / NUM 8
* Backward: BACK ARROW / NUM 2
* Move Left: LEFT ARROW / NUM 4
* Move Right: RIGHT ARROW / NUM 6
* Turn Left: N / NUM 7
* Turn Right: M / NUM 9

On this page