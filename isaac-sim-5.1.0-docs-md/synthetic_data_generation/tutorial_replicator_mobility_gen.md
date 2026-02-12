# Data Generation with MobilityGen[#](#data-generation-with-mobilitygen "Link to this heading")

MobilityGen is a toolset built on NVIDIA Isaac Sim
that enables you to generate and collect data for mobile robots.

[![../_images/isim_5.0_replicator_tut_gui_mobility_gen_robots.png](../_images/isim_5.0_replicator_tut_gui_mobility_gen_robots.png)](../_images/isim_5.0_replicator_tut_gui_mobility_gen_robots.png)
[![../_images/isim_5.0_replicator_tut_gui_mobility_gen_screencast.gif](../_images/isim_5.0_replicator_tut_gui_mobility_gen_screencast.gif)](../_images/isim_5.0_replicator_tut_gui_mobility_gen_screencast.gif)

MobilityGen supports:

* Many robot types
  :   + Differential drive - Jetbot, Carter
      + Quadruped - Spot
      + Humanoid - H1
* Many data collection methods
  :   + Manual - Keyboard Teleoperation, Gamepad Teleoperation
      + Automated - Random Accelerations, Random Path Following

## Generate Data with MobilityGen[#](#generate-data-with-mobilitygen "Link to this heading")

### Build an Occupancy Map[#](#build-an-occupancy-map "Link to this heading")

You must create an occupancy map of your environment.

This tutorial uses an example warehouse scene.

1. Load the warehouse stage:

   1. Open Content Browser if it’s not already open (**Window > Browsers > Content**).
   2. Load the warehouse USD file in Isaac Sim/Environments/Simple\_Warehouse/warehouse\_multiple\_shelves.usd.
2. Create the occupancy map:

   1. Select **Tools > Robotics > Occupancy Map** to open the Occupancy Map extension.
   2. In the **Occupancy Map** window set **Origin** to:

      * `X`: `2.0`
      * `Y`: `0.0`
      * `Z`: `0.0`

      To input a value in the text box, `ctrl + left click` to activate the input mode.
   3. In the **Occupancy Map** window set **Upper Bound** to:

      * `X`: `10.0`
      * `Y`: `20.0`
      * `Z`: `2.0` (Assumes the robot can move under two meter overpasses)
   4. In the **Occupancy Map** window set **Lower Bound** to:

      * `X`: `-14.0`
      * `Y`: `-18.0`
      * `Z`: `0.1` (Assume the robot can move over `5cm` bumps)
   5. Click **Calculate** to generate the occupancy map.
   6. Click **Visualize Image** to view the occupancy map.
   7. In the **Visualization** window under **Rotate Image** select **180**.
   8. In the **Visualization** window under **Coordinate Type** select **ROS Occupancy Map Parameters File YAML**.
   9. Click **Regenerate Image**.
   10. Copy the YAML text generated to your clipboard.
   11. In a text editor of your choice, create a new file named `~/MobilityGenData/maps/warehouse_multiple_shelves/map.yaml`.

       On Windows replace ~ with the directory of your choice.
   12. Paste the YAML text copied from the **Visualization** window into the created file.
   13. Edit the line `image: warehouse_multiple_shelves.png` to read `image: map.png`.
   14. Save the file.
   15. Back in the **Visualization** window, click **Save Image**.
   16. In the tree explorer, open the folder `~/MobilityGenData/maps/warehouse_multiple_shelves`.
   17. Under the file name enter `map.png`.
   18. Click save.

Verify that you now have a folder named `~/MobilityGenData/maps/warehouse_multiple_shelves/` with
a file named `map.yaml` and `map.png` inside.

### Record a Trajectory[#](#record-a-trajectory "Link to this heading")

After creating a map of the environment, you can generate data with MobilityGen:

1. Enable the MobilityGen UI extension.

   1. Navigate to **Window** > **Extensions** and search for **MobilityGen UI**.
   2. Click the toggle switch for the **MobilityGen UI** extension.
   3. Verify that two windows open. One window is the MobilityGen UI, the other is to display the Occupancy Map and visualizations. One window might be hiding behind the other when they first appear, so we recommend dragging them into a window pane to view both at the same time.
