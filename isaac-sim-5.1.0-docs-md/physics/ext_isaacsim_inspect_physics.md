# Simulation Data Visualizer[#](#simulation-data-visualizer "Link to this heading")

The [Simulation Data Visualizer](#isaac-inspect-physics) is used to visualize information for the selected prim. You can use this tool to better understand the behaviors of physics-enabled geometry during simulation.

If a non-physics prim is selected, position changes over the course of simulation are tracked. However, when a physics element is selected, it shows more physics properties, including position and velocities (linear, angular).

## Conventions[#](#conventions "Link to this heading")

The simulation data visualizer provides the following information:

* **Position**: in [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) units [X, Y, Z]
* **Rotation**: in degrees [X, Y, Z]
* **Linear Velocity**: in [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) units/s
* **Angular Velocity**: in degrees/s
* **Linear Acceleration**: in [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) units/s^2
* **Mass**: in [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) mass unit
* **Moment of Inertia**: in [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) mass unit\*[Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) units^2

For velocities, there’s a fourth plot M, which is the magnitude of the vector.

Articulations and Physics Scenes have residual error reporting. The available residual information is Position and Velocity RMS and Max in [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage) units.

## Inspect Physics Example[#](#inspect-physics-example "Link to this heading")

To run this utility:

1. Open the Simulation Data Visualizer by going to the **Visibility Menu (eye icon on viewport) > Show by Type > Physics > Simulation Data Visualizer**.
2. Activate **Windows** > **Examples** > **Robotics Examples** which will open the `Robotics Examples` tab.
3. Load some simulation-ready example, such as the Cortex Franka example, by clicking **Robotics Examples > Cortex > Franka Cortex Examples**.
4. Press the **Load Robot** button.
5. Select the **/World/Franka/panda\_hand** prim from the [Stage](../reference_material/reference_glossary.html#isaac-sim-glossary-stage).
6. Press the **START** button to begin simulating.

After simulation starts, the physics state of the selected rigid body updates in the **Inspect Physics** window.

![Inspect Physics UI](../_images/isaac_inspect_physics_ui_1.png)

**Inspect Residual Error**

1. With the previous example open, select the physics scene in the **Stage** window.
2. On the **Properties** panel, click on the **Add > Physics > Residual Reporting**.
3. Scroll down on the **Properties** panel, and under the **Advanced** tab, check **Enable Residual Reporting**.
4. Click on **Reset**.
5. Click on **Start**.

The types of Physics Objects that report residuals are:

* Simulation Scene
* Articulations (Place at the Root)
* Joints

[![../_images/isaac_sim_residual.png](../_images/isaac_sim_residual.png)](../_images/isaac_sim_residual.png)

On this page