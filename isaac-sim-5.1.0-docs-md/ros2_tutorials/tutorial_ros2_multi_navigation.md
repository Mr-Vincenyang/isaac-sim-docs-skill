# Multiple Robot ROS2 Navigation[#](#multiple-robot-ros2-navigation "Link to this heading")

**Support Limitations**

* Multiple Robot ROS2 Navigation with Isaac Sim is fully supported on Linux. On Windows, Multiple Robot ROS2 Navigation with Isaac Sim could potentially produce errors.

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this ROS2 sample, we are demonstrating NVIDIA Isaac Sim integrated with the ROS2 Nav2 stack to perform simultaneous multiple robot navigation.

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Completed [ROS 2 Navigation](tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) for ROS2 Nav2 with a single robot. So that

  > + ROS2 and Nav2 are installed.
  > + ROS2 bridge is enabled.
  > + `ros2_ws` is sourced so that `carter_navigation` and `isaac_ros_navigation_goal` are inside your workspace.

Note

In Windows 10 or 11, depending on your machine’s configuration, RViz2 might not open properly.

### Occupancy Map[#](#occupancy-map "Link to this heading")

We generate the map of both the Hospital and Office environments using the [Occupancy Map Generator extension](../digital_twin/ext_isaacsim_asset_generator_occupancy_map.html#ext-isaacsim-asset-generator-occupancy-map) within NVIDIA Isaac Sim.

Follow the steps depending on what environment you would like to use.

Hospital Environment

1. Go to the Isaac Sim Content browser and click **Isaac Sim>Environments>Hospital**. Search for hospital and drag and drop the **hospital.usd** asset into the scene. Ensure that it is placed at the origin by zero’ing out all the *Translate* components in the Transform Property.
2. At the upper left corner of the viewport, click on **Perspective**. Select **Top** from the dropdown menu. Select the /Hospital prim and press **F** to zoom to selection. Adjust the camera view as needed.
3. Go to **Tools > Robotics > Occupancy Map**.
4. In the Occupancy Map extension, ensure the Origin is set to `X: 0.0, Y: 0.0, Z: 0.0`. For the lower bound, set `Z: 0.1`. For the Upper Bound, set `Z: 0.62`. Keep in mind, the upper bound Z distance has been set to 0.62 meters to match the vertical distance of the Lidar onboard Carter with respect to the ground.
5. Select the Hospital prim in the stage. In the Occupancy Map extension, click on **BOUND SELECTION**. The bounds of the occupancy map should be updated to incorporate the selected Hospital prim.

   > The map parameters should now look similar to the following image:
   >
   > [![Occupancy Map Properties UI Window for the Hospital Environment](../_images/isaac_sample_ros_multiple_robot_nav_1.png)](../_images/isaac_sample_ros_multiple_robot_nav_1.png)
   >
   > A perimeter will be generated and it should resemble this image (Top View):
   >
   > [![Top View of Hospital with Occupancy Map](../_images/isim_5.0_ros_tut_viewport_ros_multiple_robot_nav_occupancy_map.png)](../_images/isim_5.0_ros_tut_viewport_ros_multiple_robot_nav_occupancy_map.png)

Office Environment

1. Go to the Isaac Sim Content browser **Isaac Sim>Environments>Office**. Search for office and drag and drop the **office.usd** asset into the scene. Ensure that it is placed at the origin by zero’ing out all the *Translate* components in the Transform Property.
2. At the upper left corner of the viewport, click on **Perspective**. Select **Top** from the dropdown menu. Select the /Office prim and press **F** to zoom to selection. Adjust the camera view as needed.
3. Go to **Tools > Robotics > Occupancy Map**. In the Occupancy Map extension, set the map parameters to be similar to the following image:

   > [![Occupancy Map Properties UI Window for Office Environment](../_images/isaac_sample_ros_multiple_robot_nav_3.png)](../_images/isaac_sample_ros_multiple_robot_nav_3.png)
   >
   > Keep in mind, the upper bound Z distance has been set to 0.62 meters to match the vertical distance of the Lidar onboard Nova Carter with respect to the ground.
   >
   > A perimeter will be generated, verify that it resembles this image (Top View):
   >
   > [![Top View of Office with Occupancy Map](../_images/isaac_sample_ros_multiple_robot_nav_4.jpg)](../_images/isaac_sample_ros_multiple_robot_nav_4.jpg)

1. After the setup for either environments is complete, click on **CALCULATE** followed by **VISUALIZE IMAGE**. A Visualization popup will appear.
2. For Rotate Image, select 180 degrees and for Coordinate Type select **ROS Occupancy Map Parameters File (YAML)**. Click **RE-GENERATE IMAGE**. Occupancy map parameters formatted to YAML will appear in the field below. Change the image name to your preference. Copy the full text.
3. Create a YAML file for the occupancy map parameters called `carter_hospital_navigation.yaml` and place it in the maps directory, which is located in the sample `carter_navigation` ROS2 package(`carter_navigation/maps/carter_hospital_navigation.yaml`).
4. Insert the previously copied text in the `carter_hospital_navigation.yaml` file.

Note

For the office environment, follow the previous steps however create a YAML file called `carter_office_navigation.yaml` instead.

8. Back in the visualization tab in NVIDIA Isaac Sim, click **Save Image**. Set the same image name as in the map parameters and choose to save in the same directory as the map parameters file.

   > * The final saved image of the Hospital environment will look like the following:
   > [![Sample Occupancy Map generated from hospital stage](../_images/isaac_sample_ros_nav_hospital_map.png)](../_images/isaac_sample_ros_nav_hospital_map.png)
   > * The final saved image of the Office environment will look like the following:
   > [![Sample Occupancy Map generated from office stage](../_images/isaac_sample_ros_nav_office_map.png)](../_images/isaac_sample_ros_nav_office_map.png)

An occupancy map is now ready to be used with Multiple Robot ROS2 Navigation.

## Multiple Robot ROS2 Navigation Setup[#](#multiple-robot-ros2-navigation-setup "Link to this heading")

Open hospital scene by going to **Window > Examples > Robotics Examples**, and then click on the **Robotics Examples** tab and expand the sections on the left hand side and open the example: **ROS2 > Navigation > Multiple Robots > Hospital Scene**.

For details on the ROS2 Navigation setup refer to the [ROS2 Navigation Sample](tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation).

For operating multiple robots in the same environment, namespaces are utilized.
This modifies the rostopic and rosnode names for different ROS2 packages, allowing for multiple instances of the same ROS2 node to run simultaneously.

To publish and receive ROS2 messages under namespaces, the `node_namespace` OmniGraph node found in each of the action graphs under `Nova_Carter_ROS_X` has been set to the corresponding robot names.
The `multiple_robot_carter_navigation_hospital.launch.py` and `multiple_robot_carter_navigation_office.launch.py` launch files found in the sample `carter_navigation` ROS2 package are also configured with the same robot namespaces.

## Running Multiple Robot ROS2 Navigation[#](#running-multiple-robot-ros2-navigation "Link to this heading")

1. Load scenario:

   > * For the hospital environment, go to **Window > Examples > Robotics Examples**, and then click on the **Robotics Examples** tab and expand the sections on the left hand side and open the example: **ROS2 > Navigation > Multiple Robots > Hospital Scene**.
   > * For the Office scenario, go to go to **Window > Examples > Robotics Examples**, and then click on the **Robotics Examples** tab and expand the sections on the left hand side and open the example: **ROS2 > Navigation > Multiple Robots > Office Scene**.
2. Click on **Play** to begin simulation.
3. In a new terminal, run the specific ROS2 launch file to begin Multiple Robot Navigation with the desired environment.

   > Hospital Environment
   >
   > ```
   > ros2 launch carter_navigation multiple_robot_carter_navigation_hospital.launch.py
   > ```
   >
   >
   > Office Environment
   >
   > ```
   > ros2 launch carter_navigation multiple_robot_carter_navigation_office.launch.py
   > ```
   >
   > Three RViz2 windows will be launched. This process can take a few moments to startup.
4. In each RViz2 window, click on the **Map** located in the **Displays** panel to observe the **Topic** name and take note of the robot namespace corresponding to the RViz2 window.
5. Since the positions of each robot is defined in parameter files in `carter_navigation/params/hospital/` or `carter_navigation/params/office/`, the robots should already be properly localized.
6. In the `/carter1` namespaced RViz2 window, click on the **2D Nav Goal** button and then click and drag at the desired location point in the map. The ROS2 Navigation stack will now generate a trajectory and the `/carter1` robot will start moving towards its destination!
7. Repeat the previous step for the `/carter2` and `/carter3` robots.

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_1",
provider:
{ partnerId: 2935771, uiConfId: 46302491 }
});
kalturaPlayer.loadMedia(
{entryId: '1\_j2707m1f'}
);
} catch (e)
{ console.error(e.message) }

