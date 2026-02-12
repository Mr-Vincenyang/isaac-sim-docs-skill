# ROS 2 Generic Publisher and Subscriber[#](#ros-2-generic-publisher-and-subscriber "Link to this heading")

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this tutorial, we will:

* Have a brief discussion on the ROS 2 messages types
* Publish a message of any type to a ROS 2 topic
* Subscribe to a ROS 2 topic of any message type

## Getting Started[#](#getting-started "Link to this heading")

If sourcing ROS 2 is a part of your `.bashrc` then Isaac Sim can be run directly.

**Prerequisite**

* Complete [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros).
* If using multiple systems, set the `FASTRTPS_DEFAULT_PROFILES_FILE` environment variable as per instructions in [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros) before launching Isaac Sim, as well as any terminal where ROS messages will be sent or received, and ROS 2 Extension is enabled.

## ROS 2 Messages Types[#](#ros-2-messages-types "Link to this heading")

One of the main styles of communication interfaces of ROS 2 is the topic. Its use is oriented to send/receive messages of continuous data streams like robot state (`nav_msgs/msg/Odometry`), sensors (e.g: `sensor_msgs/msg/Imu`), among others.

You can list the available message types (for topics), for the current sourced ROS 2 distro (and workspace), using the following command in a new ROS2-sourced terminal:

```
ros2 interface list --only-msgs
```

## Generic Publisher[#](#generic-publisher "Link to this heading")

**Basic Methodology:**

1. Go to **Window > Graph Editors > Action Graph** to create an Action Graph.
2. Add (and connect) the following OmniGraph nodes into the Action Graph:

> * **On Playback Tick** node to execute other graph nodes every simulation frame.
> * **ROS2 Context** node to create a context using either the given Domain ID or the `ROS_DOMAIN_ID` environment variable.
> * **ROS2 Publisher** node to publish a message of any type to a ROS 2 topic.
>
>   > [![ROS2 Publisher](../_images/tutorial_ros2_publisher.png)](../_images/tutorial_ros2_publisher.png)

3. Define, in the node **Property** panel, the message type following the next pattern: `messagePackage / messageSubfolder / messageName`. When a valid (existing) message type is defined, the node will reconfigure its input attributes in order to set the values to be published.

   > Note
   >
   > The node input attributes reconfiguration in OmniGraph follows the next rules:
   >
   > * Fields of ROS 2 type embedded message (for example, `std_msgs/Header header`) are un-rolled in new attributes.
   > * Fields of ROS 2 type array of embedded message (for example, `geometry_msgs/Point32[] points`) are treated as a unique attribute of type token array. Each token is encoded as JSON.
   >
   > Hint
   >
   > It is not necessary to play the simulation to (re)configure the node’s input attributes for different message types.
   >
   > Example of the node input attributes reconfiguration for different message types:
   >
   > [![Example of node reconfiguration for different message types](../_images/tutorial_ros2_publisher_message_types.png)](../_images/tutorial_ros2_publisher_message_types.png)
4. Connect outputs from other nodes or set values in the **Property** panel to the inputs to populate the data to be published.
5. Play the simulation to start publishing.

### Example: Publish Joint States[#](#example-publish-joint-states "Link to this heading")

The following example shows how to publish to the topic `/joint_states`, using a the ROS 2 message type `sensor_msgs/msgs/JointState`, the joint states (positions, velocities and efforts) of a robot using the generic ROS2 Publisher node.

1. In a new stage, load the Franka robot using the Robotics Examples browser by going to **Window > Examples > Robotics Examples**. Then click on the **Robotics Examples** tab and expand the sections on the left hand side and open the example: **Import Robots > Franka URDF**. Then click on **LOAD** and *CONFIGURE*, in the **Import Franka** window, to load the environment and configure the robot.
2. Go to **Window > Graph Editors > Action Graph** to create an Action Graph and add, connect and configure the following OmniGraph nodes into the Action Graph:

