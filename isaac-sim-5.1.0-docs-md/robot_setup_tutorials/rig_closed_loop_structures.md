# Tutorial 10: Rig Closed-Loop Structures[#](#tutorial-10-rig-closed-loop-structures "Link to this heading")

Some models are challenging to represent. Robots and grippers still have unique features and structures that are uncommon. In this document you learn some techniques to model these unique features and learn a general approach for managing these unique configurations.

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this tutorial, you will:

* Use USD Layers to edit and test assets
* Add materials and adjust joints post CAD import
* Break a closed loop articulation chain
* Add joint drives, including mimic joints
* Adjust collision shapes
* Test grippers by building a test setup and using a gripper controller Omnigraph

*30 Minutes Tutorial*

Start with a [Robotiq 2F-85 Parallel Gripper](https://robotiq.com/products/2f85-140-adaptive-robot-gripper) STP file imported into an [Onshape document](https://cad.onshape.com/documents/02712153b53a69118b4e5c99/w/e4160a7cfa8bb14f2585a92f/e/6d63d85251b40eee71da6b56) and with joints modeled. This tutorial does not directly cover tuning the joints. Instead, tuned parameters are provided when configuring the asset. To learn more about gains tuning see [Tutorial 11: Tuning Joint Drive Gains](joint_tuning.html#isaac-sim-app-tutorial-advanced-joint-tuning) and [Gain Tuner Extension](../robot_setup/ext_isaacsim_robot_setup_gain_tuner.html#isaac-gain-tuner).

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Complete the [Quick Tutorials](../introduction/quickstart_index.html#isaac-sim-intro-quickstart-series) series to learn the basic core concepts of how to navigate inside NVIDIA Isaac Sim.
* Complete the [Assemble a Simple Robot](tutorial_gui_simple_robot.html#isaac-sim-app-tutorial-gui-simple-robot) and [Adding Sensors and Cameras](tutorial_gui_camera_sensors.html#isaac-sim-app-tutorial-gui-camera-sensors) tutorials to learn the concepts of rigid body API, collision API, joints, drives, and articulations.
* Read [Onshape importer](https://docs.omniverse.nvidia.com/extensions/latest/ext_onshape.html "(in Omniverse Extensions)") and watch the videos on rigging the robot in Onshape.
* Have a version of the Robotiq 2F-85 Gripper imported in Onshape and model the joints that connect the fingers together and to the body.

Note

The Onshape document used in this tutorial is publicly available. The imported USD asset is located at `Samples/Rigging/Gripper/Robotiq 2F-85` to get started.

## Rigging the Robot[#](#rigging-the-robot "Link to this heading")

### Using Layers to Edit and Test an Asset[#](#using-layers-to-edit-and-test-an-asset "Link to this heading")

All the rigid body, masses, and joint definition are done in [Onshape](https://docs.omniverse.nvidia.com/extensions/latest/ext_onshape.html#configuring-mates-for-physics). After they are imported to Isaac Sim, the asset contains basic joint information and rigid bodies setup. You must complete a few additional steps to make the asset fully functional.

Instead of opening the original asset, edit the asset using **layers**. Layers allow for building a scene on top of a root asset and saving it without changing the underlying root layer assets. For example, you can add a ground plane and objects used to test the gripper, save the testing setup in the layers, while keeping the original gripper asset free of any extraneous items used for testing.

1. Create a new stage without the reference added during import.
2. Save this stage with the name `Robotiq_2F_85_config.usd` at the same folder as the imported assets (you can locate the source file in the Reference or Payload section on the Property panel, and click the “Locate file” icon).
3. Open the layer tab and drag the `Robotiq_2F_85_edit.usd` in the **Root Layer**.

There is also a file named `Robotiq_2F_85_base.usd` in the source folder. This is the clean stage post import from Onshape and must not be directly edited to facilitate updates when the asset is re-imported from Onshape.

![../_images/isaac_robotiq_layer.png](../_images/isaac_robotiq_layer.png)

The *Authoring layer* is where changes are saved. To switch between layers, double click on the choice.

If changes are made in the wrong authoring layer you can drag the prims with the delta between layers to merge them into the receiving layer. Use this to your benefit by first authoring everything in the Root layer. After you are satisfied, you can drag your updates to the `Robotiq_2F_85_edit.usd` layer.

This is how the joints were named for this asset:

[![../_images/isaac_robotiq_joints.png](../_images/isaac_robotiq_joints.png)](../_images/isaac_robotiq_joints.png)

Note

Remember to combine parts that make rigid bodies on Group Mates before importing, to simplify the rigid bodies on stage (also useful for renaming the fingers to `left_finger_...` and `right_finger_...`).

## Adjusting Joints Post Import[#](#adjusting-joints-post-import "Link to this heading")

Sometimes a limitation with the Onshape Client API causes the joints to become flipped 180 degrees from the drawing. To fix that, select the joints that are flipped, and apply an equal 180 degrees offset in Rotation 0 and Rotation 1 X axis. With the asset you imported, this was the case on the four joints.

The joints `[left, right]_outer_finger_joint` require limits [0,180] and `[finger_joint, right_outer_knuckle_joint]` require limits [0, 75]. Leave all other joints unconstrained.

Add fingertip physics material to increase the friction contact:

1. Open the Menu **Create** > **Physics** > **Physics Material**.
2. Select **Rigid Body Material**.
3. Rename the material to `fingertip_material`.
4. Set both friction coefficients to 0.8 (default rubber) and friction **Combine Mode** `Max`.
5. Select `right_inner_finger` and `left_inner_finger`. Scroll down to **Physics**, in Physics materials on selected models pick the created material.

Note

you may need to de-select instanceable for the two xforms in `right/left_inner_finger`, and set the physics materials on the mesh `Defeatured_2F_85_PAD_OPEN_fingertipsstep` directly.

## Breaking the Articulation Loop[#](#breaking-the-articulation-loop "Link to this heading")

If you try to simulate this asset now, you’ll get two big warnings on the screen:

[![../_images/isaac_robotiq_loop_error.png](../_images/isaac_robotiq_loop_error.png)](../_images/isaac_robotiq_loop_error.png)

For more information see [Physics Simulation Fundamentals](../physics/simulation_fundamentals.html#simulation-fundamentals). Articulations must be kinematic trees, but there is no need to delete any joints. To eliminate those warnings you must choose one joint to exclude from the Articulation and have it be treated as a maximal coordinate joint. Because maximal coordinate joints are treated with a lower priority by the solver, it is the joint that accumulates the most error in simulation.

In terms of simulation efficiency, the best choice of joint to exclude from articulation is the one that minimizes the length of articulations. However, you must also consider utility. The best joint to remove is the one that interferes the least with the robot functionality. In an ideal scenario, the joint to exclude from articulation only serves as a spatial constraint. Identify a joint with no limits, no resistance, and no drive. If there are no joints that fit this criteria, transfer these attributes to the adjacent joints before removing it from articulation.

In the case of this gripper, the best option to remove from the articulation are the joints that connect the inner shafts to the gripper body - the `inner_knuckle_joint` - highlighted in orange in the image.

1. To remove the joint from the articulation, select the `left_inner_knuckle_joint` prim.
2. In the Joint section under physics, select **Exclude From Articulation**.
3. Repeat for the `right_inner_knuckle_joint`.

[![../_images/isaac_robotiq_loop.png](../_images/isaac_robotiq_loop.png)](../_images/isaac_robotiq_loop.png)

Note

The completed asset up to this step is located in the `Samples/Rigging/Gripper/Robotiq 2F-85_complete` folder.

## Preparing For Tests[#](#preparing-for-tests "Link to this heading")

Because the gripper is not connected to anything to move it and test its physical properties, add a structure to later help us test the stability of the gripper:

1. Create two Xforms and add the Rigid Body API to them.
2. Add a fixed joint from world to the first Xform.
3. Add a Prismatic Joint from the first Xform to the second Xform.
4. Add a second prismatic joint from the second Xform to base\_link.
5. Add a Joint drive to the prismatic joints so that you can lift and move forward with a position command.
6. In the drives set the following:

   > * In the Advanced properties for the joint, set a maximum joint velocity of 5.0.
   > * Set the joint limits to [0, 1].
   > * In the joint drive, set the following:
   >
   >   > + Damping: 10000.0
   >   > + Stiffness: 10000.0

Make sure to move all joints that were just created outside of the Robotiq\_2f\_85 prim.

To assist in checking the grip:

1. Create a Cylinder and scale it to `[0.05, 0.05, 0.2]`.
2. Place the cylinder at `X=0.12`.
3. Create a ground plane and move it to `Z=-0.1`.

To assist in creating these prims, use the following script. You can run them by opening a Script Editor (**Window > Script Editor**) and pasting the code below.

```
 1from pxr import Usd, UsdGeom, UsdPhysics, PhysxSchema, PhysicsSchemaTools, Gf, Sdf
 2import omni.usd
 3
 4stage = omni.usd.get_context().get_stage()
 5
 6# Create Xform nodes
 7xform = UsdGeom.Xform.Define(stage, "/World/Xform")
 8xform_1 = UsdGeom.Xform.Define(stage, "/World/Xform_1")
 9
10# Add Physics Rigid Body API to Xform nodes
11for node in [xform, xform_1]:
12    UsdPhysics.RigidBodyAPI.Apply(node.GetPrim())
13
14# Create Fixed Joint from Xform to Xform_1
15fixed_joint = UsdPhysics.FixedJoint.Define(stage,xform.GetPath().AppendChild("fixed_joint"))
16fixed_joint.CreateBody1Rel().SetTargets([str(xform.GetPath())])
17
18# Create Prismatic Joints
19prismatic_joint_1 = UsdPhysics.PrismaticJoint.Define(stage,"/World/Joint_Z")
20prismatic_joint_1.CreateAxisAttr("Z")
21prismatic_joint_1.CreateLowerLimitAttr(0.0)
22prismatic_joint_1.CreateUpperLimitAttr(1.0)
23prismatic_joint_1.CreateBody0Rel().SetTargets([str(xform.GetPath())])
24prismatic_joint_1.CreateBody1Rel().SetTargets([str(xform_1.GetPath())])
25
26prismatic_joint_2 = UsdPhysics.PrismaticJoint.Define(stage,"/World/Joint_X")
27prismatic_joint_2.CreateAxisAttr("X")
28prismatic_joint_2.CreateLowerLimitAttr(0.0)
29prismatic_joint_2.CreateUpperLimitAttr(1.0)
30prismatic_joint_2.CreateBody0Rel().SetTargets([str(xform_1.GetPath())])
31prismatic_joint_2.CreateBody1Rel().SetTargets(["/World/Robotiq_2F_85/base_link"])       # update this to match your robot's base_link prim path
32
33# Add Prismatic Joint Drive with damping and stiffness
34for joint in [prismatic_joint_1, prismatic_joint_2]:
35    drive = UsdPhysics.DriveAPI.Apply(joint.GetPrim(), "linear")
36    drive.CreateDampingAttr(10000)
37    drive.CreateStiffnessAttr(10000)
38    px_joint = PhysxSchema.PhysxJointAPI.Get(stage, str(joint.GetPath()))
39    px_joint.CreateMaxJointVelocityAttr().Set(5.0)
40
41# Add Ground Plane
42PhysicsSchemaTools.addGroundPlane(stage, "/World/groundPlane", "Z", 100, Gf.Vec3f(0, 0, -0.1), Gf.Vec3f(1.0))
43
44# Create cylinder mesh
45result, path = omni.kit.commands.execute("CreateMeshPrimCommand", prim_type="Cylinder")
46# Get the prim
47cylinder_prim = stage.GetPrimAtPath(path)
48cylinder_prim.GetAttribute("xformOp:scale").Set((0.05,0.05,0.2))            # if your gripper is oriented differently, you may need to update the position and orientation of this cylinder or gripper accordingly to align them.  You can also do this post-creation.
49cylinder_prim.GetAttribute("xformOp:translate").Set(( 0.12,0,0))
50
51# Add Rigid Body and Mass API to cylinder
52cylinder_body = UsdPhysics.RigidBodyAPI.Apply(cylinder_prim)
53UsdPhysics.CollisionAPI.Apply(cylinder_prim)
54massAPI = UsdPhysics.MassAPI.Apply(cylinder_body.GetPrim())
55massAPI.CreateMassAttr(0.20)
56
57# Create a Physics Scene
58scene = UsdPhysics.Scene.Define(stage, Sdf.Path("/physicsScene"))
59physxSceneAPI = PhysxSchema.PhysxSceneAPI.Apply(scene.GetPrim())
60# This is a Small test scene, no need for GPU Dynamics
61physxSceneAPI.CreateEnableGPUDynamicsAttr(False)
```

1. Enable the physics inspector by going to **Tools** > **Physics** > **Physics Inspector**.
2. Select the `Xform`, `Xform_1` and `Robotiq_2F_85`.
3. If it doesn’t show on the authoring, **Start** and **Stop** simulation, then click the **refresh** button.
4. Drag the `Joint_X` Drive target slider.
5. Verify that you see the fingers ragdoll on the screen. It’s still necessary to Tune the Joint Drives for the fingers.

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_915035475",
provider: {
partnerId: 2935771,
uiConfId: 53712482
}
});
kalturaPlayer.loadMedia({entryId: '1\_zke2diox'});
} catch (e) {
console.error(e.message)
}

Tip

When manipulating the asset through the Physics Inspector, you can try things out without running the simulation and it won’t interact with what is not selected.

Until this point, if you start simulation you will see the fingers rotate freely, and also you will notice collision clipping between the fingers. This is because the fingers do not have drivers that tell them how to move, and because the finger components are connected with joints, there is a natural collision filter between them. This is normal and expected, and you fix it in the next sections.

## Adding Joint Drives[#](#adding-joint-drives "Link to this heading")

Add the Joint Drive API to all joints:

1. Select all joints, then, in the Properties panel, **Add** > **Physics** > **Angular Drive** ( or **Linear Drive** for prismatic joints).

   > * In this gripper, the joints that drive the fingers are `finger_joint` and `right_outer_knuckle_joint`.
2. Model this gripper as a force-driven grasp. For that, position control must be disabled. Select `finger_joint` and `right_outer_knuckle_joint`, then set **Stiffness** to Zero. The **Damping** is set to 5000.0.
3. To control how much pressure is applied when the grippers close, set the `Max Force` to 180.0.

   > * These grippers also have a limit speed at which they can operate. Converting from the data sheet to angular speed at the fingertips, the angular limit speed is 130 degrees per second.
4. In the joint section, under the **Advanced** tab, set the **Maximum Joint Velocity** to 130.0.

Summarizing the changes:

> * Maximum Joint Velocity: 130
> * Max Force: 180.0
> * Damping: 5000.0
> * Stiffness: 0.0

When trying to control the fingers now, notice that they instantly bulge inwards instead of moving parallel. The system still needs stability to maintain the parallel motion when closing without resistance.

The Robotiq hand has a spring mechanism at the outer knuckle to keep the fingers parallel until an object is grasped.

1. Set the stiffness of `[left, right]_outer_finger_joint` to 0.05 to achieve this behavior.
2. Review how this looks in the simulation:

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_111846767",
provider: {
partnerId: 2935771,
uiConfId: 53712482
}
});
kalturaPlayer.loadMedia({entryId: '1\_50ih96l8'});
} catch (e) {
console.error(e.message)
}

