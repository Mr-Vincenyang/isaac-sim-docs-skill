# Tutorial 7: Configure a Manipulator[#](#tutorial-7-configure-a-manipulator "Link to this heading")

## Learning Objectives[#](#learning-objectives "Link to this heading")

This is the second manipulator tutorial in a series of four tutorials. This tutorial shows how to configure physics, joint effort limits, and gains for the UR10e robot from Universal Robots and the 2F-140 gripper from Robotiq.

*30 Minutes Tutorial*

## Prerequisites[#](#prerequisites "Link to this heading")

* Review [Tutorial 6: Setup a Manipulator](./tutorial_import_assemble_manipulator.md) tutorial prior to beginning this tutorial. The steps here continue from the asset built in the previous tutorial.

Note

If you have not completed the previous tutorial, you can find the prebuilt asset in the content browser at `Isaac Sim/Samples/Rigging/Manipulator/Import_Manipulator/ur10e/ur/ur_gripper.usd`.

## Adjust the Articulation for Manipulation Tasks[#](#adjust-the-articulation-for-manipulation-tasks "Link to this heading")

Adjust the articulation for the UR10e robot to make it more stable and accurate for manipulation tasks. Open the physics layer for the UR10e robot.
The physics layer is located in the `configuration` folder with subfix `_physics`.

