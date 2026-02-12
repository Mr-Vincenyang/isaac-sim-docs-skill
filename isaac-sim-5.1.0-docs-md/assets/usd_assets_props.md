# Prop Assets[#](#prop-assets "Link to this heading")

## Characters[#](#characters "Link to this heading")

Listed below are a few characters available in Isaac-Sim, located in the Content Browser inside the `Isaac Sim` folder.

### Police Man[#](#police-man "Link to this heading")

Male character in police uniform with retargeted skeleton.

[![Police Man](../_images/Adult_Male_Police_04.PNG)](../_images/Adult_Male_Police_04.PNG)

`People/Characters/original_male_adult_police_04/male_adult_police_04.usd` in the Content Browser.[#](#id1 "Link to this image")

### Male Doctor[#](#male-doctor "Link to this heading")

Male character in doctor uniform with retargeted skeleton.

[![Male Doctor](../_images/Adult_Male_Medical_01.PNG)](../_images/Adult_Male_Medical_01.PNG)

`People/Characters/origial_male_adult_medical_01/male_adult_medical_01.usd` in the Content Browser.[#](#id2 "Link to this image")

### Police Woman[#](#police-woman "Link to this heading")

Female character in police uniform with retargeted skeleton.

[![Police Woman](../_images/Adult_Female_Police_02.PNG)](../_images/Adult_Female_Police_02.PNG)

`People/Characters/female_adult_police_02/female_adult_police_02.usd` in the Content Browser.[#](#id3 "Link to this image")

### Construction Worker[#](#construction-worker "Link to this heading")

Male character in construction uniform with retargeted skeleton.

[![Construction Worker](../_images/Adult_Male_Construction_03.PNG)](../_images/Adult_Male_Construction_03.PNG)

`People/Characters/origial_male_adult_construction_03/male_adult_construction_03.usd` in the Content Browser.[#](#id4 "Link to this image")

Note

User can change a character’s clothing color by modifying material’s `Property -> Material and Shader` value

Here is an example of how to change male\_adult\_construction\_03’s safety hat’s color

* First, expand the character on the stage menu and navigate to their `Looks` folder. Example - `/World/male_adult_construction_03/Looks`.
* Next, select your target material (Example - `opaque__plastic__hardhat`) and change material’s `Property -> Material and Shader -> Albedo -> Color Tint` value to adjust character’s color.

[![select male_adult_construction_03's hat's material](../_images/Start_Color_Change_Male_Construction.PNG)](../_images/Start_Color_Change_Male_Construction.PNG)

[![change hat color](../_images/Middle_Color_Change_Male_Construction.PNG)](../_images/Middle_Color_Change_Male_Construction.PNG)

[![change whole body color](../_images/Finish_Color_Change_Male_Construction.PNG)](../_images/Finish_Color_Change_Male_Construction.PNG)

### April Tags[#](#april-tags "Link to this heading")

We provide a simple mdl material that can index into a April Tag mosaic image.

To use, add the material to your stage using `Create->April Tag->`

Then create a mesh cube using `Create->Mesh->Cube` and assign the AprilTag material to that prim

The material has the following parameters which need to be configured:

* `Mosaic texture` The path to the texture that contains the grid of April tag images
* `Tag Size` The width/height of the tag in pixels
* `Tags Per Row` The number of tag images per row in the mosaic
* `Spacing` The number of padding pixels between each tag image
* `Tag ID` The index of the tag to use.

The figure below shows example usage using `tag36h11.png`,
after manually creating the mesh cube and assigning the material as described above.

![April Tag Example Usage](../_images/isaac_april_tag.png)

On this page