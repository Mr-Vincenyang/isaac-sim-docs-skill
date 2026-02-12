# Troubleshooting[#](#troubleshooting "Link to this heading")

This page serves as a central hub for troubleshooting information across Isaac Sim components. For detailed troubleshooting guidance on specific components, follow the links below.

## Isaac Sim Issues[#](#isaac-sim-issues "Link to this heading")

### Isaac Lab[#](#isaac-lab "Link to this heading")

* [Isaac Lab Troubleshooting](./isaac_lab_tutorials/troubleshooting.md)

### ROS 2 Troubleshooting[#](#ros-2-troubleshooting "Link to this heading")

* [ROS 2 Troubleshooting](./ros2_tutorials/troubleshooting.md)

### Replicator[#](#replicator "Link to this heading")

* [Replicator Troubleshooting](./replicator_tutorials/troubleshooting.md)

### Robot Setup[#](#robot-setup "Link to this heading")

* [Robot Setup Troubleshooting](./robot_setup/troubleshooting.md)

### Digital Twin[#](#digital-twin "Link to this heading")

* [Digital Twin Troubleshooting](./digital_twin/troubleshooting.md)

## Common Issues[#](#common-issues "Link to this heading")

### Installation Issues[#](#installation-issues "Link to this heading")

#### Linux Driver Installation[#](#linux-driver-installation "Link to this heading")

* See [Linux Troubleshooting](https://docs.omniverse.nvidia.com/dev-guide/latest/linux-troubleshooting.html "(in Omniverse Developer Guide)") to resolve driver installation issues on Linux.
* We recommend installing the **Latest Production Branch Version drivers** from the [Unix Driver Archive](https://www.nvidia.com/Download/Find.aspx?lang=en-us) using the `.run` installer on Linux, if you are on a new GPU or experiencing issues with current drivers.
* NVIDIA driver version **535.216.01** or later is recommended when upgrading to **Ubuntu 22.04.5 kernel 6.8.0-48-generic** or later.

### Performance Issues[#](#performance-issues "Link to this heading")

#### Tracy Profiler[#](#tracy-profiler "Link to this heading")

For performance troubleshooting, you can use the Tracy profiler to gauge the performance of various components of the application.
See [Profiling Performance Using Tracy](../utilities/debugging/profiling_performance.html#isaac-sim-app-profiling-performance) for details on using Tracy for performance profiling.

#### Simulation Frame Rates[#](#simulation-frame-rates "Link to this heading")

If you observe publish rates that differ from the target simulation frame rate, try:

1. Running Isaac Sim with factory settings to clear any persistent simulation frame rate settings:

   ```
   ./isaac-sim.sh --reset-user
   ```
2. Check your computer’s CPU usage to identify bottlenecks. If Isaac Sim is exhibiting incredibly high usage, try running with *Fabric* enabled.

#### Reducing Log Output[#](#reducing-log-output "Link to this heading")

There can be many warnings and other messages when running Isaac Sim. You can reduce log output using command line arguments:

```
--/log/level=error --/log/fileLogLevel=error --/log/outputStreamLevel=error
```

### UI Issues[#](#ui-issues "Link to this heading")

When the frame rate is low, the UI response may be sluggish. This can be resolved using “Ctrl + click” instead of the standard “click” to select objects.

### Windows-Specific Issues[#](#windows-specific-issues "Link to this heading")

#### Thread Cleanup[#](#thread-cleanup "Link to this heading")

When running standalone examples in Windows, threads may not be properly cleaned up when the application is closed. This can usually be ignored because the application will still successfully close. As a workaround, add multiple `standalone_app.update()` calls before calling `standalone_app.close()`.

#### File Path Length[#](#file-path-length "Link to this heading")

The `omni.kit.telemetry` extension startup error with code `(error = 206)` on Windows is caused by a file path exceeding the length limit. Verify that the file path of `omni.telemetry.transmitter.exe` does not exceed 260 characters.

#### GPU Overclocking[#](#gpu-overclocking "Link to this heading")

If you encounter the error message `Windows fatal exception: int divide by zero` once the app is started, it could be due to GPU overclocking software such as MSI Afterburner. Try disabling such software to resolve the issue.

### Python Issues[#](#python-issues "Link to this heading")

Python errors related to `tkinter` indicate the user is attempting to use `tkinter` with the Python distribution shipped with Isaac Sim. This is not supported.

## Additional Resources[#](#additional-resources "Link to this heading")

For a comprehensive list of known issues and their workarounds, see [Known Issues](known_issues.html#isaac-sim-known-issues).

On this page