# ROS 2 Quality of Service (QoS)[#](#ros-2-quality-of-service-qos "Link to this heading")

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this tutorial, you:

* Set Quality of Service (QoS) for all ROS2 OmniGraph nodes.
* Create a preset generic ROS2 publisher Action Graph.
* Set a static ROS2 publisher by setting a QoS Profile.

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Completed [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros) so that the necessary environment variables are set and sourced before launching NVIDIA Isaac Sim, and ROS2 extension is enabled.
* Read about [Quality of Service settings](./https://docs.ros.org/en/humble/Concepts/Intermediate/About-Quality-of-Service-Settings.md).

Note

The ROS2 QoS Profile OmniGraph node has a known issue: it is unable to save custom profiles in USD unless you first set the createProfile input to “Custom” before modifying any other fields.

## Setting QoS Profile for ROS 2 OmniGraph Nodes[#](#setting-qos-profile-for-ros-2-omnigraph-short-nodes "Link to this heading")

1. Open a new stage.
2. Go to **Tools > Robotics > ROS 2 OmniGraphs > Generic Publisher**. For **Generic Publisher Graph**, select **Publish String**. Click **OK**.
3. Expand the newly created *Graph* prim. Select **ROS\_GenericPub**, right click and choose **Open Graph**.

   > All ROS 2 OmniGraph nodes such as the ROS2 Publisher include a *qosProfile* string input. This input is formatted as a JSON string. An example of the JSON string for the default QoS settings for publishers and subscriptions is shown below.
   >
   > > ```
   > > {
   > >     "history": "keepLast",
   > >     "depth": 10,
   > >     "reliability": "reliable",
   > >     "durability": "volatile",
   > >     "deadline": 0.0,
   > >     "lifespan": 0.0,
   > >     "liveliness": "systemDefault",
   > >     "leaseDuration": 0.0
   > > }
   > > ```
   >
   > *depth* must be set as positive integer while *deadline*, *lifespan*, and *leaseDuration* must be set as floats in order for the JSON string to be valid.
   >
   > While you can directly set the *qosProfile* input of any ROS 2 OmniGraph node with a valid JSON string, you can also use the *ROS2 QoS Profile* node to automatically generate this string and connect its output to multiple ROS 2 publisher or subscriber nodes.
4. In the Action Graph window, add the *ROS2 QoS Profile* node and connect as shown below. The *createProfile* input contains multiple [preset QoS profiles](https://docs.ros.org/en/humble/Concepts/Intermediate/About-Quality-of-Service-Settings.html#qos-profiles). The other inputs are QoS policies, which can be individually set to create a custom QoS profile.

   > [![ROS2 QoS Graph](../_images/isaac_tutorial_ros2_qos_connect.png)](../_images/isaac_tutorial_ros2_qos_connect.png)
5. Set *createProfile* to *Sensor Data* and then click **Play** to start simulation.

   > Note
   >
   > If the UI doesn’t update with new values, you might have to click outside of the node and then click on it again.
6. In a ROS2-sourced terminal, run the following command to retrieve the QoS settings for the topic.

   > ```
   > ros2 topic info /topic -v
   > ```
   >
   > The output for QoS Profile should match the ones defined from Isaac Sim.
   >
   > > Note
   > >
   > > By default Fast DDS (formerly Fast RTPS) does not store depth so depth policy might appear as UNKNOWN. Try running Isaac Sim and ROS2 nodes using [Cyclone DDS](../installation/install_ros.html#isaac-sim-app-install-cyclonedds) to retrieve depth info. If depth policy still appears as UNKNOWN after switching to Cyclone DDS, this might be related to your hardware configuration.

### Creating Static Publishers[#](#creating-static-publishers "Link to this heading")

This section assumes you have already completed the above section.

Static publishers can be useful when you publish a message exactly once but need the same message to be available regardless of how many subscribers connect to the topic.

1. Modify the Action Graph from earlier by adding in the *On Stage Event* and *Countdown* OmniGraph nodes as shown below:

   > [![ROS2 QoS Static node Graph](../_images/isaac_tutorial_ros2_qos_static_connect.png)](../_images/isaac_tutorial_ros2_qos_static_connect.png)
   > * For the *On Stage Event* set the *eventName* to *Simulation Start Play*.
   > * For the *Countdown* node, set the *duration* to 3 and *period* to 1. This will tick the *ROS2 Publisher* node 3 times after simulation is played. For the *ROS2 Publisher* node, the first 2 frames are used for setup and the 3rd frame publishes a message.
2. Select the *ROS2 QoS Profile* node and set *createProfile* to *Default for publisher/subscribers*.
3. Then, set *depth* policy to 1 and *durability* policy to *transientLocal*.
4. Hit **Play** to start simulation.
5. In a new ROS2-sourced terminal run the command once to view the static message:

   > ```
   > ros2 topic echo /topic
   > ```
6. In another ROS2-sourced terminal repeat step 5 and notice the static message appear again for this second subscriber.

## Summary[#](#summary "Link to this heading")

This tutorial covered:

* QoS Profile Node.
* Setting Quality of Service (QoS) for all ROS2 OmniGraph nodes.
* Setting a static ROS2 publisher using a custom QoS Profile.

### Next Steps[#](#next-steps "Link to this heading")

Continue on to the next tutorial in our ROS2 Tutorials series, [ROS2 Joint Control: Extension Python Scripting](tutorial_ros2_manipulation.html#isaac-sim-app-tutorial-ros2-manipulation) to learn how to move a manipulator using direct joint control and retrieve joint states.

On this page