Note

The ROS2 Image publisher pipelines are disabled by default to improve performance. To start publishing images, open the \_hawk action graphs found under each of the Nova\_Carter\_ROS prims and enable the \_camera\_render\_product nodes. The ROS Camera publisher nodes, which are downstream of the render product nodes, must be enabled by default and will only start publishing when the render product node is enabled. All sensors and images in Nova Carter are being published with [Sensor Data QoS](https://docs.ros.org/en/rolling/Concepts/Intermediate/About-Quality-of-Service-Settings.html#qos-profiles). If you wish to visualize the images in RViz expand the image tab, navigate to **Topic > Reliability Policy** and change the policy to Best Effort.

### Troubleshooting[#](#troubleshooting "Link to this heading")

This tutorial exhibits high CPU usage. If you observe instances of robots colliding or experiencing localization issues, it’s likely because the Nav2 stack is unable to properly synchronize with sensor data, resulting in missed controller commands.
To improve Nav2 performance:

1. Try enabling the **Publish Full Scan** checkbox accessible through the publish\_front\_3d\_lidar\_scan OmniGraph node found in the ros\_lidars action graph found under each `Nova_Carter_ROS_X` robot.
2. If the previous step still results in issues, also try running Isaac Sim from the terminal using the following command:

   > ```
   > ./isaac-sim.fabric.sh --reset-user
   > ```
   >
   > Important
   >
   > The above command is experimental and not all functionality of Isaac Sim is supported there. However you might observe better overall performance.

### Running in Python Directly[#](#running-in-python-directly "Link to this heading")

Alternatively, to load this sample environment from Python directly, follow the steps outlined [here](tutorial_ros2_python.html#isaac-sim-app-tutorial-ros2-python-multi-navigation).

## Sending Goals Programmatically for Multiple Robots[#](#sending-goals-programmatically-for-multiple-robots "Link to this heading")

Note

The `isaac_ros_navigation_goal` package is fully supported on Linux. On Windows, running this package could potentially produce errors.

The `isaac_ros_navigation_goal` ROS2 package can be used to set goal poses for multiple robots simultaneously. Refer to [Sending Goals Programmatically](tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-nav-goals) to learn about the configurations and parameters of this package.

To send navigation goals to multiple robots simultaneously, setting up node namespaces are required. In a Python launch file, one way to setup namespaces is to provide a value for the `namespace` argument in each node object.

1. Set up the namespace “carter1” by defining the node using the `namespace` argument in `isaac_ros_navigation_goal/launch/isaac_ros_navigation_goal.launch.py`. The node object should be defined as such:

   > ```
   > navigation_goal_node = Node(
   >     name="set_navigation_goal",
   >     package="isaac_ros_navigation_goal",
   >     executable="SetNavigationGoal",
   >     namespace="carter1",
   >     parameters=[
   >         {
   >             "map_yaml_path": map_yaml_file,
   >             "iteration_count": 3,
   >             "goal_generator_type": "RandomGoalGenerator",
   >             "action_server_name": "navigate_to_pose",
   >             "obstacle_search_distance_in_meters": 0.2,
   >             "goal_text_file_path": goal_text_file,
   >             "initial_pose": [0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0],
   >         }
   >     ],
   >     output="screen",
   > )
   > ```
   >
   > Remember to update the map YAML file path and the initial pose of carter1 for either the hospital or office scenario.
   >
   > Note
   >
   > If goal generator type is set to `RandomGoalGenerator` then a goal text file will not be used.
2. Copy and paste the carter1 node declaration (shown in the previous step) twice and modify them for carter2 and carter3 namespaces (uniquely naming each node variable). The map YAML file path can be identical in all three nodes. Make sure to update the initial poses of carter2 and carter3.

   > Note
   >
   > If goal generator type is set to `GoalReader` then a separate goal text file must be created for each namespaced node.
3. Finally at the end of the launch file, add the two newly created nodes in the launch description similar to following:

   > ```
   > return LaunchDescription([
   >     navigation_goal_node,
   >     navigation_goal_node_2,
   >     navigation_goal_node_3
   > ])
   > ```
4. To run the newly modified launch file, use the following command:

   > Important
   >
   > Before running the following command, ensure you have run steps 1 to 4 from [Multiple Robot ROS2 Navigation Setup](#isaac-sim-app-tutorial-ros2-multi-nav-instructions).
   >
   > ```
   > ros2 launch isaac_ros_navigation_goal isaac_ros_navigation_goal.launch.py
   > ```

## Summary[#](#summary "Link to this heading")

In this tutorial, we covered running multiple robots with ROS2 navigation stack.

### Next Steps[#](#next-steps "Link to this heading")

Continue on to the next tutorial in our ROS2 Tutorials series, [ROS 2 Navigation with Block World Generator](tutorial_ros2_navigation_block_world.html#isaac-sim-app-tutorial-ros2-navigation-block-world).

### Further Learning[#](#further-learning "Link to this heading")

* To learn more about Nav2 refer to the website: <https://nav2.org/>
* Standalone Python scripting version: [Multiple Robot ROS 2 Navigation](tutorial_ros2_python.html#isaac-sim-app-tutorial-ros2-python-multi-navigation). With this approach you have the ability to manually control the timestep and rate at which ROS components are published.

On this page