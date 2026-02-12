# Quick Install[#](#quick-install "Link to this heading")

The Quick Install can be used for demos and to get a quick working idea of what the full product can do. After completing the quick install, you can create a room with a robot in it, which provides an even fuller picture of the product capabilities. These instructions are aimed at installation by someone with basic computer knowledge.

For a quick install on Windows or Linux:

1. Download one of the following:

   > * [Windows](https://download.isaacsim.omniverse.nvidia.com/isaac-sim-standalone-5.1.0-windows-x86_64.zip).
   > * [Linux (x86\_64)](https://download.isaacsim.omniverse.nvidia.com/isaac-sim-standalone-5.1.0-linux-x86_64.zip).
   > * [Linux (aarch64)](https://download.isaacsim.omniverse.nvidia.com/isaac-sim-standalone-5.1.0-linux-aarch64.zip).
2. Create a folder called `isaac-sim` directly under `C:/` or at the Linux root directory.
3. Unzip the downloaded file into the `isaac-sim` folder.
4. In the `isaac-sim` folder, perform one of the following:

   > * For Windows, double-click `isaac-sim.selector.bat`.
   > * For Linux, from the command line, run `./post_install.sh` and then `./isaac-sim.selector.sh`.
   >
   > A command window will open and run scripts.
5. In the **Isaac Sim Application Selector** window, select **Start**.

   For detailed information on the app selector, see [Isaac Sim App Selector](./gui/app_selector.md). Another command window will open and run scripts. This process can take longer than expected. During the process, it might look like the installation has failed because you see a blank window. Continue to wait.
6. After the Isaac Sim development environment opens fully, verify that you can see:

   [![Isaac Sim Development Environment](../_images/isaac-sim-dev-env.png)](../_images/isaac-sim-dev-env.png)
7. Select **Create > Environment > Simple Room**.
8. Select **Create > Robots > Franka Emika Panda Arm**.

   > [![Isaac Sim Simple Room](../_images/isaac-sim-simple-room.png)](../_images/isaac-sim-simple-room.png)
9. On the leftmost side of your screen, look for an arrow button, and press it to play a short simulation.

## Further Reading[#](#further-reading "Link to this heading")

Try out the following tutorials:

> * [Isaac Sim Basic Usage Tutorial](../introduction/quickstart_isaacsim.html#isaac-sim-app-intro-quickstart)
> * [Basic Robot Tutorial](../introduction/quickstart_isaacsim_robot.html#isaac-sim-app-intro-quickstart-robot)

Then you can try [Robot Setup Tutorials Series](../robot_setup_tutorials/index.html#isaac-sim-robot-setup-tutorials).

On this page