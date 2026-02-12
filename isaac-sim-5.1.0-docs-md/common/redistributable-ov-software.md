# Redistributable Omniverse Software[#](#redistributable-omniverse-software "Link to this heading")

NVIDIA offers the following Omniverse components for distribution at no cost:

1. **Connect SDK** - The devkit for accelerating the development of connectors and converters.
2. **Kit Kernel and Extensions for Configurator Runtime** - These components can be distributed as part of an Omniverse Enterprise subscription for the sole purpose to create and redistribute Digital Product Configurators that run on the NVIDIA Graphics Delivery Network (GDN) service.

## Connect SDK[#](#connect-sdk "Link to this heading")

The Connect SDK is the devkit for accelerating the development of connectors and converters. The Connect SDK binary artifacts are available via an install script in the [NVIDIA-Omniverse/connect-samples GitHub repository](https://github.com/NVIDIA-Omniverse/connect-samples) and includes the required and optional components that make up the Connect SDK.

If you agree to the NVIDIA Omniverse License, you may modify and distribute the Connect SDK libraries subject to the software’s License Terms.

## Kit and Extensions for Configurator Runtime[#](#kit-and-extensions-for-configurator-runtime "Link to this heading")

There are two components that can be distributed for Configurator Runtimes:

1. **Kit Kernel** - This is the core of Kit which provides the base framework to run an application defined by a list of extensions and a configuration file. Kit Kernel is available via a download from Launcher and GitHub. (Available Soon)
2. **Kit Extensions** - We provide a list of extensions which enable you to build a viewer-type application which are redistributable. Kit Extensions for redistribution are shared below.

Configurator Runtime is defined in the License Terms to mean software-based tools or applications that facilitate the customization or modification of digital or physical products by selecting or adjusting the features, components, or design elements of a product through a digital interactive interface. If your configurator falls under this definition, you can redistribute these components. If you are uncertain, please contact us.

Subject to the licensing terms of the Omniverse software and your license type, you can freely distribute the following features applicable to KIT version 105.1.\*:

| Modules | Extension | Version |
| --- | --- | --- |
| Activity Monitor | omni.activity.core  omni.activity.profiler  omni.activity.pump  omni.activity.ui  omni.activity.usd\_resolver | 1.0.1  1.0.2  1.0.0  1.0.21  1.0.1 |
| Animation Runtime | omni.anim.curve  omni.anim.timeline | 105.23.0  105.0.15 |
| Application Window | omni.appwindow | 1.1.1 |
| Miscellaneous | omni.debugdraw  omni.genproc.core  omni.gpu\_foundation  omni.gpucompute.plugins  omni.iray.libs | 0.1.2  105.1.5  0.0.0  0.0.0  0.0.0 |
| Omni Graph Runtime | omni.graph  omni.graph.action  omni.graph.core  omni.graph.exec  omni.graph.io  omni.graph.nodes  omni.graph.scriptnode  omni.graph.tools  omni.graph.ui | 1.106.0  1.55.0  2.139.7  0.2.7  1.5.1  1.106.2  1.1.6  1.41.2  1.47.0 |
| Hydra | omni.hydra.engine.stats  omni.hydra.rtx  omni.hydra.scene\_delegate  omni.hydra.usdrt\_delegate | 1.0.1  0.1.0  0.3.2  7.2.19 |
| Inspection | omni.inspect | 1.0.1 |
| Kit Core | carb.audio  carb.windowing.plugins  omni.kit.actions.core  omni.kit.audiodeviceenum  omni.kit.clipboard  omni.kit.commands  omni.kit.context\_menu  omni.kit.exec.core  omni.kit.helper.file\_utils  omni.kit.hotkeys.core  omni.kit.hydra\_texture  omni.kit.loop-default  omni.kit.mainwindow  omni.kit.notification\_manage  omni.kit.pip\_archive  omni.kit.pipapi  omni.kit.primitive.mesh  omni.kit.property.usd  omni.kit.telemetry  omni.kit.test  omni.kit.uiapp  omni.ramp  omni.resourcemonitor  omni.scene.visualization.core  omni.assets.plugins  omni.client  omni.kit.async\_engine  omni.volume | 0.1.0  1.0.0  1.0.0  1.0.1  1.0.3  1.4.6  1.6.3  0.4.1  0.1.5  1.3.0  1.1.6  0.2.0  1.0.0  1.0.6  0.0.0  0.0.0  1.0.14  3.21.9  0.4.0  0.0.0  0.0.0  105.1.12  105.0.0  105.4.10  0.0.0  1.0.1  0.0.0  0.3.0 |
| Manipulators | omni.kit.manipulator.camera  omni.kit.manipulator.prim  omni.kit.manipulator.selection  omni.kit.manipulator.selector  omni.kit.manipulator.tool.snap  omni.kit.manipulator.transform  omni.kit.manipulator.viewport | 105.0.4  105.0.9  104.0.7  1.0.1  1.3.1  104.6.14  104.0.8 |
| Menus | omni.kit.menu.file  omni.kit.menu.utils | 1.1.7  1.5.3 |
| Raycast | omni.kit.mesh.raycast | 105.3.1 |
| Render | omni.kit.renderer.capture  omni.kit.renderer.core  omni.kit.renderer.imgui  omni.kit.renderer.init  omni.rtx.settings.core  omni.rtx.shadercache.d3d12  omni.rtx.shadercache.vulkan  omni.rtx.window.settings | 0.0.0  0.0.0  0.0.0  0.0.0  0.5.11  1.0.0  1.0.0  0.6.9 |
| Search | omni.kit.search\_core | 1.0.4 |
| Selection | omni.kit.selection | 0.1.2 |
| Stages | omni.kit.stage\_templates | 1.1.19 |
| Viewport | omni.kit.viewport.actions  omni.kit.viewport.bundle  omni.kit.viewport.legacy\_gizmos  omni.kit.menubar.bottom  omni.kit.viewport.menubar.camera  omni.kit.viewport.menubar.core  omni.kit.viewport.menubar.display  omni.kit.viewport.menubar.lighting  omni.kit.viewport.menubar.render  omni.kit.viewport.menubar.resolution  omni.kit.viewport.navigation.camera\_manipulator  omni.kit.viewport.navigation.core  omni.kit.viewport.registry  omni.kit.viewport.utility  omni.kit.viewport.window | 105.0.9  104.0.1  1.0.14  1.0.3  105.1.6  105.0.17  105.0.2  105.0.5  105.1.0  1.1.4  1.0.20  1.0.15  104.0.4  1.0.16  105.1.7 |
| Widgets | omni.kit.widget.browser\_bar  omni.kit.widget.filebrowser  omni.kit.widget.filter  omni.kit.widget.graph  omni.kit.widget.highlight\_label  omni.kit.widget.nucleus\_connector  omni.kit.widget.nucleus\_info  omni.kit.widget.options\_menu  omni.kit.widget.path\_field  omni.kit.widget.prompt  omni.kit.widget.search\_delegate  omni.kit.widget.searchable\_combobox  omni.kit.widget.searchfield  omni.kit.widget.settings  omni.kit.widget.spinner  omni.kit.widget.stage  omni.kit.widget.text\_editor  omni.kit.widget.toolbar  omni.kit.widget.versioning  omni.kit.widget.viewport  omni.kit.widgets.custom | 2.0.8  2.3.34  1.1.2  1.8.2  1.0.1  1.1.0  1.0.1  1.0.5  2.0.7  1.0.5  1.0.5  1.1.1  1.0.3  1.0.3  1.0.5  2.9.2  1.0.2  1.5.6  1.4.4  105.1.2  1.0.5 |
| Window | omni.kit.window.about  omni.kit.window.cursor  omni.kit.window.drop\_support  omni.kit.window.file  omni.kit.window.file\_exporter  omni.kit.window.file\_importer  omni.kit.window.filepicker  omni.kit.window.popup\_dialog  omni.kit.window.preferences  omni.kit.window.property  omni.kit.window.status\_bar  omni.kit.window.title | 1.2.3  1.1.1  1.0.1  1.3.41  2.10.2  1.0.22  1.0.21  2.0.22  1.3.20  1.9.6  0.1.5  1.1.3 |
| Materials | omni.mdl  omni.mdl.neuraylib  omni.mtlx | 0.1.2  0.2.0  0.1.0 |
| Services | omni.services.core  omni.services.facilities.base  omni.services.transport.server.base  omni.services.transport.server.http  omni.services.usd  omni.stats  omni.timeline | 1.6.3  1.0.3  1.1.1  1.3.0  1.1.0  0.0.0  1.0.9 |
| User Interface | omni.ui  omni.ui.scene  omni.ui\_query  omni.uiaudio | 2.16.8  1.6.12  1.1.1  1.0.0 |
| USD | omni.usd  omni.usd.config  omni.usd.core  omni.usd.libs  omni.usd.schema.anim  omni.usd.schema.audio  omni.usd.schema.geospatial  omni.usd.schema.omnigraph  omni.usd.schema.omniscripting  omni.usd.schema.physics  omni.usd.schema.physx  omni.usd.schema.scene.visualization  omni.usd.schema.semantics  omni.usd\_resolver  omni.kit.usd.layers  omni.kit.usd\_undo  usdrt.scenegraph | 1.10.11  1.0.3  1.1.5  1.0.0  0.0.0  0.0.0  0.0.0  1.0.0  1.0.0  0.0.0  0.0.0  2.0.2  0.0.0  1.0.0  2.1.17  0.1.2  7.1.6 |

On this page