1. In the Stage panel, select the **ur/root\_joint** prim.
2. In the Property Editor at the bottom right, scroll down to the **Physics/Articulation** section.
3. Select **Articulation Enabled**.
4. Increase the **Solver Position Iterations Count** to `64`.
5. Increase the **Solver Velocity Iterations Count** to `4`.

   Note

   The **Solver Position Iterations Count** and **Solver Velocity Iterations Count** are used to control the accuracy of the simulation.

   For a complex robot with many degrees of freedoms and mimic joints, increasing these values will make the simulation more accurate at the cost of performance.
   See [articulation documentation](https://nvidia-omniverse.github.io/PhysX/physx/5.6.0/docs/Articulations.html#articulation-drive-stability) for more information.
6. Decrease **Sleep Threshold** to `0.00005`, this lowers the threshold for the robot to go to sleep when it is not moving. see [rigid body dynamics documentation](https://nvidia-omniverse.github.io/PhysX/physx/5.6.0/docs/RigidBodyDynamics.html#sleeping) for more information.
7. Decrease the **Stabilization Threshold** to `0.00001`, this lowers the threshold for the robot to start stabilizing itself when it is not moving. see [articulation documentation](https://nvidia-omniverse.github.io/PhysX/physx/5.6.0/docs/Articulations.html#articulation-drive-stability) for more information.
8. **Ctrl + S** to save the changes.

   [![../_images/isim_5.0_full_tut_gui_articulation_properties.png](../_images/isim_5.0_full_tut_gui_articulation_properties.png)](../_images/isim_5.0_full_tut_gui_articulation_properties.png)

Note

See [PhysX Best Practice Guide](https://nvidia-omniverse.github.io/PhysX/physx/5.6.0/docs/BestPractices.html#jointed-objects-are-unstable) for tuning the articulation for manipulation tasks.

## Add Physics Materials[#](#add-physics-materials "Link to this heading")

Add physics materials to the robot gripper to make it more realistic and stable for manipulation tasks.

1. Open the physics layer from the 2F-140 gripper asset from the last tutorial. It is located in the `configuration` folder with suffix `_physics`.

   Note

   If you have not completed the previous tutorial, you can find the prebuilt asset in the content browser at `Isaac Sim/Samples/Rigging/Manipulator/import_manipulator/ robotiq_2f_140/configuration/robotiq_2f_140_physics.usd`.
2. Right click on the **robotiq\_arg2f\_140\_model** prim and select **Create** > **Physics** > **Physics Material**, select **Rigid Body Material**. This will add a physics material attribute to the gripper.
3. Drag the physics material to the **robotiq\_arg2f\_140\_model/Looks** folder.
4. In the properties panel, scroll down to the **Physics/Rigid Body Material** section and set the **static friction** to **1.0** and **dynamic friction** to **1.0**. For your robot, match the friction values to the robot’s surface friction coefficients.
5. Apply the physics material to the gripper finger tip.
   - Select the `colliders/left_inner_finger/mesh_1/box` and in the properties panel, scroll down to the **Physics/Physics material on selected Material** section.
   - Select the **Physics Material** you just created at `/World/robotiq_arg2f_140_model/Looks/finger`.
6. Repeat the same process for the `colliders/right_inner_finger/mesh_1/box` prim.

Note

See [Adding Props](../core_api_tutorials/tutorial_core_adding_props.html#isaac-sim-app-tutorial-core-adding-props) for more information on how to add physics materials to the robot.

## Configure Joint Effort Limits[#](#configure-joint-effort-limits "Link to this heading")

In the physics layer of the robotiq\_arg2f\_140\_model asset from the previous step, let’s configure the joint effort limits for the gripper.

1. In the **Stage** panel, select the `robotiq_arg2f_140_model/joints/finger_joint` prim. This is the joint that controls the gripper fingers, all other gripper joints are `Mimic` joints.
2. In the **Property Editor** at the bottom right, scroll down to the `Drive/Angular/Max Force` section.
3. Set the **Max Force** to `200`. This is the maximum force that can be applied to the gripper fingers. For your robot, match the max force to the robot’s joint torque limits.
4. **Ctrl + S** to save the changes.

Note

When the max force is very high, you might need to increase the physics step frequency (`Time Step per Second`) to avoid penetration and instabilities.

## Inspect the Robot Articulation[#](#inspect-the-robot-articulation "Link to this heading")

Let’s inspect the robot articulation to verify the joint effort limits are applied correctly. Open the top level `ur` asset that you built in the previous tutorial.
This asset references the physics layers that you modified, so all the changes you made to the physics layer will be reflected in this asset.

Note

You can find the prebuilt asset in the content browser at `Isaac Sim/Samples/Rigging/Manipulator/configure_manipulator/ur10e/ur/ur_gripper.usd`.

1. Open the **Physics Inspector** through **Tools** > **Physics** > **Physics Inspector**.
2. Select the UR articulation in the stage, click on the circular arrow icon to refresh the articulation.
3. Try changing the target position with the blue slider and verify that the DOF position reaches the target specified.

   [![../_images/isim_5.0_full_tut_gui_physics_inspector.png](../_images/isim_5.0_full_tut_gui_physics_inspector.png)](../_images/isim_5.0_full_tut_gui_physics_inspector.png)
4. Close the **Physics Inspector** window/panel (discarding any changes authored by this tool, if prompted).

   Warning

   Since the Physics Inspector partially initializes `omni.physx`, it is expected for general simulations to not behave properly when the tool is opened.

## Tune Gains Using the Gain Tuner[#](#tune-gains-using-the-gain-tuner "Link to this heading")

Use the [Gain Tuner Extension](../robot_setup/ext_isaacsim_robot_setup_gain_tuner.html#isaac-gain-tuner) to verify the gains for the UR robot and the gripper fingers.
To critically damp the robot gains, set the `Nat. Freq.` to `0.5` and the `Damping Ratio` to `1.0`.

1. Go to **Tools** > **Robotics** > **Asset Editors** > **Gain Tuner**.
2. On the **Gain Tuner** window, on the **Select Robot** dropdown, select the **ur** articulation in the stage.
3. In the **Tune Gains** panel, you can adjust the gains for the robot and the gripper fingers joints. Test it with the **Test Gains Settings** panel.

Hint

We recommend determining the gains for a small group of joints first, if it is difficult to tune the gains for the whole robot. Below are some tips for tuning the gains:

* If the resulting plot shows the robot is undershooting the target position, you can increase the `Nat. Freq.` slightly.
* If the resulting plot shows the robot is overshooting the target position, you can decrease the `Nat. Freq.` slightly and increase the `Damping Ratio`.
* Disabling gravity can help you see the gains more clearly.
* Only gain test the joints that are expected to be moving together, the gain test order can be selected by the **Sequence** dropdown.
* Reduce the maximum speed of a joint that you are tuning, if it is not expected to be commanded to move that fast in practice. The default values in the Gains Test are the maximum velocity written into the USD.

[![../_images/isim_5.0_full_tut_gui_gain_tuner_ur10e.png](../_images/isim_5.0_full_tut_gui_gain_tuner_ur10e.png)](../_images/isim_5.0_full_tut_gui_gain_tuner_ur10e.png)

Note

See [Gain Tuner Extension](../robot_setup/ext_isaacsim_robot_setup_gain_tuner.html#isaac-gain-tuner) for more information on the Gain Tuner.

See [Tutorial 11: Tuning Joint Drive Gains](joint_tuning.html#isaac-sim-app-tutorial-advanced-joint-tuning) for more information on how to tune the gains for the robot.

The complete asset for this tutorial can be found in the content browser at `Isaac Sim/Samples/Rigging/Manipulator/configure_manipulator/ur10e/ur/ur_gripper.usd`.

## Summary[#](#summary "Link to this heading")

In this tutorial, you learned how to configure the physics, joint effort limits, and gains for the UR10e robot from Universal Robots and the 2F-140 gripper from Robotiq using the Gain Tuner.
You added physics materials to the robot gripper to make it more realistic and stable for manipulation tasks.
You inspected the robot articulation and tuned the gains for the robot and the gripper fingers joints using the Physics Inspector.

On this page