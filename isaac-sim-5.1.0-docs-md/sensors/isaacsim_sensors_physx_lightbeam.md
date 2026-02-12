# PhysX SDK Lightbeam Sensor[#](#physx-lightbeam-sensor "Link to this heading")

The PhysX SDK Lightbeam sensor in Isaac Sim uses PhysX SDK raycasts to determine if an object has intersected a light beam.
You can specify the number of rays and height to create a safety light “curtain” of lightbeam sensors.

See the [Isaac Sim Conventions](../reference_material/reference_conventions.html#isaac-sim-conventions) documentation for a complete list of Isaac Sim conventions.

## Examples[#](#examples "Link to this heading")

* PhysX SDK Lightbeam Sensor example: **Robotics Examples > Sensors > Lightbeam**

To run the example:

1. Activate **Robotics Examples** tab from **Windows** > **Examples** > **Robotics Examples**.
2. Click **Robotics Examples > Sensors > Lightbeam**.
3. Verify that you have a window containing empty data for each lightbeam, which will be populated with data after you press **play**. It will show if each beam was hit, the linear depth of the hit, and the exact hit position in `xyz`.
4. Press the **PLAY** button to begin simulating.
5. Press `SHIFT + LEFT_CLICK` to drag the cube or sensor around and see changes in the readings.

[![../_images/isim_4.5_full_tut_viewport_lightbeam_sensor.gif](../_images/isim_4.5_full_tut_viewport_lightbeam_sensor.gif)](../_images/isim_4.5_full_tut_viewport_lightbeam_sensor.gif)

On this page