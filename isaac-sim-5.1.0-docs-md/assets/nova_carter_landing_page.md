# Nova Carter[#](#nova-carter "Link to this heading")

Powered by the [Nova Orin™](https://developer.nvidia.com/isaac/nova-orin) sensor and compute architecture, Nova Carter is a complete robotics development platform that accelerates the development and deployment of next-generation Autonomous Mobile Robots (AMRs).

Nova Carter is being used as a reference platform for both Isaac AMR and Isaac ROS software, enabling real-world and simulation-based development. Nova Carter robots may be purchased from [Segway Robotics](https://robotics.segway.com/nova-carter).

The robot features the full Nova Orin sensor set, including four Leopard Imaging Hawk stereo cameras, four Leopard Imaging Owl fisheye cameras, IMUs, two 2D RPLidars, and one XT-32 3D Lidar. The robot digital twins with the cameras, Lidars, and IMU sensors are simulated in NVIDIA Isaac Sim and connected to the ROS 2 bridge for different robotics applications.

## Assets[#](#assets "Link to this heading")

### Nova Carter[#](#id1 "Link to this heading")

The Nova Carter assets can be found on nucleus after NVIDIA Isaac Sim is installed, the Nova Carter assets are in the `/Isaac/Robots/NVIDIA/NovaCarter` folder, the ROS 2 assets are in the `/Isaac/Samples` folder, and the sample environments are in the `/Isaac/Sampls/ROS2/Scenarios/` folder.

[![Nova Carter](../_images/isim_4.5_full_ref_viewport_Isaac_Robots_Carter_nova_carter.usd.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Robots_Carter_nova_carter.usd.png)

Nova Carter[#](#id3 "Link to this image")

* `/Isaac/Robots/NVIDIA/NovaCarter/nova_carter.usd`, the Nova Carter robot with no sensors attached.
* `/Isaac/Samples/ROS2/Robots/Nova_Carter_ROS.usd`, the Nova Carter robot with sensors attached and ROS 2 action graph enabled. This asset has been tested and verified before release.

Furthermore the nova\_carter.usd asset in NVIDIA Isaac Sim also contains prebuilt variants for different simulation and animation applications.

* Configuration:
  :   + Base: The Nova Carter robot all individual parts assembled
      + Fully Merged: The Nova Carter robot with all fixed parts merged into a single mesh for faster simulation
      + No\_Internals: The Nova Carter robot with no internal components like circuit board, battery.
      + Skirt\_only: The Nova Carter robot with only the skirt and wheels, useful for simulating the robot base without the upper structure or to mount custom parts on top.
* Physics:
  :   + No\_Physics: The Nova Carter robot with no physics, useful for visual only applications like animation
      + Physics\_Base: The Nova Carter robot with physics enabled
* Sensors
  :   + None: The Nova Carter robot with no sensors attached.
      + All\_Sensors: The Nova Carter robot with all sensors attached.

Frames and Topic names

Nova Carter Frame Names and Topic Names[#](#id4 "Link to this table")

| Device Name | Frame ID | Topic name |
| --- | --- | --- |
| Front Hawk | front\_stereo\_camera\_left\_optical | front\_stereo\_camera/left/image\_raw front\_stereo\_camera/left/camera\_info |
| Front Hawk | front\_stereo\_camera\_right\_optical | front\_stereo\_camera/right/image\_raw front\_stereo\_camera/right/camera\_info |
| Front Hawk | front\_stereo\_camera\_imu | /front\_stereo\_imu/imu |
| Front Hawk | front\_stereo\_camera\_left |  |
| Front Hawk | front\_stereo\_camera\_right |  |
| Front Hawk | front\_stereo\_camera |  |
| Back Hawk | back\_stereo\_camera\_left\_optical | back\_stereo\_camera/left/image\_raw back\_stereo\_camera/left/camera\_info |
| Back Hawk | back\_stereo\_camera\_right\_optical | back\_stereo\_camera/right/image\_raw back\_stereo\_camera/right/camera\_info |
| Back Hawk | back\_stereo\_camera\_imu | back\_stereo\_imu/imu |
| Back Hawk | back\_stereo\_camera\_left |  |
| Back Hawk | back\_stereo\_camera\_right |  |
| Back Hawk | back\_stereo\_camera |  |
| Left Hawk | left\_stereo\_camera\_left\_optical | left\_stereo\_camera/left/image\_raw left\_stereo\_camera/left/camera\_info |
| Left Hawk | left\_stereo\_camera\_right\_optical | left\_stereo\_camera/right/image\_raw left\_stereo\_camera/right/camera\_info |
| Left Hawk | left\_stereo\_camera\_imu | left\_stereo\_imu/imu |
| Left Hawk | left\_stereo\_camera\_left |  |
| Left Hawk | left\_stereo\_camera\_right |  |
| Left Hawk | left\_stereo\_camera |  |
| Right Hawk | right\_stereo\_camera\_left\_optical | right\_stereo\_camera/left/image\_raw right\_stereo\_camera/left/camera\_info |
| Right Hawk | right\_stereo\_camera\_right\_optical | right\_stereo\_camera/right/image\_raw right\_stereo\_camera/right/camera\_info |
| Right Hawk | right\_stereo\_camera\_imu | right\_stereo\_imu/imu |
| Right Hawk | right\_stereo\_camera\_left |  |
| Right Hawk | right\_stereo\_camera\_right |  |
| Right Hawk | right\_stereo\_camera |  |
| Front RP lidar | front\_2d\_lidar | front\_2d\_lidar/scan |
| Back RP lidar | back\_2d\_lidar | back\_2d\_lidar/scan |
| XT 32 | front\_3d\_lidar | front\_3d\_lidar/lidar\_points |
| Front owl | front\_fisheye\_camera\_optical | front\_fisheye\_camera/left/image\_raw front\_fisheye\_camera/left/camera\_info |
| Front owl | front\_fisheye\_camera |  |
| Back owl | back\_fisheye\_camera\_optical | back\_fisheye\_camera/left/image\_raw back\_fisheye\_camera/left/camera\_info |
| Back owl | back\_fisheye\_camera |  |
| Left owl | left\_fisheye\_camera\_optical | left\_fisheye\_camera/left/image\_raw left\_fisheye\_camera/left/camera\_info |
| Left owl | left\_fisheye\_camera |  |
| Right owl | right\_fisheye\_camera\_optical | right\_fisheye\_camera/left/image\_raw right\_fisheye\_camera/left/camera\_info |
| Right owl | right\_fisheye\_camera |  |
| Chassis IMU | chassis\_imu | /chassis/imu |
| Odometry |  | /chassis/odom |
| TF |  | /tf |

### Nova Dev Kit[#](#nova-dev-kit "Link to this heading")

The Nova Dev Kit is a development platform consist of 3 hawk stereo cameras and 3 owl fisheye cameras.

[![Nova Dev Kit](../_images/isim_4.5_full_ref_viewport_Isaac_Robots_Carter_nova_dev_kit_sensors.usd.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Robots_Carter_nova_dev_kit_sensors.usd.png)

Nova Dev Kit[#](#id5 "Link to this image")

* `/Isaac/Robots/NVIDIA/NovaCarterDevKit/nova_dev_kit_sensors.usd`, the Nova Dev Kit with sensors attached.
* `/Isaac/Samples/ROS2/Robots/Nova_Dev_Kit_ROS.usd`, the Nova Dev Kit with sensors attached and ROS 2 action graph enabled.
* `/Isaac/Samples/ROS2/Robots/Nova_Dev_Kit_On_Robot_ROS.usd`, the Nova Dev Kit ROS model attached to a Nova Carter base. This asset has been tested and verified before release.

Frames and Topic names

Nova Dev Kit Frame Names and Topic Names[#](#id6 "Link to this table")

| Device Name | Frame ID | Topic name |
| --- | --- | --- |
| Front Hawk | front\_stereo\_camera\_left\_optical | front\_stereo\_camera/left/image\_raw front\_stereo\_camera/left/camera\_info |
| Front Hawk | front\_stereo\_camera\_right\_optical | front\_stereo\_camera/right/image\_raw front\_stereo\_camera/right/camera\_info |
| Front Hawk | front\_stereo\_camera\_imu | /front\_stereo\_imu/imu |
| Front Hawk | front\_stereo\_camera\_left |  |
| Front Hawk | front\_stereo\_camera\_right |  |
| Front Hawk | front\_stereo\_camera |  |
| Left Hawk | left\_stereo\_camera\_left\_optical | left\_stereo\_camera/left/image\_raw left\_stereo\_camera/left/camera\_info |
| Left Hawk | left\_stereo\_camera\_right\_optical | left\_stereo\_camera/right/image\_raw left\_stereo\_camera/right/camera\_info |
| Left Hawk | left\_stereo\_camera\_imu | left\_stereo\_imu/imu |
| Left Hawk | left\_stereo\_camera\_left |  |
| Left Hawk | left\_stereo\_camera\_right |  |
| Left Hawk | left\_stereo\_camera |  |
| Right Hawk | right\_stereo\_camera\_left\_optical | right\_stereo\_camera/left/image\_raw right\_stereo\_camera/left/camera\_info |
| Right Hawk | right\_stereo\_camera\_right\_optical | right\_stereo\_camera/right/image\_raw right\_stereo\_camera/right/camera\_info |
| Right Hawk | right\_stereo\_camera\_imu | right\_stereo\_imu/imu |
| Right Hawk | right\_stereo\_camera\_left |  |
| Right Hawk | right\_stereo\_camera\_right |  |
| Right Hawk | right\_stereo\_camera |  |
| Front owl | front\_fisheye\_camera\_optical | front\_fisheye\_camera/left/image\_raw front\_fisheye\_camera/left/camera\_info |
| Front owl | front\_fisheye\_camera |  |
| Left owl | left\_fisheye\_camera\_optical | left\_fisheye\_camera/left/image\_raw left\_fisheye\_camera/left/camera\_info |
| Left owl | left\_fisheye\_camera |  |
| Right owl | right\_fisheye\_camera\_optical | right\_fisheye\_camera/left/image\_raw right\_fisheye\_camera/left/camera\_info |
| Right owl | right\_fisheye\_camera |  |
| Odometry |  | /chassis/odom |
| TF |  | /tf |

## Sensors[#](#sensors "Link to this heading")

### Hawk Stereo Camera[#](#hawk-stereo-camera "Link to this heading")

The Hawk stereo camera features two RGB camera sensors and a 6 axis IMU, and it is located at `Isaac/Sensors/LeopardImaging/Hawk/hawk_v1.1_nominal.usd`
The detailed specs can be found [here](usd_assets_camera_depth_sensors.html#hawk-stereo-camera).

Note: The front hawk is enabled by default for Nova\_Carter\_ROS.usd, additional hawk cameras can be enabled as needed, with increase load on computation.

* To enable to other hawk sensors, go to *Window > Graph Editors > ActionGraph*
* Click *Edit Action Graph* and select the action graph for the sensor to enable. (For example, */nova\_carter\_ros2\_sensors/back\_hawk*)
* Select the *Isaac Create Render Product Node* for the camera (there is one for the left camera, and one for the right camera), click *enabled*

![../_images/landing_page_carter_enable_sensor.gif](../_images/landing_page_carter_enable_sensor.gif)

### RPLidar[#](#rplidar "Link to this heading")

RP Lidar is a RTX based 2D lidar, that can be enabled by default and can be created by clicking *Create > Isaac > Sensors > RTX Lidar > SLAMTEC > RPLIDAR S2E*

Note

The RP Lidars are disabled by default, to enable them, follow the dropdown above and check `enabled`

### XT-32[#](#xt-32 "Link to this heading")

XT-32 is a RTX based 3D lidar, that can be enabled by default and can be created by clicking *Create > Isaac > Sensors > RTX Lidar > HESAI > PandarXT-32 10hz*

Note

The XT-32 are enabled by default, to disable it, follow the dropdown above and uncheck `enabled`

## Getting Started[#](#getting-started "Link to this heading")

NVIDIA Isaac Sim has provided several ROS 2 samples with the Nova Carter robot for control and navigation.

### ROS 2 Sample Scene[#](#ros-2-sample-scene "Link to this heading")

First activate **Windows** > **Examples** > **Robotics Examples** which will open the `Robotics Examples` tab.
The sample scene can be loaded after [enabling the ROS 2 Bridge Extension](../installation/install_ros.html#isaac-sim-app-enable-ros) by clicking *Robotics Examples > ROS2 > Isaac ROS > Sample Scene*.

This scene showcases a Nova Carter inside a small warehouse, with all Lidars and front hawk camera running from the robot frame. Please follow [Multiple Sensors in RViz2 section](../ros2_tutorials/tutorial_ros2_rtx_lidar.html#isaac-sim-app-tutorial-ros2-rtx-lidar-multiple-sensors)
for visualizing the sensors and install `teleop-twist-keyboard` by following the [Driving Turtlebot Tutorial](../ros2_tutorials/tutorial_ros2_drive_turtlebot.html#isaac-sim-app-tutorial-ros2-drive-turtlebot).

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_784470725",
playback:
{ autoplay: false, muted: true, volume: 0, loop: false, allowMutedAutoPlay: true },
provider:
{ partnerId: 2935771, uiConfId: 53479362 }
});
kalturaPlayer.loadMedia(
{entryId: '1\_itr63yle'}
);
} catch (e)
{ console.error(e.message) }

### ROS 2 Navigation Scene[#](#ros-2-navigation-scene "Link to this heading")

The navigation scene can be loaded after [enabling the ROS 2 Bridge Extension](../installation/install_ros.html#isaac-sim-app-enable-ros) by clicking *Robotics Examples > ROS2 > Navigation > Nova Carter*.

Please follow [ROS 2 Navigation](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) tutorial for usage.

try {
var kalturaPlayer = KalturaPlayer.setup({
targetId: "kaltura\_player\_2",
provider:
{ partnerId: 2935771, uiConfId: 46302491 }
});
kalturaPlayer.loadMedia(
{entryId: '1\_3hz44ehw'}
);
} catch (e)
{ console.error(e.message) }

## Other Resources[#](#other-resources "Link to this heading")

* [Nova Orin](https://developer.nvidia.com/isaac/nova-orin)
* [Isaac AMR](./https://docs.nvidia.com/isaac/doc/index.md)
* [Segway Nova Carter](https://robotics.segway.com/nova-carter)
* [Isaac Sim Overview](../index.html#isaac-sim-app-overview)
* [ROS 2 Tutorials](../ros2_tutorials/tutorial_ros2_turtlebot.html#isaac-sim-app-tutorial-ros2-turtlebot)
* [Hawk Stereo Camera](usd_assets_camera_depth_sensors.html#hawk-stereo-camera)

On this page