# RTX Sensors Placement and Calibration[#](#rtx-sensors-placement-and-calibration "Link to this heading")

Optimizing camera placement is a crucial technique, particularly in indoor or enclosed spaces such as warehouses, retail stores, hospitals, and other similar environments, to ensure comprehensive coverage while minimizing camera deployment costs.

`isaacsim.sensors.rtx.placement` (ISP) enables you to automatically determine optimal camera locations based on scene layout and coverage requirements.

It also provides detailed camera metadata for generated cameras and generate the stage layout visualization with each camera’s FOV coverage.

Camera calibration data such as the camera’s direction, location, and FOV polygon information can also be captured and saved to a `.json` file.

## Enable isaacsim.sensors.rtx.placement[#](#enable-isaacsim-sensors-rtx-placement "Link to this heading")

Follow the [Omniverse Extension Manager guide](./https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_extension-manager.md) to enable the `isaacsim.sensors.rtx.placement` extension.

This extension has two components that have been split into two separate UI windows.

* **Camera Placement**: Helps you automatically place cameras with optimized poses in your scene based on coverage requirements and scene layout constraints.

  > + [Camera Placement](./ext_sensors_rtx_placement/camera_placement.md)
* **Camera Calibration**: Allows you to extract and manage camera calibration data, including position, orientation, and field of view information.

  > + [Camera Calibration](./ext_sensors_rtx_placement/camera_calibration.md)

On this page