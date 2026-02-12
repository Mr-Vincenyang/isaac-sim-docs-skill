# Driving TurtleBot using ROS 2 Messages[#](#driving-turtlebot-using-ros-2-messages "Link to this heading")

The ROS 2 bridge comes with a few popular rostopics that are packaged for ease of use. Here the focus is on the procedures for using them.

The steps to connect NVIDIA Isaac Sim to ROS can be done:

* using the UI
* scripting inside the extension workflow
* scripting inside the standalone Python workflow

Refer to [Workflows](../introduction/workflows.html#isaac-sim-app-tutorial-intro-workflows) for details of different workflows. The UI method using existing Omnigraph nodes is demonstrated. Introductions to other methods are listed in the [Further Learning](#isaac-sim-app-tutorial-ros2-drive-turtlebot-further-reading) section.

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this example, you enable a [Turtlebot3](https://emanual.robotis.com/docs/en/platform/turtlebot3/overview) to drive around and subscribe to a twist message through the ROS network. You learn to:

* Add controllers to Turtlebot3
* Introduce the ROS 2 bridge and ROS OmniGraph (OG) nodes
* Setup the robot to be driven by a ROS2 Twist message

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Having a rigged Turtlebot, or completed [URDF Import: Turtlebot](tutorial_ros2_turtlebot.html#isaac-sim-app-tutorial-ros2-turtlebot).
* Completed [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros), so that the necessary environment variables are set and sourced before launching NVIDIA Isaac Sim and the ROS2 extension is enabled.

## Main Concepts[#](#main-concepts "Link to this heading")

### Driving the Robot[#](#driving-the-robot "Link to this heading")

At the end of [URDF Import: Turtlebot](tutorial_ros2_turtlebot.html#isaac-sim-app-tutorial-ros2-turtlebot), the robot has drivable joints, and when given a target position or velocity, it can move the joints to match the targets. Typically, you want to control the vehicle speed and not the individual wheel speed. Therefore, add the appropriate controllers. For Turtlebot3, a wheeled-robot with two wheels, the nodes needed are `Differential Controller` and `Articulation Controller`. The `Differential Controller` node convert vehicle speed to wheel speed, and the `Articulation Controller` node sends the commands to the joint drives.

For more instructions on how to connect nodes, refer to [Isaac Sim Omnigraph Tutorial](../omnigraph/omnigraph_tutorial.html#isaac-sim-app-tutorial-gui-omnigraph).

### Connecting to ROS2[#](#connecting-to-ros2 "Link to this heading")

As part of our ROS2 bridge, there are nodes that are subscribers and publisher of specific messages, some utility nodes such as keeping track of simulation time and context ID. You will also find “Helper Nodes”, which are gateways to more complex OmniGraphs that we abstract away from users.

To establish a ROS2 bridge for a specific topic, the steps can be generalized to the following:

* open an action graph
* add the OG nodes relevant to the desired ROS 2 topics
* modify any properties as needed
* connect the data pipeline

The ROS2 publisher nodes are where NVIDIA Isaac Sim data gets packaged into ROS messages and sent out to the ROS network, and subscriber nodes are where ROS2 messages are received and allocated to the corresponding NVIDIA Isaac Sim parameters. So to use them, you must pipe in and out the necessary data, as directed by the properties of each node. If you need to publish or subscribe to messages beyond the ones that are provided, review [Custom Python Nodes](../omnigraph/omnigraph_custom_python_nodes.html#isaac-sim-app-omnigraph-custom-python-nodes), or [Custom C++ Nodes](../omnigraph/omnigraph_custom_cpp_nodes.html#isaac-sim-app-tutorial-advanced-omnigraph-custom-cpp-nodes) for ways to integrate custom OmniGraph nodes.

## Putting It Together[#](#putting-it-together "Link to this heading")

### Building the Graph[#](#building-the-graph "Link to this heading")

1. Open Visual Scripting: **Window > Graph Editors > Action Graph**. An **Action Graph** window will appear on the bottom, you can dock it wherever convenient.
2. Click on the **New Action Graph** icon in middle of the **Action Graph** window.
3. Inside the **Action Graph** window, there is a panel on the left hand side with all the OmniGraph Nodes (or OG nodes). All ROS2 related OG nodes are listed under *Isaac Ros2*. You can also search for nodes by name. To place a node into the graph, drag it from the node list into the graph window.
4. Build a graph that matches the one below.

[![Turtlebot Graph](../_images/isim_4.5_ros_tut_gui_ros2_turtlebot_graph.png)](../_images/isim_4.5_ros_tut_gui_ros2_turtlebot_graph.png)

[![Make Array OG Node](../_images/isim_4.5_ros_tut_gui_turtlebot_make_array.png)](../_images/isim_4.5_ros_tut_gui_turtlebot_make_array.png)

### Graph Explained[#](#graph-explained "Link to this heading")

* **On Playback Tick Node**: Producing a tick when simulation is “Playing”. Nodes that receives ticks from this node will execute their compute functions every simulation step.
* **ROS2 Context Node**: ROS2 uses DDS for its middleware communication. DDS uses [Domain ID](./https://docs.ros.org/en/humble/Concepts/Intermediate/About-Domain-ID.md) to allow for different logical networks operate independently even though they share a physical network. ROS 2 nodes on the same domain can freely discover and send messages to each other, while ROS 2 nodes on different domains cannot. ROS2 context node creates a context with a given Domain ID. It is set to 0 by default. If Use Domain ID Env Var is checked, it will import the `ROS_DOMAIN_ID` from the environment in which you launched the current instance of Isaac Sim.
* **ROS2 Subscribe Twist Node**: Subscribing to a Twist message. Specify the ROS 2 topic’s name `/cmd_vel` in the *topicName* field in its Property Tab.

  > + The subscriber nodes often have a *Exec Out* field. This act similar to a tick and will send a signal when a message is received by the subscriber. In this case, the differential controller must be ticked each frame regardless of when a new command arrives. Therefore, for this situation, the Differential Node’s *Exec In* is ticked by the output of the *On Playback Tick* node rather than the subscriber node.
* **Scale To/From Stage Unit Node**: Convert assets or inputs to stage unit.
* **Break 3-Vector Node**: The output of the Twist subscriber node is linear and angular velocities, both 3-dimensional vectors. But the input of the differential controller node only takes a forward velocity and rotation velocity in z-axis, therefore you must decompose the array and extract the corresponding elements before feeding them into the differential controller node.
* **Differential Controller Node**: This node receives desired vehicle speed and calculates the wheel speed of the robot. It needs the wheel radius and distance between the wheels to make that calculation. It can also receive optional speed limit parameters to cap off wheel speed. Type in the property tab the wheel radius, the distance between the wheels, and the maximum linear speed for the vehicle as seen in table below to match the Turtlebot.

  > | Field | Value |
  > | --- | --- |
  > | Max Angular Speed | 1.0 |
  > | Max Linear Speed | 0.22 |
  > | Wheel Distance | 0.16 |
  > | Wheel Radius | 0.025 |
* **Articulation Controller Node**: This node is assigned to a target robot, then takes in the names or the indices of the joints that needs to be moved, and move them by the commands given in *Position Commands*, *Velocity Commands*, or *Effort Commands*.

  > + The Articulation Controller node is ticked by *On Playback Tick*. So that if no new Twist message arrives, it will continue to execute whatever command it had received before.
  > 1. To assign the *Articulation Controller* node’s target to be the Turtlebot. In the property tab, click on *Add Target* and search for the Turtlebot prim in the popup box. Make sure the robot prim you select is also where the Articulation Root API is applied. Sometimes it is the robot’s parent prim. But often times for mobile robots, it is the chassis prim instead. If you imported the URDF following our previous tutorial, the Articulation Root API can be found on `/World/turtlebot3_burger/base_footprint`. More about Articulation API can be found in [Add Articulation](../robot_setup_tutorials/tutorial_gui_simple_robot.html#isaac-sim-app-tutorial-gui-simple-robot-articulation). If the articulation root is set on the base\_footprint prim, remove the articulation root property from `/World/turtlebot3_burger/base_footprint` and [add the articulation root property](../robot_setup_tutorials/tutorial_gui_simple_robot.html#isaac-sim-app-tutorial-gui-simple-robot-articulation) on the main robot prim of `/World/turtlebot3_burger`.
  > 2. To put the names of the wheel joints in an array format, type in the names of the wheel joints inside each of the **Constant Token** nodes, and feed the array of the names into the **Make Array** Node. The names of the joints for the Turtlebot are `wheel_left_joint` and `wheel_right_joint`.
  > + Do not put the names in *Constant String* node, because OmniGraph does not have a string-array data type. If strings are needed in an array format, to be used by a node, it must be *token* type.

### Verifying ROS Connections[#](#verifying-ros-connections "Link to this heading")

1. Press **Play** to start ticking the graph and the physics simulation.
2. In a separate ROS-sourced terminal, check that the associated ROS 2 topics exist with `ros2 topic list`. Verify that `/cmd_vel` is listed in along with `/rosout` and `/parameter_events`.
3. Now a twist message can be published to the `/cmd_vel` topic to control the robot. Let’s drive it forward with the command:

   > ```
   > ros2 topic pub /cmd_vel geometry_msgs/Twist "{'linear': {'x': 0.2, 'y': 0.0, 'z': 0.0}, 'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}}"
   > ```
4. To stop the robot from moving, publish a zero velocity command:

   > ```
   > ros2 topic pub /cmd_vel geometry_msgs/Twist "{'linear': {'x': 0.0, 'y': 0.0, 'z': 0.0}, 'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}}"
   > ```
5. To make it easier for us to move the Turtlebot around, install the `teleop_twist_keyboard` by running the following command:

   > ```
   > sudo apt-get install ros-$ROS_DISTRO-teleop-twist-keyboard
   > ```
   >
   > Enable driving, using the keyboard, by running:
   >
   > ```
   > ros2 run teleop_twist_keyboard teleop_twist_keyboard
   > ```

### Troubleshooting[#](#troubleshooting "Link to this heading")

Make sure your robot is on the ground. The table has a different property therefore making it hard for the robot to move on it. To change properties of either the ground or the wheels, go to [Tutorial 3: Articulate a Basic Robot](../robot_setup_tutorials/tutorial_gui_simple_robot.html#isaac-sim-app-tutorial-gui-simple-robot).

## Summary[#](#summary "Link to this heading")

This tutorial covered the following topics:

1. Drive the robot using the Differential Controller and the Articulation Controller
2. Introduction to ROS 2 Bridge OmniGraph nodes
3. Subscribing to a ROS2 Twist message

### Next Steps[#](#next-steps "Link to this heading")

* Continue on to the next tutorial in our ROS2 Tutorials series, [ROS 2 Clock](tutorial_ros2_clock.html#isaac-sim-app-tutorial-ros2-clock) to learn to setup ROS2 Clock publishers and subscribers with NVIDIA Isaac Sim.

### Further Learning[#](#further-learning "Link to this heading")

* Scripting inside the extension workflow is introduced in [ROS2 Joint Control: Extension Python Scripting](tutorial_ros2_manipulation.html#isaac-sim-app-tutorial-ros2-manipulation).
* Scripting using the standalone Python workflow is introduced in [ROS 2 Bridge in Standalone Workflow](tutorial_ros2_python.html#isaac-sim-app-tutorial-ros2-python)
* Scripting OmniGraph nodes is introduced in [OmniGraph via Python Scripting Tutorial](../omnigraph/omnigraph_scripting.html#isaac-sim-app-tutorial-advanced-omnigraph-scripting).
* Building custom Omnigraph Python nodes is introduced in [Custom Python Nodes](../omnigraph/omnigraph_custom_python_nodes.html#isaac-sim-app-omnigraph-custom-python-nodes)
* Building custom Omnigraph C++ nodes is introduced in [Custom C++ Nodes](../omnigraph/omnigraph_custom_cpp_nodes.html#isaac-sim-app-tutorial-advanced-omnigraph-custom-cpp-nodes)

On this page