2. Build the scenario:

   1. In the **MobilityGen** window under **Stage** paste the following USD:

      <http://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1/Isaac/Environments/Simple_Warehouse/warehouse_multiple_shelves.usd>
   2. In the **MobilityGen** window under **Occupancy Map** enter the path to the `map.yaml` file created previously.

      ~/MobilityGenData/maps/warehouse\_multiple\_shelves/map.yaml
   3. Under the **Robot** dropdown select **H1Robot**.
   4. Under the **Scenario** dropdown select **KeyboardTeleoperationScenario**.
   5. Click **Build**.

      After a few seconds, verify that the scene and occupancy map appear.
3. Test drive the robot using the following keys:

   * `W` - Move forward
   * `A` - Turn left
   * `S` - Move backwards
   * `D` - Turn right
4. Start recording:

   1. Click **Start recording** to start recording a log.
   2. Move the robot around.
   3. Click **Stop recording** to stop recording.

The data is now recorded to `~/MobilityGenData/recordings` by default.

### Replay and Render[#](#replay-and-render "Link to this heading")

After recording a trajectory, which includes
data, like robot poses, you can *replay* the scenario.

To do this, use the `replay_directory.py` Python script that ships with Isaac Sim.

To run the script call the following from inside the Isaac Sim directory:

```
./python.sh standalone_examples/replicator/mobility_gen/replay_directory.py --render_interval 40 --enable isaacsim.replicator.mobility_gen.examples
```

The arguments to this script are

* –input: The path to the input recordings.
* –output: The path to output the recordings with rendered sensor data.
* –rgb\_enabled: Set true to enable RGB image rendering.
* –segmentation\_enabled: Set true to enable semantic segmentation image rendering.
* –depth\_enabled: Set true to enable depth image rendering.
* –instance\_id\_segmentation\_enabled: Set true to enable instance segmentation image rendering.
* –normals\_enabled: Set true to enable surface normal image rendering.
* –render\_rt\_subframes: The number of subframes for RT rendering. Increase this number to improve rendering quality at the cost of speed.
* –render\_interval: The number of physics steps per rendering. For example, setting this value to 2 will render only once every 2 physics timesteps.

After the script finishes, verify that you have a folder `~/MobilityGenData/replays`, which contains
the rendered sensor data.

You can open this folder to explore the data. Some data (like segmentation masks) can be difficult to visualize using the file browser alone.

