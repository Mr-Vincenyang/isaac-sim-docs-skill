# ROS2 Setting Publish Rates[#](#ros2-setting-publish-rates "Link to this heading")

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this example, you learn to:

* Set the simulation frame rate in Isaac Sim.
* Set different publish rates for various ROS2 publishers simultaneously.

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Completed the [URDF Import: Turtlebot](tutorial_ros2_turtlebot.html#isaac-sim-app-tutorial-ros2-turtlebot), [ROS 2 Cameras](tutorial_ros2_camera.html#isaac-sim-app-tutorial-ros2-camera), [RTX Lidar Sensors](tutorial_ros2_rtx_lidar.html#isaac-sim-app-tutorial-ros2-rtx-lidar), and [ROS2 Transform Trees and Odometry](tutorial_ros2_tf.html#isaac-sim-app-tutorial-ros2-tf) tutorials.
* Completed [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros) so that the necessary environment variables are set and sourced before launching NVIDIA Isaac Sim, and ROS2 extension is enabled.

## Setting Publish Rates with OmniGraph[#](#setting-publish-rates-with-omnigraph-short "Link to this heading")

Action Graphs are ticked every simulation frame and therefore OmniGraph nodes are bound to the factors of the simulation rate. This tutorial explains how to configure publishing ROS2 nodes at these factors of simulation.

### Isaac Simulation Gate Node[#](#isaac-simulation-gate-node "Link to this heading")

This section will demonstrate the Isaac Simulation Gate node, which can be used to tick OmniGraph every certain number of frames, as defined. An IMU publisher is setup with this OmniGraph node.

1. Open the turtlebot simple room scene, which can be found by going to the Isaac Sim Content browser and click **Isaac Sim>Samples>ROS2>Scenario>turtlebot\_tutorial.usd**.
2. Select the prim at `/World/turtlebot3_burger/base_link/imu_link` and then create an IMU sensor by going to **Create > Sensors > Imu Sensor**. Verify that the Imu sensor is created under the *imu\_link* prim.
3. Create a new Action Graph inside */World/turtlebot3\_burger/base\_link/imu\_link* prim and name it *ROS\_IMU* (the placement of the graph is important for [Automatic ROS 2 Namespace Generation](tutorial_ros2_auto_namespace.html#isaac-sim-app-tutorial-ros2-auto-namespace)). To do this, select the prim at `/World/turtlebot3_burger/base_link/imu_link` and then create an Action Graph by going to **Window > Graph Editors > Action Graph**.
4. Make the graph for IMU including the simulation gate node and attach the graph as shown below.

   > [![Turtlebot IMU Graph](../_images/isaac_tutorial_ros2_publish_rate_imu_graph.png)](../_images/isaac_tutorial_ros2_publish_rate_imu_graph.png)
   >
   > Set the following attributes for each node as such:
   >
   > * In the Property tab for the **Isaac Simulation Gate** node:
   >
   >   > + Set the *step* attribute to `2`. Having a step size of `2` means that downstream nodes will be ticked every other frame.
   > * In the Property tab for the **Isaac Read IMU Node**:
   >
   >   > + Add the IMU sensor prim `/World/turtlebot3_burger/base_link/imu_link/Imu_Sensor` to its *imuPrim* input field.
   > * In the Property tab for the **ROS2 Publish Imu** node:
   >
   >   > + Set the frameId attribute to `imu_link`. This will match the `imu_link` frame used in the TF tree that is already being published by the TF publisher, which you created in [Setting Up Odometry](tutorial_ros2_tf.html#isaac-sim-app-tutorial-ros2-tf-odometry).

### Setting Publish Rates for Nodes Within SDG Pipeline[#](#setting-publish-rates-for-nodes-within-sdg-pipeline "Link to this heading")

In the previous section, we added in the Isaac Simulation Gate Node in a OmniGraph ROS2 publishing pipeline. For Camera and RTX Lidar sensors, this is configured automatically within the SDG pipeline.

To modify the publish rates for each individual publisher, the **frameSkipCount** parameter inside each ROS2 Helper node can be modified.

1. Open the Lidar Action Graph */World/turtlebot3\_burger/base\_scan/ROS\_LidarRTX*. Select the Ros2RTXLidarHelper node (*/World/turtlebot3\_burger/base\_scan/ROS\_LidarRTX/LaserScanPublish*) and in the property panel set value for **frameSkipCount** to `11`.

   > This will skip 11 frames between publishing and automatically set the **step** attribute of the Isaac Simulation Gate node connected within the SDG Pipeline to a value of 11. Skipping 11 frames is equivalent to publishing every 12 frames.
2. Because you don’t need to publish a point cloud in this tutorial, select the Ros2RTXLidarHelper node for point cloud and disable it by unchecking **enabled** attribute in */World/turtlebot3\_burger/base\_scan/ROS\_LidarRTX/PointCloudPublish*.
3. Open the camera Action Graph */World/ActionGraph\_camera*. Disable the second camera render product by unchecking **enabled** attribute in */World/ActionGraph\_camera/isaac\_create\_render\_product\_01*.
4. In the property panel of the Camera Helper node setup for RGB images, */World/ActionGraph\_camera/ros2\_camera\_helper*, set the value for **frameSkipCount** to `3`.

   > This will skip `3` frames between publishing and automatically set the **step** attribute of the Isaac Simulation Gate node connected within the SDG Pipeline to a value of `4`. Skipping three frames is equivalent to publishing every four frames.
5. You don’t need to publish depth images from Camera1 for this tutorial. Disable the camera helper for depth images by unchecking **enabled** attribute in */World/ActionGraph\_camera/ros2\_camera\_helper\_02*.
6. In the property panel of the Camera Info Helper node setup for camera info, */World/ActionGraph\_camera/ros2\_camera\_info\_helper*, set the value for **frameSkipCount** to `5`.

   > This will skip five frames between publishing and automatically set the **step** attribute of the Isaac Simulation Gate node connected within the SDG Pipeline to a value of `6`. Skipping five frames is equivalent to publishing every six frames.

### Setting Simulation Frame Rates[#](#setting-simulation-frame-rates "Link to this heading")

You configured the ActionGraphs to tick certain nodes at various rates. Because all Action Graphs are capped to the maximum frame rate defined for simulation rate, you can modify this simulation frame rate using the Python interface.

1. Set the rate of simulation by running Python code in the script editor. Open the script editor by going to **Window > Script Editor**.

   > There are two ways to set simulation rates:
   >
   > 1. Changing the carb setting. Run the script below after playing the scene. This method aims to set the simulation timeline run rate. This affects time from the OnPlayBackTick node.
   >
   >    > ```
   >    > # Change the carb settings. This is not persistent between when stopping and replaying
   >    >
   >    > import carb
   >    > physics_rate = 60 # fps
   >    > carb_settings = carb.settings.get_settings()
   >    > carb.settings.get_settings().set_bool("/app/runLoops/main/rateLimitEnabled", True)
   >    > carb.settings.get_settings().set_int("/app/runLoops/main/rateLimitFrequency", int(physics_rate))
   >    > carb.settings.get_settings().set_int("/persistent/simulation/minFrameRate", int(physics_rate))
   >    > ```
   > 2. Changing *SetTimeCodesPerSecond* and *set\_target\_framerate*. This method aims to set physics run rate. This will affect time from the IsaacReadSimulationTime node.
   >
   >    > Note
   >    >
   >    > The Time Codes Per Second can only be set once before a scene is played. If you would like to change this value, reload a scene first.
   >    >
   >    > ```
   >    > # This must be called after a stage is loaded. Timeline must be stopped when setting SetTimeCodesPerSecond and set_target_framerate. This is persistent between stopping and replaying:
   >    > import omni
   >    > physics_rate = 60 # fps
   >    >
   >    > timeline = omni.timeline.get_timeline_interface()
   >    > stage = omni.usd.get_context().get_stage()
   >    > timeline.stop()
   >    >
   >    > stage.SetTimeCodesPerSecond(physics_rate)
   >    > timeline.set_target_framerate(physics_rate)
   >    >
   >    > timeline.play()
   >    > ```
2. Run the snippets in the script editor and notice its effect on the simulation rate. You can enable the FPS display by going to the viewport show/hide menu **(eye) > Heads Up Display > FPS**.

   > Try modifying the **physics\_rate** to a different value and check the FPS reading.

Important

Keep in mind that both methods are setting the target frame rate of simulation. Actual frame rate is dependent on your machine’s performance.

### Checking ROS 2 Publish Rate[#](#checking-ros-2-publish-rate "Link to this heading")

1. Press **Play** to start the simulation.
2. Check the publish rate for each ROS topic using the command:

   > ```
   > ros2 topic hz /topic_name
   > ```
   >
   > Where `/topic_name` is replaced by each sensor topic listed below.
   >
   > The publish rates are estimated. On a high-performance machine the maximum FPS would be closer to the `physics_rate` that was set in the previous section (default of 60Hz).
3. For each sensor topic, their rates are factors of the maximum simulation FPS (according to the execution steps that we defined earlier).

   * **/clock**: publish at same rate as the simulation FPS (~60hz default).
   * **/imu**: publish at rate of *sim\_fps/2* (~30 hz)
   * **/scan**: publish at rate *sim\_fps/12* (~5 hz)
   * **/camera\_1/rgb/image\_raw**: publish at *sim\_fps/4* (~15 Hz)
   * **/camera\_1/rgb/camera\_info**: publish at *sim\_fps/6* (~10 hz)

   The file that contains all of the steps in this tutorial can be opened by going to the Isaac Sim Content browser and click **Isaac Sim>Samples>ROS2>Scenario>turtlebot\_tutorial\_multi\_sensor\_publish\_rates.usd**. After opening the file, remember to run the steps in [Setting Simulation Frame Rates](#isaac-sim-app-tutorial-ros2-publish-rate-set-simulation-frame-rates) to set the target simulation rate.

   Note

   If you observe that the */camera\_1/rgb/image\_raw* topic is publishing at a slower rate than anticipated, it might be because the large size of each image message is causing bottlenecks in network traffic or DDS queue management. To improve the publish rate, you can try reducing the dimensions of the render product resolution. This can be done by going to the render product node that is attached to the image publisher */World/ActionGraph\_camera/isaac\_create\_render\_product* and modifying the dimensions before replaying the scene.

### Troubleshooting[#](#troubleshooting "Link to this heading")

If you observe much different publish rates from the target simulation frame rate, try the following:

1. Try running Isaac Sim with factory settings to clear any persistent simulation frame rate settings:

   > ```
   > ./isaac-sim.sh --reset-user
   > ```
2. Check your computer’s CPU usage to identify bottlenecks. If Isaac Sim exhibiting incredibly high usage try running with *Fabric* enabled:

   > ```
   > ./isaac-sim.fabric.sh --reset-user
   > ```
   >
   > Important
   >
   > The above command is experimental and not all functionality of Isaac Sim is supported there. However you might observe better overall performance. You only need to use the `--reset-user` flag the first time running with *Fabric*.

## Summary[#](#summary "Link to this heading")

This tutorial covered:

* Two ways to set the simulation frame rate in Isaac Sim using the Python interface.
* Set different publish rates for various ROS2 publishers in OmniGraph and within the SDG Pipeline.

### Next Steps[#](#next-steps "Link to this heading")

Continue on to the next tutorial in our ROS2 Tutorials series, [ROS 2 Quality of Service (QoS)](tutorial_ros2_qos.html#isaac-sim-app-tutorial-ros2-qos) to learn about setting QoS Profiles for ROS 2 OmniGraph nodes in NVIDIA Isaac Sim.

On this page