Notice that in the video, the grasp works great when the cylinder is at the preset mass of 200g. But when we increase its mass to the maximum payload the hand can grip, at 2.5kg, it just slips and fails the grasp. Contacts are very sensitive to time-stepping, so we can try increasing the number of time-steps per second in the Physics Scene and try again. By increasing it to at least 80 steps per second, the grasp is successful even at the maximum payload. There is an associated computing cost with increasing the number of timesteps per second, so keep that in mind and increase it only as needed. Still, a small increase may achieve real-time performance, as is the case here.

To test the parallel grip:

1. Extend the cylinder a bit by scaling X to `0.08` and move the cylinder a bit forward to `X=0.13`.
2. Notice that there’s a lot of instability in the grasp and that’s likely due to extreme forces applied on grasping.
3. Decrease the **Joint Max Force** to `5.0` and try again.
4. Notice that even with the maximum payload the hand was able to achieve a successful parallel grasp and lift the payload at reasonable speeds.

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_311854161",
provider: {
partnerId: 2935771,
uiConfId: 53712482
}
});
kalturaPlayer.loadMedia({entryId: '1\_53ymk30f'});
} catch (e) {
console.error(e.message)
}

## Adding Mimic Joint[#](#adding-mimic-joint "Link to this heading")

This gripper is controlled with a single input command that moves both fingers concurrently. This is achieved by combining the drive joints together with a Mimic Joint specification.