Fortunately, there are many examples on how to load and work with the recorded data in the open source [MobilityGen GitHub Repository](https://github.com/NVlabs/MobilityGen/tree/dev-external-occupancy-map-generation/examples). We recommend visualizing your recorded data by running the [Gradio Visualization Script](https://github.com/NVlabs/MobilityGen/blob/main/examples/04_visualize_gradio.py).

[![../_images/isim_5.0_replicator_tut_gui_mobility_gen_gradio_gui.png](../_images/isim_5.0_replicator_tut_gui_mobility_gen_gradio_gui.png)](../_images/isim_5.0_replicator_tut_gui_mobility_gen_gradio_gui.png)

You can also check the [reader.py](https://github.com/NVlabs/MobilityGen/blob/main/examples/reader.py) file for a helper class for reading the data in Python.

## Tips[#](#tips "Link to this heading")

### Generate Procedural Data[#](#generate-procedural-data "Link to this heading")

Generating procedural mobility data with MobilityGen is done very similar to the basic teleoperation workflow above.

To generate procedural data:

1. Follow `Build an Occupancy Map` above to create an occupancy map of the environment.
2. Follow `Record a Trajectory` above, but select `RandomPathFollowingScenario` instead of `KeyboardTeleoperationScenario`.
   - You no longer need to manually teleoperate the robot. When the scenario is built, it will run and reset automatically.
   - You do need to hit “start recording” to enable recording to disk. However, when the scenario resets, a new recording will be created automatically.
   - Verify that you have recordings collected in the `~/MobilityGenData` folder the same as above.
3. Follow `Replay and render` above to render the sensor data from the recorded trajectories.

The process for other procedural scenarios (like `RandomAccelerationScenario`) is similar.

### Add a Custom Robot[#](#add-a-custom-robot "Link to this heading")

You can implement a new robot for use with MobilityGen. This involves editing the `robots.py` file in the MobilityGen Examples extension.

The general workflow is as follows:

1. Open the `robots.py` file in an editor of choice. This is located at `<isaac sim path>/exts/isaacsim.replicator.mobility_gen.examples/isaacsim/replicator/mobility_gen/examples/robots.py`.
2. Create a new class that subclasses the `MobilityGenRobot` class. Alternatively, if your robot fits one of the existing implementations (like `WheeledMobilityGenRobot`), you can subclass that.

   * We recommend starting by reviewing an existing robot implementation in `robots.py`, to get started. A good way to start is by customizing an existing robot.
3. If you are starting from scratch, implement the required abstract methods of `MobilityGenRobot` class:

   * Implement the `build()` method. This method is responsible for adding the robot to the USD stage.
   * Implement the `write_action()` method. This method takes as input a linear and angular velocity command and performs any control logic.
   * Overwrite common class parameters (like physics\_dt).
4. Register the robot class by using the `ROBOT.register()` decorator. This makes the custom robot discoverable by MobilityGen.

After implementing this in the file above, save the file.

When you restart Isaac Sim, verify that the new robot is registered, in the MobilityGen UI, and ready for data collection.

Because the registration of a new robot requires editing the Isaac Sim build file, make a copy of your `robot.py` externally so you do not lose it.

When defining your robot, you may find the following list of common parameters and their descriptions helpful

* physics\_dt: The physics timestep to use for simulating the robot.
* z\_offset: The Z-axis offset height to spawn the robot.
* chase\_camera\_base\_path: The relative USD path which will be used to spawn the third person view camera. This is typically set to the robot base frame.
* chase\_camera\_x\_offset: The relative X-axis offset to spawn the third person view camera.
* chase\_camera\_z\_offset: The relative Z-axis offset to spawn the third person view camera.
* chase\_camera\_tilt\_angle: The tilt angle to apply to the third person view camera.
* occupancy\_map\_radius: The robot footprint radius to use for spawning and path planning.
* occupancy\_map\_collision\_radius: The robot footprint radius to use for collision based episode termination.
* front\_camera\_type: The static class representing the front camera.
* front\_camera\_base\_path: The relative USD path to spawn the front camera.
* front\_camera\_rotation: The relative XYZ rotation used when spawning the front camera.
* front\_camera\_translation: The relative XYZ translation used when spawning the front camera.
* keyboard\_linear\_velocity\_gain: The gain used to map keyboard button presses to the robot’s linear velocity. A larger gain results in faster movement.
* keyboard\_angular\_velocity\_gain: The gain used to map keyboard button presses to the robot’s angular velocity. A larger gain results in faster movement.
* gamepad\_linear\_velocity\_gain: The gain used to map gamepad axis movement to the robot’s linear velocity. A larger gain results in faster movement.
* gamepad\_angular\_velocity\_gain: The gain used to map gamepad axis movement to the robot’s angular velocity. A larger gain results in faster movement.
* random\_action\_linear\_velocity\_range: The robot linear velocity limits for the random acceleration scenario.
* random\_action\_angular\_velocity\_range: The robot angular velocity limits for the random acceleration scenario.
* random\_action\_linear\_acceleration\_std: The standard deviation used for sampling the robot linear acceleration each timestep during the random acceleration scenario.
* random\_action\_angular\_acceleration\_std: The standard deviation used for sampling the robot angular acceleration each timestep during the random acceleration scenario.
* random\_action\_grid\_pose\_sampler\_grid\_size: The grid size to use for spawning the robot during the random acceleration scenario.
* path\_following\_speed: The constant linear speed to use for the path following scenario.
* path\_following\_angular\_gain: The gain used for the proportional steering control in the path following scenario. A larger gain results in quicker turning, but potential overshoot and wobbling.
* path\_following\_stop\_distance\_threshold: The distance threshold at which point the robot will stop. Applies to the path following scenario.
* path\_following\_forward\_angle\_threshold: The angle threshold at which point the robot will move forward. Applies to the path following scenario.
* path\_following\_target\_point\_offset\_meters: The offset distance used to generate the ‘target point’ that the robot will follow in the path following scenario. A larger offset results in smoother motion, but too large may cause the robot to cut corners during turns.

## Next Steps[#](#next-steps "Link to this heading")

In this tutorial, you:

1. Built an occupancy map for use with MobilityGen.
2. Recorded a MobilityGen trajectory using the H1 robot with keyboard Teleoperation.
3. Rendered sensor data based on the recorded trajectory.

As next steps, try recording data:

* for a different robot (for example: Spot)
* using a different scenario (for example: Random Path Following)

On this page