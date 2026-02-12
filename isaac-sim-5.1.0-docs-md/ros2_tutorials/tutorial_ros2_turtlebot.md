# URDF Import: Turtlebot[#](#urdf-import-turtlebot "Link to this heading")

NVIDIA Isaac Sim has several tools to facilitate integration with ROS systems. There is the ROS2 bridge, a method to import URDF, and much more. This tutorial series gives examples of how to use these tools.

## Learning Objectives[#](#learning-objectives "Link to this heading")

In this example, you setup up a [Turtlebot3](https://emanual.robotis.com/docs/en/platform/turtlebot3/overview) in Isaac Sim and enable it to drive around.

If you already have a robot with rigged joints and properties in USD format, and you want to jump straight into using our ROS 2 bridge, go to the next tutorial in the series [Driving TurtleBot using ROS 2 Messages](tutorial_ros2_drive_turtlebot.html#isaac-sim-app-tutorial-ros2-drive-turtlebot).

## Getting Started[#](#getting-started "Link to this heading")

**Prerequisite**

* Completed [ROS 2 Installation](../installation/install_ros.html#isaac-sim-app-install-ros) so that ROS 2 is available, the ROS 2 extension is enabled, and necessary environment variables are set.
* Basic understanding of ROS workspaces.
* Install xacro using the following command:

  ```
  sudo apt install ros-$ROS_DISTRO-xacro
  ```

## Importing TurtleBot URDF[#](#importing-turtlebot-urdf "Link to this heading")

* In a ROS-source terminal, clone the Turtlebot3’s description package if you haven’t done so already.

  > ```
  > git clone -b $ROS_DISTRO https://github.com/ROBOTIS-GIT/turtlebot3.git turtlebot3
  > ```
* Locate the URDF file for Turtlebot3 Burger in `turtlebot3/turtlebot3_description/urdf/turtlebot3_burger.urdf` and navigate to that directory.

  > ```
  > cd turtlebot3/turtlebot3_description/urdf
  > ```
* In the same terminal, pre-process the URDF file to manually remove the namespace arguments values and save to the `tb3_burger_processed.urdf` file:

  > ```
  > namespace=""
  > xacro ./turtlebot3_burger.urdf "namespace:=${namespace:+$namespace/}" > tb3_burger_processed.urdf
  > ```

1. For the purpose of this tutorial series, use an Isaac environment, later you can import the robot into any environment of your choosing. Open the environment by going to the Isaac Sim Content browser and click **Isaac Sim/Environments/Simple\_Room/simple\_room.usd**. If you do not want to use the provided environment, make sure there is a *GroundPlane* and a *PhysicsScene* to your environment. Both can be found in **Create > Physics**. You might also need some lighting, play with the various types of lighting in **Create > Light** to get the desired effect.
2. On a new stage, drag the `simple_room.usd` onto the stage, and place it at the origin by zero out all the *Translate* components in the **Transform Property**. You many need to zoom in a bit to observe the table inside the room.
3. Click **File > Import**, then locate the URDF file and select it.
4. In the prompt window, select **Referenced Model**. Inside the **Links** section, set to *Moveable Base*. Because this is a mobile robot, change targets of **wheel\_left\_joint** and **wheel\_right\_joint** to *Velocity* under the **Joints & Drives** section so that wheels can be properly driven later.
5. Verify that the configuration of the robot matches the following:

   > [![../_images/isim_5.1_ros_tut_gui_tb_urdf_import.png](../_images/isim_5.1_ros_tut_gui_tb_urdf_import.png)](../_images/isim_5.1_ros_tut_gui_tb_urdf_import.png)
6. Click **Import**.
7. After the asset is imported into Isaac Sim, a copy of the `.usd` version of the asset will be automatically saved. You can specify the folder where you want to save the asset in **USD Output**, if it’s different than the folder that the `.urdf` file is located in. A folder name matching the `.urdf` file will be created in the specified directory, and the `.usd` file will be inside the newly created folder.
8. When the Turtlebot is first imported, it will be on the table. Place it just above the floor of the room using the gizmo.
9. Press **Play** and you validate that you observe the Turtlebot fall onto the floor.

   > [![../_images/isim_5.1_ros_tut_gui_tb_urdf_import_2.png](../_images/isim_5.1_ros_tut_gui_tb_urdf_import_2.png)](../_images/isim_5.1_ros_tut_gui_tb_urdf_import_2.png)

### Tune the Robot[#](#tune-the-robot "Link to this heading")

Importing the URDF automatically imports material, physical, and joint properties whenever it is available and has matching categories in NVIDIA Isaac Sim. However, in cases there are no available or matching categories, or if the units are different between the two systems, what gets automatically filled in might not be accurate and changes the robot’s behavior. Here are some properties that can be tuned to correct the robot’s behavior.

**Frictional Properties**

If your robot’s wheels are slipping, try changing the friction coefficients of the wheels and potentially the ground as well following steps in [Tutorial 2: Assemble a Simple Robot](../robot_setup_tutorials/tutorial_intro_assemble_robot.html#isaac-sim-app-tutorial-intro-assemble-robot).

**Physical Properties**

If no explicit mass or inertial properties are given, the physics engine will estimate them from the geometry mesh. To update the mass and inertial properties, find the prim that contains the rigid body for the given link. You can verify this by finding **Physics > Rigid Body** under its property tab. If it already has a “Mass” category under its **Physics** property tab, modify them accordingly. If there isn’t already a “Mass” category, you can add it by clicking on the **+Add** button on top of the Property tab, and select **Physics > Mass**.

**Joint Properties**

If your robot is oscillating at the joint or moving too slow, take a look at the stiffness and damping parameters for the joints. High stiffness makes the joints snap faster and harder to the desire target, and higher damping smooths but also slows down the joint’s movement to target. For pure position drives, set relatively high stiffness and low damping. For velocity drives, stiffness must be set to zero with a non-zero damping.

1. For this Turtlebot robot, try setting the Damping to a value of `10000000.0` and Stiffness to a value of `0.0`.

Note

When URDF importing finishes, the robot that appears on stage is usually loaded as a [reference](https://docs.omniverse.nvidia.com/utilities/latest/common/glossary-of-terms.html#term-Reference "(in Omniverse Utilities)"). This can be confirmed by an orange or blue arrow on the robot prim on the stage tree [![eyecon](../_images/isaac_reference_eyecon.png)](../_images/isaac_reference_eyecon.png). If you have problem changing the parameters and saving them, you can edit the original USD file that the reference is pointing to instead. To find the file path to the original USD file navigate to the property tab and go to **References** > **Asset Path**.

## Summary[#](#summary "Link to this heading")

This tutorial covered the following topics:

1. URDF import
2. Tuning the robot parameters

### Next Steps[#](#next-steps "Link to this heading")

Continue on to the next tutorial in our ROS Tutorials series, [Driving TurtleBot using ROS 2 Messages](tutorial_ros2_drive_turtlebot.html#isaac-sim-app-tutorial-ros2-drive-turtlebot), to learn how to add OmniGraph nodes to move the robot, and ROS2 bridge nodes to connect to the ROS network.

### Further Learning[#](#further-learning "Link to this heading")

* More details [URDF Importer Extension](../importer_exporter/ext_isaacsim_asset_importer_urdf.html#isaac-sim-urdf-importer).
* More details on world building [Tutorial 3: Articulate a Basic Robot](../robot_setup_tutorials/tutorial_gui_simple_robot.html#isaac-sim-app-tutorial-gui-simple-robot).
* More details about [Gain Tuner Extension](../robot_setup/ext_isaacsim_robot_setup_gain_tuner.html#isaac-gain-tuner) and [Physics Inspector](../physics/joint_inspector.html#isaac-sim-physics-joint-inspector).

On this page