1. Select `right_outer_knuckle_joint`.
2. Remove or set all values to zero in the joint drive we just added.
3. On the Properties Panel, click on **Add** > **Physics** > **Mimic Joint**.

   > Note
   >
   > Because this is a single degree of freedom revolute joint, the schema axis is not relevant. The UI will show rotX as the default axis, despite the joint being defined in the Z axis.
4. In the Mimic settings, set gearing to -1.0.
5. Set the reference Joint to `finger_joint`.

   > All drive features are copied over from the reference joint and having an authored joint drive would negatively impact the drive outcome.
   >
   > Note
   >
   > The Rotation Axis for the mimic joint only makes a difference, if the joint where mimic is applied contains multiple Degrees of Freedom (for Example Spherical Joint). For Prismatic and Revolute joints any selection will work just the same. It is still recommended to maintain it aligned with the DOF axis.
6. Run the simulation again.

## Collision Meshes[#](#collision-meshes "Link to this heading")

The default setting for collision meshes at import is Convex Hull. This is a good balance between performance and accuracy. However, for grippers, you often want the fingertips to have a collision mesh that closely follows the contour of fingertips’ geometry, so that there won’t be any gaps between the fingertips and the objects being grasped.

To visualize the collision meshes:

1. Find the eye icon on top of the viewport, and click **Show By Type** > **Physics** > **Colliders** > **All**.
2. Verify that outlines show up surrounding any objects that have collision meshes.
3. Optionally, to change any collision meshes, select the part of the object associated with that mesh by clicking on it in the viewport, and then in the Physics section of the Property panel, change the Collider Approximation type to Convex Decomposition, or any other type that’s appropriate for your use case.
4. If you don’t see a Physics or Collider section, then you might need to go down or up the stage tree from the selected item.
5. The collision API can be applied to a nested child Xform, or the parent of the selected object.