> * **On Playback Tick** node to execute other graph nodes every simulation frame.
> * **Isaac Read Simulation Time** node to retrieve current simulation time. Note: By default the simulation time increases monotonically, meaning regardless of whether simulation is stopped and re-played, the time will continue incrementing. This is mainly to prevent issues that might arise with the time jumping back when simulation resets. You can set `resetOnStop` to True if you would like the clock to start from 0 every time simulation is reset.
> * **Isaac Time Splitter** node to split the current simulation time to fill the ROS 2 `std_msgs/Header header` message timestamp (expressed as seconds and nanoseconds).
> * **Articulation State** node to get the robot articulation states (joint positions, velocities and efforts) to fill the `sensor_msgs/msgs/JointState` message.
> * **ROS2 Context** node to create a context using either the given Domain ID or the `ROS_DOMAIN_ID` environment variable.
> * **ROS2 Publisher** node to publish a message of any type to a ROS 2 topic.
>
>   > [![Publish the joint states of a robot](../_images/tutorial_ros2_publisher_example_joint_states.png)](../_images/tutorial_ros2_publisher_example_joint_states.png)
>   >
>   > Parameters:
>   >
>   > | Node | Input field | Value |
>   > | --- | --- | --- |
>   > | ROS2 Publisher | messagePackage | sensor\_msgs |
>   > | messageName | JointState |
>   > | topicName | joint\_states |
>   > | Articulation State | targetPrim | /panda |

1. Play the simulation to start publishing and click on **MOVE**, in the **Import Franka** window, to move the robot.
2. Use the following command in a new ROS2-sourced terminal to observe the published messages:

   > ```
   > ros2 topic echo /joint_states
   > ```

### Example: Publish Object Pose[#](#example-publish-object-pose "Link to this heading")

The following example shows how to publish to the topic `/object_pose`, using a the ROS 2 message type `geometry_msgs/msgs/Pose`, the pose of an object using the generic ROS2 Publisher node.

1. In a new stage, create an object (Cube) using the **Create > Shape > Cube** menu. Then select the Cube (`/World/Cube`) and right click **Add > Physics > Rigid Body with Colliders Preset** to enable free-fall.
2. Go to **Window > Graph Editors > Action Graph** to create an Action Graph and add, connect and configure the following OmniGraph nodes into the Action Graph:

> * **On Playback Tick** node to execute other graph nodes every simulation frame.
> * **Read Prim Attribute** node to get a specific prim attribute values.
> * **Break 3-Vector** node for individual access to the components of a three-component vector.
> * **ROS2 Context** node to create a context using either the given Domain ID or the `ROS_DOMAIN_ID` environment variable.
> * **ROS2 Publisher** node to publish a message of any type to a ROS 2 topic.
>
>   > [![Publish the pose of an object](../_images/tutorial_ros2_publisher_example_object_pose.png)](../_images/tutorial_ros2_publisher_example_object_pose.png)
>   >
>   > Parameters:
>   >
>   > | Node | Input field | Value |
>   > | --- | --- | --- |
>   > | ROS2 Publisher | messagePackage | geometry\_msgs |
>   > | messageName | Pose |
>   > | topicName | object\_pose |
>   > | Read Prim Attribute (upper node) | Prim | /World/Cube |
>   > | Attribute Name | xformOp:translate |
>   > | Read Prim Attribute (lower node) | Prim | /World/Cube |
>   > | Attribute Name | xformOp:orient |

1. Play the simulation to start publishing.
2. Use the following command in a new ROS2-sourced terminal to observe the published messages:

   > ```
   > ros2 topic echo /object_pose
   > ```

## Generic Subscriber[#](#generic-subscriber "Link to this heading")

**Basic Methodology:**

1. Go to **Window > Graph Editors > Action Graph** to create an Action Graph.
2. Add (and connect) the following OmniGraph nodes into the Action Graph:

> * **On Playback Tick** node to execute other graph nodes every simulation frame.
> * **ROS2 Context** node to create a context using either the given Domain ID or the `ROS_DOMAIN_ID` environment variable.
> * **ROS2 Subscriber** node to subscribe to a ROS 2 topic of any message type.
>
>   > [![ROS2 Subscriber](../_images/tutorial_ros2_subscriber.png)](../_images/tutorial_ros2_subscriber.png)

3. Define, in the node **Property** panel, the message type following the next pattern: `messagePackage / messageSubfolder / messageName`. When a valid (existing) message type is defined, the node will reconfigure its output attributes in order to get the subscription values.

   > Note
   >
   > The node output attributes reconfiguration in OmniGraph follows the next rules:
   >
   > * Fields of ROS 2 type embedded message (for example, `std_msgs/Header header`) are un-rolled in new attributes.
   > * Fields of ROS 2 type array of embedded message (for example, `geometry_msgs/Point32[] points`) are treated as a unique attribute of type token array. Each token is encoded as JSON.
   >
   > Hint
   >
   > It is not necessary to play the simulation to (re)configure the node’s output attributes for different message types.
   >
   > Example of the node output attributes reconfiguration for different message types:
   >
   > [![Example of node reconfiguration for different message types](../_images/tutorial_ros2_subscriber_message_types.png)](../_images/tutorial_ros2_subscriber_message_types.png)
4. Connect the node outputs to the inputs of other nodes to consume the received data.
5. Play the simulation to get subscriptions when they are available in the ROS 2 environment.

### Example: Subscribe to Object Pose[#](#example-subscribe-to-object-pose "Link to this heading")

The following example shows how to create a subscription to the topic `/object_pose`, with the ROS 2 message type `geometry_msgs/msgs/Pose`, to teleport an object to the received pose using the generic ROS2 Subscriber node.

1. In a new stage, create an object (Cube) using the **Create > Shape > Cube** menu.
2. Go to **Window > Graph Editors > Action Graph** to create an Action Graph and add, connect, and configure the following OmniGraph nodes into the Action Graph:

> * **On Playback Tick** node to execute other graph nodes every simulation frame.
> * **Write Prim Attribute** node to set a specific prim attribute values.
> * **Make 3-Vector** node to create a three-component vector from individual components.
> * **ROS2 Context** node to create a context using either the given Domain ID or the `ROS_DOMAIN_ID` environment variable.
> * **ROS2 Subscriber** node to subscribe to a ROS 2 topic of any message type.
>
>   > [![Subscribe to the pose of an object](../_images/tutorial_ros2_subscriber_example.png)](../_images/tutorial_ros2_subscriber_example.png)
>   >
>   > Parameters:
>   >
>   > | Node | Input field | Value |
>   > | --- | --- | --- |
>   > | ROS2 Subscriber | messagePackage | geometry\_msgs |
>   > | messageName | Pose |
>   > | topicName | object\_pose |
>   > | Write Prim Attribute (upper node) | Prim | /World/Cube |
>   > | Attribute Name | xformOp:translate |
>   > | Write Prim Attribute (lower node) | Prim | /World/Cube |
>   > | Attribute Name | xformOp:orient |

1. Play the simulation to get subscriptions when they are available in the ROS 2 environment.
2. Use the following command in a new ROS2-sourced terminal to teleport the object in Isaac Sim to the specified pose:

   > ```
   > ros2 topic pub -1 /object_pose geometry_msgs/msg/Pose "{position: {x: 1, y: 2, z: 3}, orientation: {x: 0.4619398, y: 0.1913417, z: 0.4619398, w: 0.7325378}}"
   > ```

## Summary[#](#summary "Link to this heading")

In this tutorial we learned how to publish any available message type to a ROS 2 topic as well as how to subscribe to a ROS 2 topic of any available message type.

### Next Steps[#](#next-steps "Link to this heading")

Continue on to the next tutorial in our ROS2 Tutorials series, [ROS 2 Generic Server and Client](tutorial_ros2_generic_server_client.html#isaac-sim-app-tutorial-ros2-generic-server-client) to learn how to operate any ROS 2 servers from Isaac Sim.

On this page