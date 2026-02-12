# PhysX SDK Sensors[#](#physx-sensors "Link to this heading")

Isaac Sim’s PhysX SDK sensors use raycasts provided by [PhysX SDK](https://nvidia-omniverse.github.io/PhysX/physx/5.3.0/) to measure the range between
objects in the simulation.

These sensors will output the exact measurements from PhysX SDK. By default, the highest rate that the sensors can output data is the render rate.

The PhysX SDK sensors are organized in the isaacsim.sensors.physx extension.

Isaac Sim supports the following PhysX SDK sensors:

* [PhysX SDK Generic Sensor](./isaacsim_sensors_physx_generic.md)
* [PhysX SDK Lidar](./isaacsim_sensors_physx_lidar.md)
* [PhysX SDK Lightbeam Sensor](./isaacsim_sensors_physx_lightbeam.md)