### Self-Collision[#](#self-collision "Link to this heading")

During your tests you may notice that the fingers are not colliding against each other. This is the default behavior when importing from Onshape. To disable that:

1. Select `/World/Robotiq_2F85`.
2. Check **Self-Collision Enabled** in the Articulation Root Options.

For more details on how to tune the articulation, refer to [Joint Parameter Tuning Example: 2F-85](./https://docs.omniverse.nvidia.com/kit/docs/omni_physics/107.3/dev_guide/guides/gripper_tuning_example.md).

## Saving Results[#](#saving-results "Link to this heading")

After you are satisfied with the configuration, push the changes to the original asset:

1. Open the **Layer** tab.
2. Select the `Robotiq_2F_85` prim, and all children prims in it.
3. Drag the selection into `Robotiq_2F_85_edit.usd`.
4. Click the **Save Layer** button on both Layers.

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_739929729",
provider: {
partnerId: 2935771,
uiConfId: 53712482
}
});
kalturaPlayer.loadMedia({entryId: '1\_gmcv17xi'});
} catch (e) {
console.error(e.message)
}

You can compare your final asset with the one provided in our [asset library](../assets/usd_assets_robots.html#isaac-assets-robots).

## Control the Gripper with Omnigraph[#](#control-the-gripper-with-omnigraph "Link to this heading")

Using the Physics Inspector to control the gripper is not very convenient. Building an Omnigraph simplifies the opening and closing of the gripper to a single click of a button.

Open the graph:

1. Open an Action Graph window (**Window** > **Graph Editors** > **Action Graph**).
2. Click on the **Edit Action Graph** icon, select `/World/Gripper_Controller`.

   This controller graph will take a boolean input and set the active joint drive target to a positive or negative direction depending on the input.
3. Follow the video below to use it to control the gripper.

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_763346145",
provider: {
partnerId: 2935771,
uiConfId: 53712482
}
});
kalturaPlayer.loadMedia({entryId: '1\_fufg2ydt'});
} catch (e) {
console.error(e.message)
}

## Summary[#](#summary "Link to this heading")

In this tutorial, you experienced a comprehensive workflow for importing assets from a rigged Onshape document, performed post-processing adjustments to enable correct simulation hierarchy, and configured effort drives with Mimic Joints. You conducted validation and troubleshooting to address simulation behavior issues, optimizing performance. Additionally, you utilized layered editing to prepare a ready-to-use asset while retaining a test environment for validating gripper functionality.

On this page