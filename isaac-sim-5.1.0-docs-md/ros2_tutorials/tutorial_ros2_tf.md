# ROS2 Transform Trees and Odometry[#](#ros2-transform-trees-and-odometry "Link to this heading")

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this example, you:

* Add a transform publisher to publish the camera positions as part of the transform tree.
* Publish relative poses of objects.
* Publish the odometry of a robot.
* Use the menu shortcut to create transform and Odometry publishers.
* View the transform tree in Isaac Sim.

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Completed the [URDF Import: Turtlebot](tutorial_ros2_turtlebot.html#isaac-sim-app-tutorial-ros2-turtlebot), [ROS 2 Cameras](tutorial_ros2_camera.html#isaac-sim-app-tutorial-ros2-camera), and [RTX Lidar Sensors](tutorial_ros2_rtx_lidar.html#isaac-sim-app-tutorial-ros2-rtx-lidar) tutorials.
* Completed [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros) so that the necessary environment variables are set and sourced before launching NVIDIA Isaac Sim, and ROS2 extension is enabled.

## Transform Tree Publisher[#](#transform-tree-publisher "Link to this heading")

Assuming you’ve already gone through the ROS 2 camera tutorial and have two cameras on stage already, let’s add those cameras to a transform tree, so that you can track the camera’s position in the global frame.

### Transform Publisher[#](#transform-publisher "Link to this heading")

1. In a new or existing **Action Graph** window, add a *ROS 2 Publish Transform Tree* node, and connect it up with *On Playback Tick*, and *Isaac Read Simulation Time*, like the image below.
2. In the **Property** tab for the *ROS 2 Publish Transform Tree* node, add both *Camera\_1* and *Camera\_2* to the *targetPrims* field.
3. Examine the transform tree in a ROS 2-enabled terminal: `ros2 topic echo /tf`. Verify that both cameras are on the transform tree. Move the camera around inside the viewport and observe how the camera’s pose changes.

[![Turtlebot transform Graph](../_images/isim_4.5_ros_tut_gui_ros2_tf_graph.png)](../_images/isim_4.5_ros_tut_gui_ros2_tf_graph.png)

### Articulation Transforms[#](#articulation-transforms "Link to this heading")

To get the transforms of each linkage on an articulated robot, you can add the robot’s articulation root to the **targetPrims** field in a **ROS2 Publish Transform Tree** node. All the linkages subsequent to the articulation root will be published automatically.

Important

If you find that the generated transform tree for an articulated robot chose the wrong link as the root link, use the following step to manually select the articulation root link.

* Select the robot’s root prim on the Stage Tree, in its **Raw USD Properties** tab, find the **Articulation Root** Section. Delete it by click on the **X** on the right upper corner inside the section.
* Select the desired link on the Stage Tree, inside its **Raw USD Properties** Tab, click on the **+ADD** button, and add **Physics > Articulation Root**.
* After you change the articulation root, save the file and reload.

### Publish Relative Transforms[#](#publish-relative-transforms "Link to this heading")

By default, the transforms are in reference to the world frame. You can check that the `/base_link` transform of the Turtlebot is published relative to the `/World`. If you want to get the transforms relative to something else, such as a camera, make sure to indicate that in the *parentPrim* field. Add *Camera\_1* in the *parentPrim* field, **Stop** and **Play** the simulation between property changes, and you can observe that the `/base_link` transform is now relative to *Camera\_1*.

## Setting Up Odometry[#](#setting-up-odometry "Link to this heading")

To setup odometry for a robot, publish the odometry ROS message and its corresponding transforms.

1. Ensure the articulation root for your imported Turtlebot3 robot is `/World/turtlebot3_burger`. Otherwise, remove the articulation root from `/World/turtlebot3_burger/base_footprint` and add it for `/World/turtlebot3_burger`. Follow the steps in [Articulation Transforms](#isaac-sim-app-tutorial-ros2-tf-articulation-transforms) section to change the articulation root of the Turtlebot3 robot.

   > * (Optional Exercise) Add */World/turtlebot3\_burger* (the default) to the **targetPrims** field in any **ROS2 Publish Transform Tree** node, and observe that the transforms of all the links of the robot, fixed or articulated, will be published on the `/tf` topic.
2. To setup up the odometry publisher, compose an Action Graph that matches the following image.

   > [![../_images/isim_5.0_ros_tut_gui_ros2_odometry_graph.png](../_images/isim_5.0_ros_tut_gui_ros2_odometry_graph.png)](../_images/isim_5.0_ros_tut_gui_ros2_odometry_graph.png)
   > * In the Property tab for the **Isaac Compute Odometry Node**:
   >
   >   > + Add the Turtlebot prim (that is. `/World/turtlebot3_burger`) to its **Chassis Prim** input field. This node calculates the position of the robot relative to its start location. Its output will be fed into both a publisher for the `/odom` ROS 2 topic, and a TF publisher that publishes the singular transform from `/odom` frame to `/base_link` frame.
   > * In the Property tab for the **ROS2 Publish Raw Transform Tree** node:
   >
   >   > + Set the *childFrameId* input field to `base_link`.
   >   > + Set the *parentFrameId* input field to `odom`. This will now enable publishing odom -> base\_link frames in the transform tree.
   > * In the Property tab for the **ROS2 Publish Odometry** node:
   >
   >   > + Set the **chassisFrameId** input field to `base_link`.
   >   > + Set the **odomFrameId** input field to `odom`. This will now enable publishing odom -> base\_link frames in the transform tree.

Note

The **ROS2 Publish Odometry** node publishes full 3D velocity information. Both linear velocity and angular velocity are published with all three dimensions (x, y, and z), allowing for a more complete representation of the robot’s motion state.

1. At this point we are publishing odometry data and our transform tree only consists of odom -> base\_link. We would also like to add the relevant robot prims under base\_link to the transform tree. To do this, add a **ROS2 Publish Transform Tree** node to the graph and attach the Exec In, Context, and Timestamp fields similarly to previous nodes above.

   > * In the Property tab for the **ROS2 Publish Transform Tree** node:
   >
   >   > + Set the *parentPrim* input field to the path to your base\_link inside your Turtlebot Prim: `/World/turtlebot3_burger/base_link`.
   >   > + Set the *targetPrims* input field to the following prims:
   >   >
   >   >   > - `/World/turtlebot3_burger/base_footprint`
   >   >   > - `/World/turtlebot3_burger/base_scan`
   >   >   > - `/World/turtlebot3_burger/caster_back_link`
   >   >   > - `/World/turtlebot3_burger/base_link/imu_link`
   >   >   > - `/World/turtlebot3_burger/wheel_left_link`
   >   >   > - `/World/turtlebot3_burger/wheel_right_link`
2. Publish a transform tree that consists of odom -> base\_link -> <other robot links>. This next step is only required when you want to have ground truth localization of the robot. Usually, a ROS package for localization, such as [Nav2 AMCL](https://index.ros.org/p/nav2_amcl/), would be responsible for setting the transform between a global frame and the odom frame. To setup ground truth localization, add in another *ROS2 Publish Raw Transform Tree* node to the graph and attach the Exec In, Context, and Timestamp fields similarly to previous nodes above.

   > * In the **Property** tab for the recently added **ROS2 Publish Raw Transform Tree** node:
   >
   >   > + Set the *childFrameId* input field to `odom`.
   >   > + Set the *parentFrameId* input field to `world`. This will now enable publishing world -> odom frames in the transform tree.
   >   > + Leave *Translation* and *Rotation* fields detached as this will use the defaults of (0.0, 0.0, 0.0) translation vector (XYZ) and (1.0, 0.0, 0.0, 0.0) rotation quaternion (IJKR). This rotation and translation corresponds to the robot’s Start pose. If the robot starts in a different position, these fields would have to be updated accordingly to match that pose.

Verify that Your final graph is similar to the following:

> [![../_images/isim_5.0_ros_tut_gui_ros2_odometry_graph_final.png](../_images/isim_5.0_ros_tut_gui_ros2_odometry_graph_final.png)](../_images/isim_5.0_ros_tut_gui_ros2_odometry_graph_final.png)

Press **Play** and in a new ROS-sourced terminal run the following command:

```
ros2 run tf2_tools view_frames
```

Open the generated PDF file to observe the transform tree that you are publishing from Isaac Sim. Verify that it is similar to the one below.

> [![../_images/isim_4.5_ros_tut_gui_ros2_odometry_graph_tf_tree_view.png](../_images/isim_4.5_ros_tut_gui_ros2_odometry_graph_tf_tree_view.png)](../_images/isim_4.5_ros_tut_gui_ros2_odometry_graph_tf_tree_view.png)

For an example of all the publishers and subscribers setup in the Turtlebot ROS2 tutorials, open the scene which can be found by going to the Isaac Sim Content browser and click **Isaac Sim>Samples>ROS2>Scenario>turtlebot\_tutorial.usd**.

## Graph Shortcuts[#](#graph-shortcuts "Link to this heading")

The following menu shortcuts build transform and odometry graphs:

**TF Publisher**

For transform Publisher, go to **Tools > Robotics > ROS 2 OmniGraphs > TF Publisher** . If you don’t observe any ROS2 graphs listed, you need to first enable the ROS2 bridge. A popup box will appear asking for the parameters needed to populate the graphs. You must provide:

* the Graph Path and Node Namespaces if you have one.
* the Target Prim that contains the articulation root API if you want to get the full articulation chain in the transform, or the individual prims if you want to publish a single transform of the prim.
* the parent prim that is used as the reference frame for the transforms. It is defaulted to "/World", but it could be any frame on stage.

If you already have a transform publisher and want to add more prims to publish, as long as they have the same reference prim, then you can check both the “Add to an existing graph” and “Add to an existing node” boxes, give the graph and node paths, and the new target prim to add to the existing graph. If you want to add to the same graph but have different reference prim, it will create a new transform node and use the existing tick, content, and timestamp nodes if they exist.

**Odometry Publisher**

For Odometry Publisher, go to **Tools > Robotics > ROS 2 OmniGraphs > Odometry Publisher**. A popup box will appear asking for the parameters needed to populate the graphs. You must provide:

* the Graph Path and Node Namespaces if you have one.
* the prim that contains the Articulation Root API, and the chassis prim, whose origin is used to calculate odometry.

## Viewing the Transform Tree in Isaac Sim[#](#viewing-the-transform-tree-in-isaac-sim "Link to this heading")

The Isaac Sim’s ransform viewer allows you to draw on the simulated scene itself in the viewport window and on the transform tree published (under `/tf` and `/tf_static` topics) by Isaac Sim and/or external ROS 2 nodes.

1. To begin, enable the Isaac Sim’s transform viewer extension using the [Extension Manager](https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_extension-manager.html "(in Omniverse Extensions)") by searching for `isaacsim.ros2.tf_viewer`.
2. After the extension is enabled, go to the top menu bar and click on **Window > TF Viewer** to open the transform viewer control window.

   > [![../_images/isim_4.5_ros_tut_gui_ros2_tf_viewer_window_legend.png](../_images/isim_4.5_ros_tut_gui_ros2_tf_viewer_window_legend.png)](../_images/isim_4.5_ros_tut_gui_ros2_tf_viewer_window_legend.png)
   >
   > Window components:
   >
   > 1. Frame on which to compute the transformations.
   > 2. Whether the frames (markers) are displayed. Marker color. Marker size (relative).
   > 3. Whether the frames’ names are displayed. Text color. Text size (relative).
   > 4. Whether the frames’s axes are displayed (RGB -> XYZ axes). Axis length (in meters). Axis thickness (relative).
   > 5. Whether to show the connection between the child frames and the parent frames. Line color. Line thickness (relative).
   > 6. Frame transformation update frequency (Hz). Higher frequency might reduce simulation performance.
   > 7. Reset transformation tree (clear transformation buffers). Useful to clean `TF_OLD_DATA` warning, for example.
   >
   > Note
   >
   > Closing the transform viewer window stops the display and clear the viewport drawings.
3. To start the visualization, choose the appropriate root frame on which to compute the transformations (for example, World or world, according to the published transform tree specification).

   > Note
   >
   > If the visualization (or a specific root frame) does not show even though there are publications under `/tf` and/or `/tf_static` topics:
   >
   > > 1. Make sure the simulation is running before opening the **TF Viewer** window
   > > 2. Close and reopen the **TF Viewer** window to update the transform subscriptions
   > > 3. Press the Reset button on the **TF Viewer** window to reset the transformation tree
   >
   > [![../_images/isim_4.5_ros_tut_gui_ros2_tf_viewer_example.png](../_images/isim_4.5_ros_tut_gui_ros2_tf_viewer_example.png)](../_images/isim_4.5_ros_tut_gui_ros2_tf_viewer_example.png)

## Summary[#](#summary "Link to this heading")

This tutorial covered:

* Transform publisher to publish sensors and full articulation trees
* Raw transform publisher to publish individual transforms
* Odometry publisher and transform publishers setup for Turtlebot
* Show the transform Viewer in the Isaac Sim’s viewport
* Full 3D velocity (x, y, z) publishing for both linear and angular velocity in the odometry message

### Next Steps[#](#next-steps "Link to this heading")

Continue on to the next tutorial in our ROS2 Tutorials series, [ROS2 Setting Publish Rates](tutorial_ros2_publish_rate.html#isaac-sim-app-tutorial-ros2-publish-rate) to learn how to set publish rates for ROS2 OmniGraph nodes.

On this page