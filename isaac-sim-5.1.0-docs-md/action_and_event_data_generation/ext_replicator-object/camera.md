# Camera[#](#camera "Link to this heading")

If a mutable has an attribute `type` of `camera`, it’s a camera. Typically, a basic pinhole camera model is used.

Required attributes of a camera:

| Name | Type |
| --- | --- |
| camera\_parameters | dict |

`camera_parameters` is a dictionary with the following six required keys:

| Name | Type |
| --- | --- |
| screen\_width | int |
| screen\_height | int |
| focal\_length | numeric |
| horizontal\_aperture | numeric |
| near\_clip | numeric |
| far\_clip | numeric |

## Pinhole Model[#](#pinhole-model "Link to this heading")

3D objects are projected onto a 2D plane, like this:

[![../../_images/isim_5.0_replicator_ext-isaacsim.replicator.object-0.4.2_viewport_camera-1.png](../../_images/isim_5.0_replicator_ext-isaacsim.replicator.object-0.4.2_viewport_camera-1.png)](../../_images/isim_5.0_replicator_ext-isaacsim.replicator.object-0.4.2_viewport_camera-1.png)

Looking from a top view, towards the negative Y-axis:

[![../../_images/isim_5.0_replicator_ext-isaacsim.replicator.object-0.4.2_viewport_camera-2.png](../../_images/isim_5.0_replicator_ext-isaacsim.replicator.object-0.4.2_viewport_camera-2.png)](../../_images/isim_5.0_replicator_ext-isaacsim.replicator.object-0.4.2_viewport_camera-2.png)

In the picture, f, which is the distance from the camera to the projection plane, is `focal_length`. hA is the distance from the left edge (upper end) to the right edge (lower end) and stands for `horizontal_aperture`.

`near_clip` and `far_clip` define two planes perpendicular to the line of vision between which you can observe things.

## Assumptions[#](#assumptions "Link to this heading")

The following assumptions are made in frame of reference and conversion from/to other common representations.

If no transform operator is applied on the camera, the Y-axis points upwards and X-axis points to the right. The camera looks towards negative direction of the Z-axis.

On this page