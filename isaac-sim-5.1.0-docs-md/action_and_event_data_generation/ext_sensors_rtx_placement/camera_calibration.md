# Camera Calibration[#](#camera-calibration "Link to this heading")

Camera Calibration Tool is a component of the isaacsim.sensors.rtx.placement extension that generates camera calibration data for deployed cameras in the scene.

## Open the Calibration Tool Panel[#](#open-the-calibration-tool-panel "Link to this heading")

The **Calibration Tool** UI will automatically be opened on the right side of the screen. It is accessible by **Tools > Sensors > Camera Calibration**.

### Input Fields[#](#input-fields "Link to this heading")

**Place Info**: A string that describes the location of the scene, including city, building, and room. This information is converted and stored in `calibration.json`. Review the output example for more details.

> * Input Format: `city=[city name]/building=[building name]/room=[room name]`
> * Example:
>
>   > + Input: `city=Santa Clara/building=NVIDIA Voyager/room=Visitor Lobby`
>   > + Output: in `calibration.json`:
>   >
>   > ```
>   > {
>   >     "place": [
>   >         {
>   >         "name": "city",
>   >         "value": "Santa Clara"
>   >         },
>   >         {
>   >             "name": "building",
>   >             "value": "NVIDIA Voyager"
>   >         },
>   >         {
>   >             "name": "room",
>   >             "value": "Visitor Lobby"
>   >         }
>   >     ],
>   > }
>   > ```

**Scene Root Prim Path**: The path to the root prim of the scene. This is used to approximate the top view camera’s position. The top view camera will look at the scene root prim’s center.

**Floor & Ceiling Height**: The floor and ceiling height values for the scene.

> Note
>
> * The ceiling height adjusts the clipping range of the top view camera, making it easier to create accurate top views.
> * By default, the ceiling height is set to `-1`, which means the top view camera’s clipping range will use its default value.
> * By customizing the ceiling height, you can clip out prims or objects above the specified value when creating a top view camera.

**Top View Camera**: This camera will be used to render the `top_view` images.

> * **Create**: After **Scene Root Prim Path** is set, clicking this button will automatically generate a top view camera that looks at the scene root’s center. The top view camera will be generated under `/World/Top_Camera`.
> * **Path**: After clicking **Create**, the top view camera’s path will be shown here. You can also use this field to select existing top view cameras in the stage.

> Note
>
> * The **Top View Camera** must be vertical to the ground and it must cover the position of all the calibration dots under `World/Calibration_Dots` and cameras under the `World/Cameras`.
> * The **Top View Camera** must have a rotation of `[0,0,0]` with the projection type set to `orthographic`.

**Raycast Density**: The density of the raycast. The higher this value, the more detailed the FOV contour will be. A density value of `N` indicates that `N * N` rays will be cast and they are uniformly distributed for each camera.

> * Default value: 100

**Minimum FOV Polygon Edge Length (meter)**: The minimum length of edges in the polygon’s contour. Edges shorter than this length are ignored and the vertices are connected to the next point that meets this criteria. The unit is meter.

> * Default value: 0 (no simplification in drawing the contour)

**Minimum Area of FOV Polygon Hole to Ignore**: When generating data, holes in the FOV polygon that are smaller than this threshold value are ignored. Holes are the areas that are not included in the FOV polygon.

> * Default value: 0 (don’t ignore any holes in FOV polygons)

**Create Camera View Images**: Whether to include camera view images in the output folder.

**Create FOV Polygon Images**: Whether to render top view images with FOV polygons in the debug data folder.

**Show FOV Polygon**: Whether to show FOV polygons from the currently selected camera.

**Output Folder Path**: The path to the output folder. Click on the folder icon to select the output folder path.

#### Buttons and Functions[#](#buttons-and-functions "Link to this heading")

Note

Before starting to generate the calibration file, the following prerequisites must be met:

> * **Top View Camera Path** field is set up with a valid camera prim path to a [valid top view camera](#valid-topview-camera-path).
> * The output folder path value must be valid.
> * The **Place Info** must have the correct format and input.
> * The cameras must be under `/World/Cameras`.

* **Create Dot Prims**: Generate calibration dot prims for each camera. Calibration dots will be randomly generated and they are used to sample the polygons contour that each camera can view.
* **Generate Calibration File**: Create `calibration.json` that stores all the camera calibration data.

  > Note
  >
  > You must run **Create Dot Prims** before generating the calibration file.
* **Generate Top View Image**: Generates the top view image and stores the image in the output folder. An `imageMetadata.json` file will be generated to store the image metadata.

  > Note
  >
  > If the `Create FOV Polygon Images` is checked, the FOV polygon is visualized on the top view layout. The FOV images are generated in a debug data folder within the output folder.

## Using the Camera Calibration Tool Tutorial[#](#using-the-camera-calibration-tool-tutorial "Link to this heading")

To use the **Camera Calibration** tool. This tutorial makes use of the [Isaac Sim Full Warehouse](../../assets/usd_assets_environments.html#isaac-assets-environments-warehouse) for demonstration.

Note

* Stage unit must be in meters.
* A valid [NavMesh](https://docs.omniverse.nvidia.com/extensions/latest/ext_navigation-mesh.html "(in Omniverse Extensions)") is required.

### Enable the Extension[#](#enable-the-extension "Link to this heading")

1. [Enable isaacsim.sensors.rtx.placement extension](../tutorial_sensors_rtx_placement.html#enabling-isp-extension).
2. [Activate camera calibration tool panel](#activate-camera-calibration-tool-panel).

### Create Cameras[#](#create-cameras "Link to this heading")

Cameras under `/World/Cameras` are used to generate the calibration file. Ideally, the cameras are able to view the walkable area of the scene.

> Tip
>
> To add cameras to the stage, follow the [Isaac Sim Camera tutorial](../../robot_setup_tutorials/tutorial_gui_camera_sensors.html#isaac-sim-app-tutorial-gui-camera-sensors).
>
> Alternatively, you can [use IRA to spawn cameras](../tutorial_replicator_agent.html#ira-ui).

### Create Top View Camera[#](#create-top-view-camera "Link to this heading")

The **Top View Camera** supports the following features:

* Capture top view images of the scene.
* Generate FOV polygons of the scene.
* Generate 2D camera locations of each camera within the top view image.

The extension provides a UI to help you create the top view camera:

1. Set the **Scene Root Prim Path**. The top view camera generated by this tool will look at this scene root. In this case, set it to `/Root`.
2. Set the **Floor & Ceiling Height** values to clip the ceiling from the top view camera’s view.

   > Note
   >
   > * In this tutorial, set **Ceiling Height** to `6` to clip the warehouse ceiling.
   > * Because the warehouse floor height is `0`, there’s no need to change the **Floor Height**.[![../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_gui_set_ceiling_height.png](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_gui_set_ceiling_height.png)](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_gui_set_ceiling_height.png)
3. Click **Create**. The top view camera will be generated and its path will be shown in the text field.

   > [![../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_gui_create_top_view_camera.png](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_gui_create_top_view_camera.png)](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_gui_create_top_view_camera.png)
4. Switch the viewport to the new top view camera to verify that it covers the floorplan.

   > [![../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_top_view_image.png](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_top_view_image.png)](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_top_view_image.png)

Tip

To switch the viewport to the top-view camera, click the Camera icon, then click **Cameras > Calibration\_Top\_Camera**.

[![../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_switch_viewport.png](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_switch_viewport.png)](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_switch_viewport.png)

### Set Up the Calibration Tool Attributes[#](#set-up-the-calibration-tool-attributes "Link to this heading")

This step is to enter the information needed for camera calibration.

1. Enter the place information in **Place Info**. In this case, it’s `city=Santa Clara/building=Isaac Sim Warehouse/room=Warehouse`.
2. Set **Raycast Density**, **Minimum FOV Polygon Edge Length**, and **Minimum Area of FOV Polygon Hole to Ignore**. See the [Input Field](#ira-calibration-attribute) for more details. In this case, use the default values.
3. Check the **Create Camera View Images**, **Create FOV Polygon Images**, and **Show FOV Polygon** boxes if these [additional data](#ira-calibration-additional-attribute) are needed.
4. Set **Output Folder Path** by either entering the path or clicking the folder picker icon.

### Generate Calibration Dots[#](#generate-calibration-dots "Link to this heading")

Generate calibration dots for each camera by clicking the **Create Dot Prims** button.

Note

* Calibration dot prims are generated under `/World/Calibration_Dots/[Camera Name]/`, where `[Camera Name]` is the name of the camera.
* For each camera prim under `/World/Cameras`, six calibration dots are generated. The dot prims are used to calculate the projection matrix for each camera.
* You can switch your viewport to any camera’s view to check whether all calibration dots are visible.

### Generate the Calibration File[#](#generate-the-calibration-file "Link to this heading")

1. Generate the calibration file by clicking on the **Generate Calibration File** button. This generates a `calibration.json` file to **Output Folder Path**.
2. After the `calibration.json` file is generated. You can visualize the FOV in the stage by selecting the target camera.

   > ![../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_visualize_fov.png](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_visualize_fov.png)

Note

Your result might look different because it depends on the camera parameters. In this tutorial, the translate of the camera is `(-13.02311, 7.20828, 5.0)`, the orient is `(-55.253, -56.035, -150.088)`, and the camera focal length is `20.94`.

### Generate Top View Image[#](#generate-top-view-image "Link to this heading")

To visualize the generated FOV polygon top view image, generate the image by clicking on **Generate Top View Image** button.

> The Top View Camera’s view will be rendered and output to the `[Output Folder Path]`.
> An `imageMetadata.json` file is also generated to store image metadata.

Note

If **Create FOV Polygon Images** is checked, for each camera there will be an image with a white-shaded FOV polygon from the top view.
The FOV polygon images will be generated under `[Output Folder Path]/Debug/fieldOfViewPolygon`.

[![../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_fov_polygon.png](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_fov_polygon.png)](../../_images/isim_4.5_full_ext-isaacsim.replicator.agent.camera_calibration-5.0.0_viewport_fov_polygon.png)

On this page