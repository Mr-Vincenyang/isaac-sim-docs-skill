# Isaac Sim Asset Browser [Beta][#](#isaac-sim-asset-browser-beta "Link to this heading")

The Isaac Sim Asset Browser allows you to browse and load USD assets into your scene. It is accessible from the **Window > Browser** tab.

[![../_images/isim_4.5_base_ref_gui_asset_browser.png](../_images/isim_4.5_base_ref_gui_asset_browser.png)](../_images/isim_4.5_base_ref_gui_asset_browser.png)

| Ref # | Function | Action |
| --- | --- | --- |
| 1 | Category Menu | Click on the category to see the included assets |
| 2 | Individual Asset | Click **once** to open the left hand option panel; **double click** to directly open the original file; **drag into viewport** to load asset as payload. |
| 3 | Load as Reference Button | Click to load the asset as a reference in the scene |
| 4 | Open File Button | Click to open the original file in the viewport |
| 5 | Variant Options | If the USD file contains variants, you can pre-select the variants before loading the asset |
| 6 | Search Bar | Type to search for assets |
| 7 | File Path | Shows the file path of the selected asset, hover to see the full path if it is shortened |
| 8 | Additional Functions | Click to see a list of additional functions |
| 9 | Option Panel Toggle | Click to open/close the left hand option panel |

## Notes[#](#notes "Link to this heading")

The Asset Browser is in Beta and still have some limitations. Here are some known issues:

* It is recommended to use the [Content Browser](content_browser.html#isaac-sim-app-gui-content-browser) instead of the Isaac Sim Asset Browser.
* When searching, the Asset Browser will search for assets in the current category only. If you want to search for assets in all the categories, make sure click on the **All** category before typing in the search bar.
* Try not to click on other categories while searching, as it will reset the search category and confuse the search results.
* The Asset Browser is currently set to display only USD files. If you wish to see other file types, such as image or text files, you can switch to the [Content Browser](https://docs.omniverse.nvidia.com/extensions/latest/ext_core/ext_content-browser.html "(in Omniverse Extensions)") if you have [Omniverse Nucleus](../reference_material/reference_glossary.html#isaac-sim-glossary-nucleus) installed. Or run the following snippet in the Script Editor to update the Asset Browser settings. Toggle line 6 and 7 depending on your preference. Consult [Modify Carb Settings](../development_tools/carb_settings.html#isaac-sim-carb-settings) for more permanent ways to changing Carb settings.
* For non-USD assets, the only available way to view them is to download it to your local computer for now. Use the Download button provided in the panel, or right click on the thumbnail to download.

```
 1import carb.settings
 2import omni.kit
 3
 4## Change file filters
 5settings = carb.settings.get_settings()
 6settings.set("/exts/isaacsim.asset.browser/data/filter_file_suffixes", [])  # Show all file types
 7# settings.set("/exts/isaacsim.asset.browser/data/filter_file_suffixes", [".usd",".png",".yaml"])  # Show selected file types
 8settings.set("/exts/isaacsim.asset.browser/data/hide_file_without_thumbnails",False)
 9
10## Restart Extension
11omni.kit.app.get_app().get_extension_manager().set_extension_enabled_immediate("isaacsim.asset.browser",False)
12omni.kit.app.get_app().get_extension_manager().set_extension_enabled_immediate("isaacsim.asset.browser",True)
```

Note

The assets are cached for faster loading, so when you change the settings and restart the extension, the browser will still show the cached assets at first. Clicking on each of the categories will trigger the browser to refresh, show the updated assets, and update the cache accordingly.

On this page