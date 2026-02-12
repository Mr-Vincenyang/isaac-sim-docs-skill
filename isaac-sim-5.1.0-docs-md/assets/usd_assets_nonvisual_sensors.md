# Non-Visual Sensors[#](#non-visual-sensors "Link to this heading")

Isaac Sim models many types of non-visual sensors models, with digital twins found in the Content Browser under `Isaac Sim/Sensors`, organized into subfolders by manufacturer.

Some non-visual sensor types do not have digital twins. For more information about these sensors,
including how to create them from the GUI, follow the links below:

* [Contact sensors](../sensors/isaacsim_sensors_physics_contact.html#isaacsim-sensors-physics-contact)
* [IMU sensors](../sensors/isaacsim_sensors_physics_imu.html#isaacsim-sensors-physics-imu)
* [Lightbeam sensors](../sensors/isaacsim_sensors_physx_lightbeam.html#isaacsim-sensors-physx-lightbeam)
* [PhysX Lidars](../sensors/isaacsim_sensors_physx_lidar.html#isaacsim-sensors-physx-lidar)
* [RTX Radars](../sensors/isaacsim_sensors_rtx_radar.html#isaacsim-sensors-rtx-radar)

## RTX Lidars[#](#rtx-lidars "Link to this heading")

RTX Lidars marked as “certified” have Lidar configurations verified by the sensor manufacturer and tested before release.

Some Lidar models feature multiple configurations or profiles, which are implemented as [USD Variants](./https://docs.omniverse.nvidia.com/workflows/latest/variant-workflows.md).
In those cases, the available variants and their characteristics will also be provided as tables in the appropriate section below.

### NVIDIA[#](#nvidia "Link to this heading")

There are several example Lidar configuration files that ship with Isaac Sim. Note none of these Lidars have a mesh,
so only a prim will appear in the Stage window when they are created. To create them via the UI, select the appropriate
option below from the menu: *Create>Sensors>RTX Lidar>NVIDIA*.

* **Debug Rotary** - a single emitter rotary Lidar configuration, used to debug simple rotary Lidar issues.
* **Example Rotary 2D** - a 10Hz rotary Lidar configuration with emitters in a single plane.
* **Example Rotary** - a 10Hz rotary Lidar configuration using a Gaussian beam ray type.
* **Example Solid\_State** - a solid state Lidar configuration.
* **Simple Example Solid State** - a simple 12-emitter solid state Lidar configuration, used to debug solid state Lidar issues.

### HESAI[#](#hesai "Link to this heading")

#### XT32 SD10[#](#xt32-sd10 "Link to this heading")

[HESAI XT32 SD10](https://www.hesaitech.com/product/xt32/) is a high precision, 32 Channels 360 degrees spinning mid range Lidar.

[![XT32](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_XT-32.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_XT-32.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>HESAI>XT32 SD10*[#](#id3 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>HESAI>XT32\_SD10>HESAI\_XT32\_SD10.usd*

Features and Specification

XT32 SD10 Features[#](#id4 "Link to this table")

| name | XT-32 10hz |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20000 |
| numberOfEmitters | 32 |
| nearRangeM | 0.05 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.004 |
| rangeAccuracyM | 0.02 |
| minDistBetweenEchos | 0.05 |
| minReflectance | 0.1 |
| minReflectanceRange | 80.0 |
| wavelengthNm | 905.0 |
| pulseTimeNs | 10 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.015 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.0 |
| maxReturns | 2 |

**Other Features**

* Dimensions: 100 mm (Top Diameter) by 103 mm (Bottom Diameter) by 76.0 mm (Height)

Note

For the datasheet and full list of specifications, visit the [XT32 SD10 product page.](https://www.hesaitech.com/product/xt32/)

### Ouster[#](#ouster "Link to this heading")

#### OS0[#](#os0 "Link to this heading")

[Ouster OS0](https://ouster.com/products/hardware/os0-lidar-sensor) is a high precision Lidar for autonomous vehicles, heavy machinery, robot, and mapping solutions. Isaac Sim has several pre-configured frequencies and resolutions that can be added to the stage easily.

[![Ouster OS0](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_os0_mesh.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_os0_mesh.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>Ouster>OS0*, then select the desired sensor configuration.[#](#id5 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>Ouster>OS0>OS0.usd*

Features and Specification

OS0 Rev6 Features

10 Hz

512 Resolution

Variant: OS0\_REV6\_128ch10hz512res[#](#id6 "Link to this table")

| name | OS0 REV6 128 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 50.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 20.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS0\_REV6\_128ch10hz1024res[#](#id7 "Link to this table")

| name | OS0 REV6 128 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 50.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 20.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS0\_REV6\_128ch10hz2048res[#](#id8 "Link to this table")

| name | OS0 REV6 128 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 50.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 20.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

20 Hz

512 Resolution

Variant: OS0\_REV6\_128ch20hz512res[#](#id9 "Link to this table")

| name | OS0 REV6 128 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 50.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 20.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS0\_REV6\_128ch20hz1024res[#](#id10 "Link to this table")

| name | OS0 REV6 128 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 50.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 20.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

OS0 Rev7 Features

10 Hz

512 Resolution

Variant: OS0\_REV7\_128ch10hz512res[#](#id11 "Link to this table")

| name | OS0 REV7 128 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 75.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 35.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS0\_REV7\_128ch10hz1024res[#](#id12 "Link to this table")

| name | OS0 REV7 128 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 75.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 35.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS0\_REV7\_128ch10hz2048res[#](#id13 "Link to this table")

| name | OS0 REV7 128 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 75.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 35.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

20 Hz

512 Resolution

Variant: OS0\_REV7\_128ch20hz512res[#](#id14 "Link to this table")

| name | OS0 REV7 128 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 75.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 35.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS0\_REV7\_128ch20hz1024res[#](#id15 "Link to this table")

| name | OS0 REV7 128 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 75.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 35.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

**Other Features**

* Rotation Rate: 10 or 20 hz (configurable)
* Dimensions: 87 mm (Diameter) by 58.35 mm (Height). With thermal cap, height is 74.2 mm.
* IMU supported: [InvenSense IAM-20680HT](https://invensense.tdk.com/download-pdf/iam-20680ht-datasheet/)

Note

For the datasheet and full list of specifications, visit the [OS0 product page.](https://ouster.com/products/hardware/os0-lidar-sensor)

#### OS1[#](#os1 "Link to this heading")

[Ouster OS1](https://ouster.com/products/hardware/os1-lidar-sensor) is a high precision Lidar for autonomous vehicles, heavy machinery, robot, and mapping solutions.
Isaac Sim has several pre-configured frequencies and resolutions that can be easily added to the stage.

[![Ouster OS1](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_os1_mesh.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_os1_mesh.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>Ouster>OS1*.[#](#id16 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>Ouster>OS1>OS1.usd*

Features and Specification

OS1 Rev6 Features

32 Channels 10 Hz

512 Resolution

Variant: OS1\_REV6\_32ch10hz512res[#](#id17 "Link to this table")

| name | OS1 REV6 32 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 32 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS1\_REV6\_32ch10hz1024res[#](#id18 "Link to this table")

| name | OS1 REV6 32 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 32 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS1\_REV6\_32ch10hz2048res[#](#id19 "Link to this table")

| name | OS1 REV6 32 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 32 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

32 Channels 20 Hz

512 Resolution

Variant: OS1\_REV6\_32ch20hz512res[#](#id20 "Link to this table")

| name | OS1 REV6 32 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 32 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS1\_REV6\_32ch20hz1024res[#](#id21 "Link to this table")

| name | OS1 REV6 32 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 32 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

128 Channels 10 Hz

512 Resolution

Variant: OS1\_REV6\_128ch10hz512res[#](#id22 "Link to this table")

| name | OS1 REV6 128 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS1\_REV6\_128ch10hz1024res[#](#id23 "Link to this table")

| name | OS1 REV6 128 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS1\_REV6\_128ch10hz2048res[#](#id24 "Link to this table")

| name | OS1 REV6 128 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

128 Channels 20 Hz

512 Resolution

Variant: OS1\_REV6\_128ch20hz512res[#](#id25 "Link to this table")

| name | OS1 REV6 128 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS1\_REV6\_128ch20hz1024res[#](#id26 "Link to this table")

| name | OS1 REV6 128 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.3 |
| farRangeM | 120.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 55.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

OS1 Rev7 Features

10 Hz

512 Resolution

Variant: OS1\_REV7\_128ch10hz512res[#](#id27 "Link to this table")

| name | OS1 REV7 128 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 170.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 90.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS1\_REV7\_128ch10hz1024res[#](#id28 "Link to this table")

| name | OS1 REV7 128 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 170.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 90.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS1\_REV7\_128ch10hz2048res[#](#id29 "Link to this table")

| name | OS1 REV7 128 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 170.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 90.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

20 Hz

512 Resolution

Variant: OS1\_REV7\_128ch20hz512res[#](#id30 "Link to this table")

| name | OS1 REV7 128 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 170.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 90.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS1\_REV7\_128ch20hz1024res[#](#id31 "Link to this table")

| name | OS1 REV7 128 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.5 |
| farRangeM | 170.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.025 |
| minReflectance | 0.1 |
| minReflectanceRange | 90.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

**Other Features**

* Dimensions: 87 mm (Diameter) by 58.35 mm (Height). With thermal cap, height is 74.2 mm.
* IMU supported: [InvenSense IAM-20680HT](https://invensense.tdk.com/download-pdf/iam-20680ht-datasheet/)

Note

For the datasheet and full list of specifications, visit the [OS1 product page.](https://ouster.com/products/hardware/os1-lidar-sensor)

#### OS2[#](#os2 "Link to this heading")

[Ouster OS2](https://ouster.com/products/hardware/os2-lidar-sensor) is a high precision Lidar for autonomous vehicles, heavy machinery, robot, and mapping solutions.
Isaac Sim has several pre-configured frequencies and resolutions that can be easily added to the stage.

[![Ouster OS2](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_os2_mesh.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_os2_mesh.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>Ouster>OS2*.[#](#id32 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>Ouster>OS2>OS2.usd*

Features and Specification

OS2 Rev6 Features

10 Hz

512 Resolution

Variant: OS2\_REV6\_128ch10hz512res[#](#id33 "Link to this table")

| name | OS2 REV6 128 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 128 |
| nearRangeM | 1.0 |
| farRangeM | 240.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 100.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS2\_REV6\_128ch10hz1024res[#](#id34 "Link to this table")

| name | OS2 REV6 128 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 1.0 |
| farRangeM | 240.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 100.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS2\_REV6\_128ch10hz2048res[#](#id35 "Link to this table")

| name | OS2 REV6 128 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 1.0 |
| farRangeM | 240.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 100.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

20 Hz

512 Resolution

Variant: OS2\_REV6\_128ch20hz512res[#](#id36 "Link to this table")

| name | OS2 REV6 128 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 1.0 |
| farRangeM | 240.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 100.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS2\_REV6\_128ch20hz1024res[#](#id37 "Link to this table")

| name | OS2 REV6 128 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 1.0 |
| farRangeM | 240.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.03 |
| minReflectance | 0.1 |
| minReflectanceRange | 100.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

OS2 Rev7 Features

10 Hz

512 Resolution

Variant: OS2\_REV7\_128ch10hz512res[#](#id38 "Link to this table")

| name | OS2 REV7 128 10hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 5120 |
| numberOfEmitters | 128 |
| nearRangeM | 0.8 |
| farRangeM | 350.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.02 |
| minReflectance | 0.1 |
| minReflectanceRange | 200.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS2\_REV7\_128ch10hz1024res[#](#id39 "Link to this table")

| name | OS2 REV7 128 10hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.8 |
| farRangeM | 350.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.02 |
| minReflectance | 0.1 |
| minReflectanceRange | 200.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

2048 Resolution

Variant: OS2\_REV7\_128ch10hz2048res[#](#id40 "Link to this table")

| name | OS2 REV7 128 10hz @ 2048 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.8 |
| farRangeM | 350.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.02 |
| minReflectance | 0.1 |
| minReflectanceRange | 200.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

20 Hz

512 Resolution

Variant: OS2\_REV7\_128ch20hz512res[#](#id41 "Link to this table")

| name | OS2 REV7 128 20hz @ 512 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 10240 |
| numberOfEmitters | 128 |
| nearRangeM | 0.8 |
| farRangeM | 350.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.02 |
| minReflectance | 0.1 |
| minReflectanceRange | 200.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

1024 Resolution

Variant: OS2\_REV7\_128ch20hz1024res[#](#id42 "Link to this table")

| name | OS2 REV7 128 20hz @ 1024 resolution |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 20.0 |
| reportRateBaseHz | 20480 |
| numberOfEmitters | 128 |
| nearRangeM | 0.8 |
| farRangeM | 350.0 |
| rangeResolutionM | 0.001 |
| rangeAccuracyM | 0.02 |
| minReflectance | 0.1 |
| minReflectanceRange | 200.0 |
| wavelengthNm | 865.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.01 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.01 |
| maxReturns | 2 |

**Other Features**

* Dimensions: 87 mm (Diameter) by 58.35 mm (Height). With thermal cap, height is 74.2 mm.
* IMU supported: [InvenSense IAM-20680HT](https://invensense.tdk.com/download-pdf/iam-20680ht-datasheet/)

Note

For the datasheet and full list of specifications, visit the [OS2 product page.](https://ouster.com/products/hardware/os2-lidar-sensor)

#### VLS 128[#](#vls-128 "Link to this heading")

[Ouster VLS 128](https://ouster.com/products/hardware/vls-128) is a long range, ultra high resolution 3D Lidar for autonomous vehicles.

[![Ouster VLS 128](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_vls_128.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_vls_128.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>Ouster>VLS 128*[#](#id43 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>Ouster>VLS\_128>Ouster\_VLS\_128.usd*

Features and Specification

VLS 128 Features[#](#id44 "Link to this table")

| name | Velodyne VLS-128 |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 18761 |
| numberOfEmitters | 128 |
| nearRangeM | 1.0 |
| farRangeM | 200.0 |
| rangeResolutionM | 0.004 |
| rangeAccuracyM | 0.02 |
| minReflectance | 0.1 |
| minReflectanceRange | 120.0 |
| wavelengthNm | 903.0 |
| pulseTimeNs | 6 |
| maxReturns | 2 |

**Other Features**

* Dimensions: 165.5 mm (Diameter) by 141.3 mm (Height)
* Operating Temperature: -20C to 60C

Note

[VLS 128 product page.](https://ouster.com/products/hardware/vls-128)

### SICK[#](#sick "Link to this heading")

#### microScan3 (Certified)[#](#microscan3-certified "Link to this heading")

The [SICK microScan3](https://www.sick.com/microScan3) safety laser scanner stands for the protection of very different applications: from stationary to mobile, from simple to complex and delivers high-precision measurement data.

##### Features and Specification[#](#features-and-specification "Link to this heading")

| Profile | Protective field range | Scan frequency |
| --- | --- | --- |
| Profile\_1 | 4.0 m | 33.3 Hz |
| Profile\_2 | 4.0 m | 25.0 Hz |
| Profile\_3 | 5.5 m | 33.3 Hz |
| Profile\_4 | 5.5 m | 25.0 Hz |
| Profile\_5 | 9.0 m | 25.0 Hz |
| Profile\_6 | 9.0 m | 20.0 Hz |

> ℹ️ **Note**
> For the datasheet and full list of specifications, visit the [microScan3 product page](https://www.sick.com/microScan3).

[![SICK microScan 3](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_microScan3.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_microScan3.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>SICK>microScan3*[#](#id45 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>SICK>microScan3>SICK\_microScan3.usd*

#### multiScan136 (Certified)[#](#multiscan136-certified "Link to this heading")

The SICK [multiScan136](http://www.sick.com/multiScan100) of the multiScan100 family is a 3D LiDAR sensor for mobile and stationary applications and reliably detects drop-off edges and obstacles ahead.

> ℹ️ **Note**
> For the datasheet and full list of specifications, visit the [multiScan136 product page](http://www.sick.com/multiScan100).

[![SICK multiScan136](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_multiScan136.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_multiScan136.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>SICK>multiScan136*[#](#id46 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>SICK>multiScan136>SICK\_multiScan136.usd*

#### multiScan165 (Certified)[#](#multiscan165-certified "Link to this heading")

The SICK [multiScan165](http://www.sick.com/multiScan100) of the multiScan100 family is a 3D LiDAR sensor for mobile and stationary applications and reliably detects drop-off edges and obstacles ahead.

> ℹ️ **Note**
> For the datasheet and full list of specifications, visit the [multiScan165 product page](http://www.sick.com/multiScan100).

[![SICK multiScan165](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_multiScan165.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_multiScan165.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>SICK>multiScan165*[#](#id47 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>SICK>multiScan165>SICK\_multiScan165.usd*

#### nanoScan3 (Certified)[#](#nanoscan3-certified "Link to this heading")

The [SICK nanoScan3](https://www.sick.com/nanoScan3) is the smallest safety laser scanner, which is well suited for the protection and localization of mobile platforms.

##### Features and Specification[#](#features-and-specification "Link to this heading")

> ℹ️ **Note**
> For the datasheet and full list of specifications, visit the [nanoScan3 product page](https://www.sick.com/nanoScan3).

[![SICK nanoScan3](../_images/isim_5.0_full_ref_viewport_Isaac_Sensors_nanoScan3.png)](../_images/isim_5.0_full_ref_viewport_Isaac_Sensors_nanoScan3.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>SICK>nanoScan3*[#](#id48 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>SICK>nanoScan3>SICK\_nanoScan3.usd*

#### picoScan150 (Certified)[#](#picoscan150-certified "Link to this heading")

The [SICK picoScan150](http://www.sick.com/picoScan100) of the picoScan100 family is a 2D LiDAR sensor for solving demanding industrial applications such as collision avoidance or measurement and monitoring in indoor and outdoor areas.

##### Features and Specification[#](#features-and-specification "Link to this heading")

| Profile | Scan frequency | Angular resolution |
| --- | --- | --- |
| Profile\_1 | 15 Hz | 0.5° |
| Profile\_2 | 15 Hz | 0.33° |
| Profile\_3 | 20 Hz | 0.1° |
| Profile\_4 | 20 Hz | 0.25° |
| Profile\_5 | 25 Hz | 0.25° |
| Profile\_6 | 30 Hz | 0.1° |
| Profile\_7 | 40 Hz | 0.25° |
| Profile\_8 | 50 Hz | 0.25° |
| Profile\_9 | 15 Hz | 0.05° |
| Profile\_10 | 40 Hz | 0.125° |
| Profile\_11 | 15 Hz | 1.0° |

> ℹ️ **Note**
> For the datasheet and full list of specifications, visit the [picoScan150 product page](http://www.sick.com/picoScan100).

[![SICK picoScan150](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_picoScan150.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_picoScan150.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>SICK>picoScan150*[#](#id49 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>SICK>picoScan150>SICK\_picoScan150.usd*

#### TiM781 (Certified)[#](#tim781-certified "Link to this heading")

The [SICK TiM781](http://www.sick.com/TiM) of the TiM family is a 2D LiDAR sensor for collision protection for mobile applications, object measurement or monitoring of objects.

> ℹ️ **Note**
> For the datasheet and full list of specifications, visit the [TiM781 product page](http://www.sick.com/TiM).

[![SICK TiM781 3](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_tim781.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_tim781.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>SICK>TiM781*[#](#id50 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>SICK>tim781.usd*

### SLAMTEC[#](#slamtec "Link to this heading")

#### RPLIDAR S2E[#](#rplidar-s2e "Link to this heading")

[SLAMTEC RPLIDAR S2E](https://download-en.slamtec.com/api/download/rplidar-s2m1-RxE-datasheet/1.8?lang=en) is a low cost 360 degrees 2D laser scanner Lidar from SLAMTEC.

[![RPLIDAR S2E](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_RPLidar_S2e.png)](../_images/isim_4.5_full_ref_viewport_Isaac_Sensors_RPLidar_S2e.png)

To create the sensor from the menu: *Create>Sensors>RTX Lidar>Slamtec>RPLIDAR S2E*[#](#id51 "Link to this image")

To create the sensor from the Content Browser: *Isaac Sim>Sensors>Slamtec>RPLIDAR\_S2E.usd*

Features and Specification

RPLIDAR S2E Features[#](#id52 "Link to this table")

|  |  |
| --- | --- |
| name | RPLIDAR S2E |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 32000 |
| numberOfEmitters | 1 |
| nearRangeM | 0.05 |
| farRangeM | 30.0 |
| rangeResolutionM | 0.013 |
| rangeAccuracyM | 0.03 |
| minDistBetweenEchos | 0.05 |
| minReflectance | 0.1 |
| minReflectanceRange | 10.0 |
| wavelengthNm | 905.0 |
| pulseTimeNs | 5 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.0 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.0 |
| maxReturns | 1 |

Note

For the datasheet and full list of specifications, vist the [RPLIDAR S2 product page.](https://www.slamtec.com/en/support#rplidar-s2)

### ZVISION[#](#zvision "Link to this heading")

#### ML-30s+ (Certified)[#](#ml-30s-certified "Link to this heading")

[ZVISION ML-30s+](./http://zvision.xyz/en/h-col-262.md) is a short range automotive grade solid state Lidar. Note there is no mesh for this lidar, so
when it is created via the UI, only a prim will appear in the Stage window.

Features and Specification

ML-30s+ Features[#](#id53 "Link to this table")

| name | ML-30s+ |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10 |
| numberOfEmitters | 51200 |
| numberOfChannels | 51200 |
| nearRangeM | 0.2 |
| farRangeM | 45.0 |
| effectiveApertureSize | 0.01 |
| focusDistM | 0.12 |
| rangeResolutionM | 0.03 |
| rangeAccuracyM | 0.03 |
| minDistBetweenEchos | 0.2 |
| minReflectance | 0.1 |
| minReflectanceRange | 270.0 |
| wavelengthNm | 905.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.025 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.025 |
| maxReturns | 2 |

To create the sensor from the menu: *Create>Sensors>RTX Lidar>ZVISION>ML30S+*

To create the sensor from the Content Browser: *Isaac Sim>Sensors>ZVISION>ZVISION\_ML30S.usda*

Note

For the datasheet and full list of specifications, visit the [ML-30s+ product page.](./http://zvision.xyz/en/h-col-262.md)

#### ML-Xs (Certified)[#](#ml-xs-certified "Link to this heading")

[ZVISION ML-Xs](./http://zvision.xyz/en/h-col-279.md) is a long range automotive high performance grade solid state Lidar. Note there is no mesh for this lidar, so
when it is created via the UI, only a prim will appear in the Stage window.

Features and Specification

ML-30s+ Features[#](#id54 "Link to this table")

| name | ML-Xs |
| --- | --- |
| type | lidar |
| scanRateBaseHz | 10.0 |
| reportRateBaseHz | 10 |
| numberOfEmitters | 108000 |
| numberOfChannels | 108000 |
| nearRangeM | 0.5 |
| farRangeM | 250 |
| effectiveApertureSize | 0.01 |
| focusDistM | 0.12 |
| rangeResolutionM | 0.03 |
| rangeAccuracyM | 0.05 |
| minReflectance | 0.1 |
| minReflectanceRange | 270.0 |
| wavelengthNm | 1550.0 |
| pulseTimeNs | 6 |
| azimuthErrorMean | 0.0 |
| azimuthErrorStd | 0.025 |
| elevationErrorMean | 0.0 |
| elevationErrorStd | 0.025 |
| maxReturns | 2 |

To create the Lidar prim: *Create>Sensors>RTX Lidar>ZVISION>MLXS*

To create the sensor from the Content Browser: *Isaac Sim>Sensors>ZVISION>ZVISION\_MLXS.usda*

Note

For the datasheet and full list of specifications, visit the [ML-Xs product page.](./http://zvision.xyz/en/h-col-279.md)

## Tactile Sensors[#](#tactile-sensors "Link to this heading")

### Tashan Technology[#](#tashan-technology "Link to this heading")

#### Universal Tactile Sensor TS-F-A (Certified)[#](#universal-tactile-sensor-ts-f-a-certified "Link to this heading")

[Tashan Technology Universal Tactile Sensor TS-F-A](https://github.com/TashanTec/Tashan-Isaac-Sim) is a tactile simulation model based on real products to advance research and innovation in robotic tactile perception technology and promote the development of embodied intelligent robots.

[![Tashan TS-F-A](../_images/isim_5.0_full_ref_viewport_Isaac_Sensors_Tashan_TS-F-A.png)](../_images/isim_5.0_full_ref_viewport_Isaac_Sensors_Tashan_TS-F-A.png)

Features and Specification

Outputs 11 dimensional feature channels:
:   * Proximity sensing [1]
    * Tactile sensing [2-4]: Normal force, tangential force, tangential force direction
    * Raw capacitance values [5-11]: 7-channel raw capacitance data

To create the sensor from the Content Browser: *Isaac Sim>Sensors>Tashan>TS-F-A>TS-F-A.usd*

Note

For usage in Isaac Sim, visit the [Tashan Technology Tactile Simulation Platform User Manual.](https://github.com/TashanTec/Tashan-Isaac-Sim)

## Sensor Gizmo in Viewport[#](#sensor-gizmo-in-viewport "Link to this heading")

In Isaac Sim, the sensor functions are decoupled from physical meshes, and you can have sensors on stage without any mesh associated with the sensor. We use sensor gizmo to track the location of the actual sensing functions regardless of mesh. The gizmos are not visible by default, but you can toggle them on or off in the viewport.

To toggle the sensor gizmos, go to **Viewport Menu** > [![eyecon](../_images/isim_4.5_base_ref_gui_eyecon.png)](../_images/isim_4.5_base_ref_gui_eyecon.png) > **Show By Type** > **Sensors**.

[![../_images/isim_5.0_full_ref_gui_sensor_gizmos.webp](../_images/isim_5.0_full_ref_gui_sensor_gizmos.webp)](../_images/isim_5.0_full_ref_gui_sensor_gizmos.webp)

On this page