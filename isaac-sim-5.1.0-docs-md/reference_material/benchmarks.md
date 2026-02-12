# Isaac Sim Benchmarks[#](#isaac-sim-short-benchmarks "Link to this heading")

This page contains key performance indicators (KPIs) for Isaac Sim, captured across
different reference hardware and measured using the `isaacsim.benchmark.services` extension. It also
contains a guide on how to collect the same KPIs on your hardware, to compare to our published
performance specs.

## GPU-Independent KPIs[#](#gpu-independent-kpis "Link to this heading")

These KPIs measure Isaac Sim performance independent of the GPU on which Isaac Sim is running.

Note

These KPIs were measured on a standardized reference machine using an Intel i9-14900k CPU and 32GB of DDR5 RAM.

GPU-Independent KPIs[#](#id9 "Link to this table")

| Name | Definition | Units | Value |
| --- | --- | --- | --- |
| Binary package size (Windows) | Size of Windows binary package | GB | 7.37 |
| Binary package size (Ubuntu) | Size of Ubuntu binary package | GB | 8.17 |
| Docker container size | Size of Docker container before extraction on [NGC](https://ngc.nvidia.com/catalog/containers/nvidia:isaac-sim) | GB |  |
| `pip` package size | Size of `pip` package as downloaded | GB |  |
| Startup time (async) | Time from launching Isaac Sim executable to `app ready` appearing in logs | seconds | 31.472 [[1]](#id5)   6.31 [[2]](#id6) |
| Startup time (non-async) | Time from initializing `SimulationApp` in standalone Python to `app ready` appearing in logs | seconds | 263 [[3]](#id7)   4.43 [[4]](#id8) |

[[1](#id1)]

Includes shader installation, which is typically one-time when shaders are cached.

[[2](#id2)]

Startup time (async) using cached shaders.

[[3](#id3)]

Includes shader installation, which is typically one-time when shaders are cached.

[[4](#id4)]

Startup time (non-async) using cached shaders.

## GPU-Dependent KPIs[#](#gpu-dependent-kpis "Link to this heading")

These KPIs measure Isaac Sim performance on reference hardware, including
frame rate for benchmark scenes and render rate for specific sensor combinations.
KPIs are reported as the average KPI value across 600 frames.

Note

SDG KPIs are measured using two (2) 720p cameras in a blank scene with 500
objects generated each frame.

Note

ROS2 Render & Publishing Speed is measured using the reference Nova Carter
asset, rendering all 4 stereo cameras, 1 3D lidar and 2 2D lidars, and publishing all possible messages.

Note

The following KPIs were measured with Motion BVH enabled. This is a rendering setting that allows for
higher accuracy when modeling motion-related sensor effects. It is disabled by default in Isaac Sim 5.1 onwards,
and can be enabled by following the instructions in [How to Enable Motion BVH](../sensors/isaacsim_sensors_rtx.html#isaac-sim-sensors-rtx-how-to-enable-motion-bvh).

GeForce RTX 4080 Super

Note

These KPIs were measured on a standardized reference machine using an Intel i9-14900k CPU and 32GB of DDR5 RAM.

Hardware-Dependent KPIs[#](#id10 "Link to this table")

| Name | Definition | Units | Windows | Ubuntu |
| --- | --- | --- | --- | --- |
| Full Warehouse Sample Scene Load Time | Wall-clock time to load Full Warehouse Sample Scene | Seconds | 40.7 | 49.6 |
| Full Warehouse Sample Scene FPS | Frame rate of Full Warehouse Sample Scene | Frames per second | 229.36 | 210.53 |
| Physics steps per second | Number of physics steps executed per wall-clock second with 10 O3dyn robots | Hz | 52.91 | 59.28 |
| Isaac ROS Sample Scene FPS | Frame rate of Isaac ROS Sample Scene | Frames per second | 41.72 | 42.97 |
| ROS2 render & publishing speed | Frame rate rendered and published via [ROS2 bridge](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) from Nova Carter ROS asset, per wall-clock second | Frames per Second | 14.41 | 12.45 |
| SDG images per second (simple) | Frame rate rendered by SDG per second, with only RGBD annotators enabled, per wall-clock second | Frames per second | 6.20 | 8.59 |
| SDG images per second (complex) | Frame rate rendered by SDG per second, with all annotators enabled, per wall-clock second | Frames per second | 4.14 | 6.70 |

GeForce RTX 5080

Note

These KPIs were measured on a standardized reference machine using an Intel i9-14900k CPU and 32GB of DDR5 RAM.

Hardware-Dependent KPIs[#](#id11 "Link to this table")

| Name | Definition | Units | Windows | Ubuntu |
| --- | --- | --- | --- | --- |
| Full Warehouse Sample Scene Load Time | Wall-clock time to load Full Warehouse Sample Scene | Seconds | 35.58 | 34.28 |
| Full Warehouse Sample Scene FPS | Frame rate of Full Warehouse Sample Scene | Frames per second | 259.07 | 241.55 |
| Physics steps per second | Number of physics steps executed per wall-clock second with 10 O3dyn robots | Hz | 42.11 | 44.76 |
| Isaac ROS Sample Scene FPS | Frame rate of Isaac ROS Sample Scene | Frames per second | 32.85 | 49.70 |
| ROS2 render & publishing speed | Frame rate rendered and published via [ROS2 bridge](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) from Nova Carter ROS asset, per wall-clock second | Frames per second | 16.25 | 17.24 |
| SDG images per second (simple) | Frame rate rendered by SDG per second, with only RGBD annotators enabled, per wall-clock second | Frames per second | 6.29 | 8.52 |
| SDG images per second (complex) | Frame rate rendered by SDG per second, with all annotators enabled, per wall-clock second | Frames per second | 4.93 | 6.76 |

RTX PRO 6000 Blackwell

Note

These KPIs were measured on a standardized reference machine using an Intel i9-14900k CPU and 32GB of DDR5 RAM.

Hardware-Dependent KPIs[#](#id12 "Link to this table")

| Name | Definition | Units | Windows | Ubuntu |
| --- | --- | --- | --- | --- |
| Full Warehouse Sample Scene Load Time | Wall-clock time to load Full Warehouse Sample Scene | Seconds | 37.82 | 32.84 |
| Full Warehouse Sample Scene FPS | Frame rate of Full Warehouse Sample Scene | Frames per second | 259.07 | 333.33 |
| Physics steps per second | Number of physics steps executed per wall-clock second with 10 O3dyn robots | Hz | 41.20 | 45.54 |
| Isaac ROS Sample Scene FPS | Frame rate of Isaac ROS Sample Scene | Frames per second | 47.87 | 72.28 |
| ROS2 render & publishing speed | Frame rate rendered and published via [ROS2 bridge](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) from Nova Carter ROS asset, per wall-clock second | Frames per second | 17.65 | 21.43 |
| SDG images per second (simple) | Frame rate rendered by SDG per second, with only RGBD annotators enabled, per wall-clock second | Frames per second | 6.71 | 8.52 |
| SDG images per second (complex) | Frame rate rendered by SDG per second, with all annotators enabled, per wall-clock second | Frames per second | 4.98 | 8.47 |

A40

Note

These KPIs were measured on a standardized OVX machine using 2x Intel 8362 CPU and 1024GB of DDR4 RAM, on Ubuntu 22.04.
Some KPIs are measured on multi-GPU configurations, typically for 2, 4, or 8 GPUs.

Hardware-Dependent KPIs by GPU Count[#](#id13 "Link to this table")

| Name | Definition | Units | x1 | x2 | x4 | x8 |
| --- | --- | --- | --- | --- | --- | --- |
| Full Warehouse Sample Scene Load Time | Wall-clock time to load Full Warehouse Sample Scene | Seconds | 89.4 | 91.23 | 87.61 | 113.25 |
| Full Warehouse Sample Scene FPS | Frame rate of Full Warehouse Sample Scene | Frames per second | 117.40 | 116.82 | 112.36 | 121.82 |
| Physics steps per second | Number of physics steps executed per wall-clock second with 10 O3dyn robots | Hz | 31.3 | 32.7 | 31.6 | 31.9 |
| Isaac ROS Sample Scene FPS | Frame rate of Isaac ROS Sample Scene | Frames per second | 25.33 | 42.14 | 59.95 | 59.92 |
| ROS2 render & publishing speed | Frame rate rendered and published via [ROS2 bridge](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) from Nova Carter ROS asset, per wall-clock second | Frames per second | 7.28 | 14.23 | 23.05 | 26.51 |
| SDG images per second (simple) | Frame rate rendered by SDG per second, with only RGBD annotators enabled, per wall-clock second | Frames per second | 3.91 | 3.85 | 3.82 | 3.74 |
| SDG images per second (complex) | Frame rate rendered by SDG per second, with all annotators enabled, per wall-clock second | Frames per second | 3.18 | 3.21 | 3.16 | 3.12 |

L40

Note

These KPIs were measured on a standardized OVX machine using 2x Intel 8362 CPU and 1024GB of DDR4 RAM, on Ubuntu 24.04.
Some KPIs are measured on multi-GPU configurations, typically for 2, 4, or 8 GPUs.

Hardware-Dependent KPIs by GPU Count[#](#id14 "Link to this table")

| Name | Definition | Units | x1 | x2 | x4 | x8 |
| --- | --- | --- | --- | --- | --- | --- |
| Full Warehouse Sample Scene Load Time | Wall-clock time to load Full Warehouse Sample Scene | Seconds | 98.96 | 95.81 | 89.36 | 87.71 |
| Full Warehouse Sample Scene FPS | Frame rate of Full Warehouse Sample Scene | Frames per second | 236.41 | 237.53 | 225.73 | 175.75 |
| Physics steps per second | Number of physics steps executed per wall-clock second with 10 O3dyn robots | Hz | 47.7 | 46.8 | 47.6 | 46.8 |
| Isaac ROS Sample Scene FPS | Frame rate of Isaac ROS Sample Scene | Frames per second | 50.08 | 78.86 | 79.62 | 70.67 |
| ROS2 render & publishing speed | Frame rate rendered and published via [ROS2 bridge](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) from Nova Carter ROS asset, per wall-clock second | Frames per second | 15.21 | 23.84 | 28.71 | 29.35 |
| SDG images per second (simple) | Frame rate rendered by SDG per second, with only RGBD annotators enabled, per wall-clock second | Frames per second | 3.94 | 3.83 | 3.79 | 3.77 |
| SDG images per second (complex) | Frame rate rendered by SDG per second, with all annotators enabled, per wall-clock second | Frames per second | 3.2 | 3.15 | 3.15 | 3.12 |

RTX PRO 6000 Blackwell Server Edition

Hardware-Dependent KPIs by GPU Count[#](#id15 "Link to this table")

| Name | Definition | Units | x1 | x2 | x4 | x8 |
| --- | --- | --- | --- | --- | --- | --- |
| Full Warehouse Sample Scene Load Time | Wall-clock time to load Full Warehouse Sample Scene | Seconds | 94.23 | 92.51 | 95.57 | 91.75 |
| Full Warehouse Sample Scene FPS | Frame rate of Full Warehouse Sample Scene | Frames per second | 177.94 | 139.86 | 161.29 | 146.20 |
| Physics steps per second | Number of physics steps executed per wall-clock second with 10 O3dyn robots | Hz | 44.63 | 45.17 | 46.62 | 46.21 |
| Isaac ROS Sample Scene FPS | Frame rate of Isaac ROS Sample Scene | Frames per second | 50.08 | 78.86 | 79.62 | 70.67 |
| ROS2 render & publishing speed | Frame rate rendered and published via [ROS2 bridge](../ros2_tutorials/tutorial_ros2_navigation.html#isaac-sim-app-tutorial-ros2-navigation) from Nova Carter ROS asset, per wall-clock second | Frames per second | 16.77 | 26.49 | 28.94 | 30.08 |
| SDG images per second (simple) | Frame rate rendered by SDG per second, with only RGBD annotators enabled, per wall-clock second | Frames per second | 6.41 | 6.36 | 6.36 | 6.36 |
| SDG images per second (complex) | Frame rate rendered by SDG per second, with all annotators enabled, per wall-clock second | Frames per second | 5.21 | 5.08 | 4.95 | 4.86 |

## Measuring KPIs on Local Hardware[#](#measuring-kpis-on-local-hardware "Link to this heading")

Isaac Sim KPIs can be measured using the Python scripts provided in `standalone_examples/benchmarks`. The KPIs provided above are computed using the scripts as follows.
Commands are providing in `bash` syntax (for Ubuntu); for Windows, replace `.sh` with `.bat` and `\` for multiline commands to `` ` ``.

* **Startup time (async):** Measured as `Runtime` for `phase: startup` from the logs after running

  ```
  ./isaac-sim.sh --no-window --/app/quitAfter=200 --/app/file/ignoreUnsavedOnExit=1 \
    --enable isaacsim.benchmark.services
  ```
* **Startup time (non-async):** Measured as `Runtime` for `phase: startup` from the logs after running

  ```
  ./python.sh standalone_examples/api/isaacsim.simulation_app/hello_world.py \
    --enable isaacsim.benchmark.services
  ```
* **Full Warehouse Sample Scene load time & FPS:** Load time is measured as `Runtime` for `phase: loading` and FPS is measured as `Mean FPS` for `phase: benchmark`.

  ```
  ./python.sh standalone_examples/benchmarks/benchmark_scene_loading.py \
    --env-url /Isaac/Environments/Simple_Warehouse/full_warehouse.usd
  ```
* **Physics Steps per second:** Physics steps per second is measured as `1000.0/Mean Physics Frametime` for `phase: benchmark`. An additional physics argument is available to switch between CPU and GPU (default) physics

  ```
  ./python.sh standalone_examples/benchmarks/benchmark_robots_o3dyn.py \
    --num-robots 10 --num-gpus 1
  ```
* **Isaac ROS Sample Scene FPS:** FPS is measured as `Mean FPS` for `phase: benchmark`.

  ```
  ./python.sh standalone_examples/benchmarks/benchmark_scene_loading.py \
    --env-url /Isaac/Samples/ROS2/Scenario/carter_warehouse_apriltags_worker.usd
  ```
* **ROS2 Render & Publishing Speed:** FPS is measured as `Mean FPS` for `phase: benchmark`.

  ```
  ./python.sh standalone_examples/benchmarks/benchmark_robots_nova_carter_ros2.py \
    --num-robots 1 --enable-3d-lidar 1 --enable-2d-lidar 2 --enable-hawks 4
  ```
* **SDG images per second (simple):** FPS is measured as `Mean FPS` for `phase: benchmark`.

  ```
  ./python.sh standalone_examples/benchmarks/benchmark_sdg.py \
    --num-cameras 2 --resolution 1280 720 --asset-count 100
    --annotators rgb distance_to_image_plane --skip-write
  ```
* **SDG images per second (complex):** FPS is measured as `Mean FPS` for `phase: benchmark`.

  ```
  ./python.sh standalone_examples/benchmarks/benchmark_sdg.py \
    --num-cameras 2 --resolution 1280 720 --asset-count 100
    --annotators all --skip-write
  ```

On this page