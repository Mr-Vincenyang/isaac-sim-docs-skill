# Setup Tips[#](#setup-tips "Link to this heading")

Isaac Sim Modes

[Isaac Sim App Selector](../gui/app_selector.html#isaac-sim-app-selector)

This is a mini-windowed app that will help run any of the modes below.

Isaac Sim Full App

This is the main windowed Isaac Sim application.

It is the first option and default mode to run from the Isaac Sim App Selector.

This mode includes all Isaac Sim extensions and most of them are enabled by default.

Isaac Sim Full Streaming App (via Isaac Sim WebRTC Streaming Client)

This is a headless version of Isaac Sim. It can be run remotely on a workstation with an RTX GPU
and accessed from the [Isaac Sim WebRTC Streaming Client](manual_livestream_clients.html#isaac-sim-setup-livestream-webrtc) app available for Linux, Windows and macOS.

This mode includes all Isaac Sim extensions and most of them are enabled by default.

Isaac Sim Python

This is a mini app to run the Python samples.

* See [Python Environment](../python_scripting/manual_standalone_python.html#isaac-sim-python-environment).

Isaac Sim Launch Scripts

Linux

[Isaac Sim Launch Scripts](#isaac-sim-launch-scripts) that can be run from the Isaac Sim package on Linux[#](#id1 "Link to this table")

| Script | Description |
| --- | --- |
| `isaac-sim.selector.sh` | Isaac Sim Selector mini app |
| `isaac-sim.sh` | Isaac Sim full app |
| `isaac-sim.streaming.sh` | Isaac Sim headless full app with Isaac Sim WebRTC Streaming Client service |
| `isaac-sim.fabric.sh` | Isaac Sim full app with *Fabric* enabled |
| `isaac-sim.xr.vr.sh` | Isaac Sim base app with XR and VR enabled |
| `jupyter_notebook.sh` | Isaac Sim Jupyter Notebook executable |
| `python.sh` | Isaac Sim Python executable |
| `setup_python_env.sh` | Isaac Sim Python environment setup |
| `setup_conda_env.sh` | Isaac Sim Conda environment setup |
| `clear_caches.sh` | Script to clear local caches |
| `post_install.sh` | Script to be run once after install |
| `warmup.sh` | Script to warm up the shader cache |

Windows

[Isaac Sim Launch Scripts](#isaac-sim-launch-scripts) that can be run from the Isaac Sim package on Windows[#](#id2 "Link to this table")

| Script | Description |
| --- | --- |
| `isaac-sim.selector.bat` | Isaac Sim Selector mini app |
| `isaac-sim.bat` | Isaac Sim full app |
| `isaac-sim.streaming.bat` | Isaac Sim headless full app with Isaac Sim WebRTC Streaming Client service |
| `isaac-sim.fabric.bat` | Isaac Sim full app with *Fabric* enabled |
| `isaac-sim.xr.vr.bat` | Isaac Sim base app with XR and VR enabled |
| `python.bat` | Isaac Sim Python executable |
| `setup_python_env.bat` | Isaac Sim Python environment setup |
| `clear_caches.bat` | Script to clear local caches |
| `post_install.bat` | Script to be run once after install |
| `warmup.bat` | Script to warm up the shader cache |

Docker (x86\_64)

[Isaac Sim Launch Scripts](#isaac-sim-launch-scripts) that can be run from the Isaac Sim container[#](#id3 "Link to this table")

| Script | Description |
| --- | --- |
| `runapp.sh` | Script to run Isaac Sim as a windowed app |
| `runheadless.sh` | Script to run Isaac Sim headless with Isaac Sim WebRTC Streaming Client service |
| `jupyter_notebook.sh --allow-root` | Isaac Sim Jupyter Notebook executable |
| `python.sh` | Isaac Sim Python executable |
| `setup_python_env.sh` | Isaac Sim Python environment setup |
| `setup_conda_env.sh` | Isaac Sim Conda environment setup |
| `clear_caches.sh` | Script to clear local caches |
| `warmup.sh` | Script to warm up the shader cache |

Docker (aarch64)

[Isaac Sim Launch Scripts](#isaac-sim-launch-scripts) that can be run from the Isaac Sim container[#](#id4 "Link to this table")

| Script | Description |
| --- | --- |
| `runapp.sh` | Script to run Isaac Sim as a windowed app |
| `python.sh` | Isaac Sim Python executable |
| `setup_python_env.sh` | Isaac Sim Python environment setup |
| `setup_conda_env.sh` | Isaac Sim Conda environment setup |
| `clear_caches.sh` | Script to clear local caches |
| `warmup.sh` | Script to warm up the shader cache |

Isaac Sim CLI Launch flags

Flags that can be used to launch Isaac Sim[#](#id5 "Link to this table")

| Flag | Description |
| --- | --- |
| `--/path/to/key=value` | instruct to supersede configuration key with given value. |
| `--clear-cache` | Clear $cache folder before starting. |
| `--clear-data` | Clear $data folder before starting. |
| `--disable-ext-startup` | Do not startup any extensions, only load them. |
| `--enable EXT_ID` | Enable extension (short hand to add extension to enabled list). |
| `--exec SCRIPT ARGS..., -e SCRIPT ARGS...` | execute a console command on startup |
| `--ext-folder PATH` | Add extension folder to look extensions in. |
| `--ext-path PATH` | Add direct extension path (allows adding single extension). |
| `--ext-precache-mode` | Only resolve and download all extensions, exit right after. |
| `--help`, `-h` | this help message |
| `--info`, `-v` | show info log output in console |
| `--list-exts` | List all local extensions and quit. |
| `--list-registry-exts` | List all registry extensions and quit. |
| `--merge-config, -m=<file>` | merge configuration file. |
| `--portable` | Enable portable mode. Portable root defaults to ${kit} path. |
| `--portable-root PATH` | Enable portable mode and place data/cache/logs folders there. |
| `--publish EXT_ID` | Publish extension to the registry and quit. |
| `--publish-overwrite` | Allow overwriting extension in registry when publishing. |
| `--reset-user` | Do not load persistent settings from user.config file. |
| `--unpublish EXT_ID` | Unpublish extension from the registry and quit. |
| `--update-exts` | Look for latest versions in extension registry and update for all enabled extensions. |
| `--verbose`, `-vv` | show verbose log output in console |
| `--wait-debugger`, `-d` | Suspend execution and wait for debugger to attach. |

Differences Between Workstation And Docker

Differences Between Workstation And Docker

There are two methods to install Isaac Sim:

1. [Workstation Installation](install_workstation.html#isaac-sim-app-install-workstation) is recommended for **Workstation** users.
2. [Container Installation](install_container.html#isaac-sim-app-install-container) is recommended for remote headless servers or the Cloud using a **Docker** container.

Note

Here are the main differences between Workstation and Docker installations:

* The Isaac Sim Docker container does not include Nucleus and will access assets directly from the Cloud by default.
* The recommnded root folder of the workstation package is at **~/isaacsim** or **C:\isaacsim**, while the root folder in the Docker container is **/isaac-sim**.
* See [Location for Isaac Sim app](#isaac-sim-misc-paths) for differences in common paths.

Common Path Locations

Location for Isaac Sim app

Linux

```
~/isaacsim
```

Windows

```
C:\isaacsim
```

Docker

```
/isaac-sim
```

Location for Isaac Sim logs

Linux

```
~/.nvidia-omniverse/logs/Kit/Isaac-Sim
```

Windows

```
%userprofile%\.nvidia-omniverse\logs\Kit\Isaac-Sim
```

Docker

```
/root/.nvidia-omniverse/logs/Kit/Isaac-Sim
```

Location for Isaac Sim shader cache

Linux

```
~/.cache/ov/Kit
```

Windows

```
%userprofile%\AppData\Local\ov\cache\Kit
```

Docker

```
/root/.cache/ov/Kit
```

Location for Isaac Sim configs

Linux

```
~/.local/share/ov/data/Kit/Isaac-Sim
```

Windows

```
%userprofile%\AppData\Local\ov\data\Kit\Isaac-Sim
```

Docker

```
/root/.local/share/ov/data/Kit/Isaac-Sim
```

Multi-GPU

Multi-GPU

Multi-GPU support and specific GPU settings can be activated via usual configurations methods, either via command line …

```
./isaac-sim.sh --/renderer/multiGpu/enabled=true
```

…or via kit configuration in python…

```
import carb.settings

settings = carb.settings.get_settings()

# set different types into different keys
# guideline: each extension puts settings in /ext/[ext name]/ and lists them extension.toml for discoverability
settings.set("/renderer/multiGPU/enabled", True)
```

Some useful settings include, but are not limited to….

* `/renderer/multiGpu/Enabled=true` enables multiple GPUs for rendering
* `/renderer/multiGpu/autoEnable=true` enables multi GPU rendering if available
* `/renderer/multiGpu/maxGpuCount=2` sets the maximum number of GPUs to be allocated for rendering
* `/renderer/activeGpu=0` sets the active GPU according to nvidia-smi

Assets

Local Assets Packs

Isaac Sim [Local Assets Packs](#isaac-sim-setup-assets-content-pack) are available to be used locally and in an air-gapped environment.

1. Download the **Isaac Sim Assets Complete Pack** from the [Latest Release](download.html#isaac-sim-latest-release) section.
   The example below shows using aria2 to download the complete assets zip file.

Linux

```
sudo apt install aria2
cd ~/Downloads
aria2c "https://download.isaacsim.omniverse.nvidia.com/isaac-sim-assets-complete-5.1.0.zip.001"
aria2c "https://download.isaacsim.omniverse.nvidia.com/isaac-sim-assets-complete-5.1.0.zip.002"
aria2c "https://download.isaacsim.omniverse.nvidia.com/isaac-sim-assets-complete-5.1.0.zip.003"
```

Windows

```
winget install --id=aria2.aria2 -e
cd %USERPROFILE%/Downloads
aria2c "https://download.isaacsim.omniverse.nvidia.com/isaac-sim-assets-complete-5.1.0.zip.001"
aria2c "https://download.isaacsim.omniverse.nvidia.com/isaac-sim-assets-complete-5.1.0.zip.002"
aria2c "https://download.isaacsim.omniverse.nvidia.com/isaac-sim-assets-complete-5.1.0.zip.003"
```

2. Unzip packages to a folder.

Linux

```
mkdir ~/isaacsim_assets
cd ~/Downloads
cat isaac-sim-assets-complete-5.1.0.zip.001 isaac-sim-assets-complete-5.1.0.zip.002 isaac-sim-assets-complete-5.1.0.zip.003 > isaac-sim-assets-complete-5.1.0.zip
unzip "isaac-sim-assets-complete-5.1.0.zip" -d ~/isaacsim_assets
```

Windows

```
mkdir C:\isaacsim_assets
cd %USERPROFILE%/Downloads
copy /b isaac-sim-assets-complete-5.1.0.zip.001 + isaac-sim-assets-complete-5.1.0.zip.002 + isaac-sim-assets-complete-5.1.0.zip.003 isaac-sim-assets-complete-5.1.0.zip
tar -xvzf "isaac-sim-assets-complete-5.1.0.zip" -C C:\isaacsim_assets
```

Note

All three assets packs are required and they need to be combined into a single root folder (e.g. *~/isaacsim\_assets/Assets/Isaac/5.1*).

This root folder (*~/isaacsim\_assets/Assets/Isaac/5.1*) must contain both the *NVIDIA* and *Isaac* folders.

3. Follow the instructions to [setup Isaac Sim](install_workstation.html#isaac-sim-install-workstation), then edit the **isaacsim.exp.base.kit** file.

Linux

Edit the **/home/<username>/isaacsim/apps/isaacsim.exp.base.kit** file and add the settings below:

```
[settings]
persistent.isaac.asset_root.default = "/home/<username>/isaacsim_assets/Assets/Isaac/5.1"

exts."isaacsim.gui.content_browser".folders = [
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Robots",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/People",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/IsaacLab",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Props",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Environments",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Materials",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Samples",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Sensors",
]

# The lines below are optional. It is recommended to use the Content Browser instead.
exts."isaacsim.asset.browser".folders = [
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Robots",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/People",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/IsaacLab",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Props",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Environments",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Materials",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Samples",
    "/home/<username>/isaacsim_assets/Assets/Isaac/5.1/Isaac/Sensors",
]
```

Windows

Edit the **C:/isaacsim/apps/isaacsim.exp.base.kit** file and add the settings below:

```
[settings]
persistent.isaac.asset_root.default = "C:/isaacsim_assets/Assets/Isaac/5.1"

exts."isaacsim.gui.content_browser".folders = [
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Robots",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/People",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/IsaacLab",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Props",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Environments",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Materials",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Samples",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Sensors",
]

# The lines below are optional. It is recommended to use the Content Browser instead.
exts."isaacsim.asset.browser".folders = [
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Robots",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/People",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/IsaacLab",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Props",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Environments",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Materials",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Samples",
    "C:/isaacsim_assets/Assets/Isaac/5.1/Isaac/Sensors",
]
```

4. Run Isaac Sim with the flag below to use the local assets.

Linux

```
./isaac-sim.sh --/persistent/isaac/asset_root/default="/home/<username>/isaacsim_assets/Assets/Isaac/5.1"
```

Windows

```
.\isaac-sim.bat --/persistent/isaac/asset_root/default="C:/isaacsim_assets/Assets/Isaac/5.1"
```

Note

* The persistent.isaac.asset\_root.default setting can either be set in the .kit settings file (Step 3) or via commandline (Step 4). The default is set to https://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1
* The persistent.isaac.asset\_root.default setting is used in the Python code that calls the get\_assets\_root\_path\_async` or get\_assets\_root\_path` functions.
* The exts.”isaacsim.gui.content\_browser”.folders setting is used in the [Content Browser](../utilities/content_browser.html#isaac-sim-app-gui-content-browser).
* The exts.”isaacsim.asset.browser”.folders setting is used in the [Isaac Sim Asset Browser](../utilities/asset_browser.html#isaac-sim-app-gui-asset-browser). It is recommended to use the Content Browser instead

Assets Check

In the Isaac Sim app, to verify the access to the assets, go to the **Isaac Sim Assets** Browser tab. Then click the “Gear” icon and select **Check Default Assets Root Path**.

![../_images/isim_4.5_base_ref_gui_assets_check.png](../_images/isim_4.5_base_ref_gui_assets_check.png)

If manually downloading the assets pack from the previous section, the logs should show:

Linux

```
[139.213s] Checking for Isaac Sim Assets...
[139.218s] Isaac Sim assets found: /home/<username>/isaacsim_assets/Assets/Isaac/5.1
```

Windows

```
[139.213s] Checking for Isaac Sim Assets...
[139.218s] Isaac Sim assets found: C:\isaacsim_assets\Assets\Isaac\5.0
```

By default, the logs should show:

```
[139.213s] Checking for Isaac Sim Assets...
[139.218s] Isaac Sim assets found: https://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/5.1
```

Docker

Save Isaac Sim Configs on Local Disk

To keep Isaac Sim configuration and data persistent when running in a container, use the flags below
when running the Docker container.

```
-v ~/docker/isaac-sim/cache/main:/isaac-sim/.cache:rw                    #For cache
-v ~/docker/isaac-sim/cache/computecache:/isaac-sim/.nv/ComputeCache:rw  #For cache
-v ~/docker/isaac-sim/logs:/isaac-sim/.nvidia-omniverse/logs:rw          #For log files
-v ~/docker/isaac-sim/config:/isaac-sim/.nvidia-omniverse/config:rw      #For config files
-v ~/docker/isaac-sim/data:/isaac-sim/.local/share/ov/data:rw            #For data
-v ~/docker/isaac-sim/pkg:/isaac-sim/.local/share/ov/pkg:rw              #For apps
-u 1234:1234                                                             #To set user permissions
```

```
$ sudo docker run --name isaac-sim --entrypoint bash -it --gpus all -e "ACCEPT_EULA=Y" --rm --network=host \
-v ~/docker/isaac-sim/cache/main:/isaac-sim/.cache:rw \
-v ~/docker/isaac-sim/cache/computecache:/isaac-sim/.nv/ComputeCache:rw \
-v ~/docker/isaac-sim/logs:/isaac-sim/.nvidia-omniverse/logs:rw \
-v ~/docker/isaac-sim/config:/isaac-sim/.nvidia-omniverse/config:rw \
-v ~/docker/isaac-sim/data:/isaac-sim/.local/share/ov/data:rw \
-v ~/docker/isaac-sim/pkg:/isaac-sim/.local/share/ov/pkg:rw \
-u 1234:1234 \
nvcr.io/nvidia/isaac-sim:5.1.0
```

Note

These flags will use the use Home folder to save the Isaac Sim cache, logs, config and data.

Problem Connecting to Docker Container

To resolve some problems connecting to a Docker container, try using the **–network=host** flag
when running the Docker container.

```
$ sudo docker run --gpus all -e "ACCEPT_EULA=Y" --rm --network=host nvcr.io/nvidia/isaac-sim:5.1.0
```

Note

This flag is needed to connect to a Nucleus server.

Reading the Logs in a Container

To ensure NVIDIA Isaac Sim is running in a container, you can read the logs:

1. If the NVIDIA Isaac Sim container is on a remote machine, SSH into the Docker host using a terminal.
Run this command from where your pem key folder is; replace the `<public_ip_address>` with your
instance or remote host IP address:

```
$ ssh -i "yourkey.pem" ubuntu@<public_ip_address>
```

2. Access the running container as follows:

```
$ docker exec -it <container_id_or_name> bash
$ cd /root/.nvidia-omniverse/logs/Kit/Isaac-Sim/<version_number>
```

Restarting the Container

The steps below are used to restart a headless container.

1. SSH into the host machine or AWS instance running the NVIDIA Isaac Sim Container.

```
$ ssh -i "<ssh_key_name>.pem" ubuntu@<public_ip_address>
```

2. List all running containers and find the container ID running NVIDIA Isaac Sim.

```
$ sudo docker ps
CONTAINER ID        IMAGE
823686a7036d      nvcr.io/nvidia/isaac-sim...2021.2.1
```

3. Restart the container.

```
$ sudo docker restart [CONTAINER ID]
```

4. View the Docker logs.

```
$ sudo docker logs [CONTAINER ID]
```

Restart NVIDIA Isaac Sim inside Docker

If you want to restart NVIDIA Isaac Sim while keeping Docker running, you must start the Docker with
Bash as the entrypoint so that you can manually start or stop NVIDIA Isaac Sim.

1. Start the Docker with Bash, and start NVIDIA Isaac Sim manually.

```
$ sudo docker run -it --entrypoint bash --gpus all -e "ACCEPT_EULA=Y" --rm --network=host nvcr.io/nvidia/isaac-sim:5.1.0
$ ./runheadless.sh
```

2. Proceed to [Isaac Sim WebRTC Streaming Client](manual_livestream_clients.html#isaac-sim-setup-livestream-webrtc) to live stream NVIDIA Isaac Sim remotely.

3. When you need to exit, in a separate terminal start an interactive bash session inside the same
container that’s running the headless server and kill the NVIDIA Isaac Sim related processes.

```
$ docker exec -it <container_id> bash
$ pkill omniverse-kit
```

4. Restart NVIDIA Isaac Sim.

```
$ ./runheadless.sh
```

Save Docker Image

If you made significant changes inside the Docker, for example, installed ROS or other libraries, you may want to save the Docker image so that you can restart the Docker without having to reinstall everything.

1. Find the container’s id and commit it.

```
$ docker ps
$ docker commit <CONTAINER ID> <new docker name>
```

2. To reload a specific docker:

```
$ docker run -it --entrypoint bash --gpus all -e "ACCEPT_EULA=Y" --rm --network=host -d <new Docker name>
```

Create a Cached Docker Image

Creating a local cached image of Isaac Sim will help improve the load times of running Isaac Sim in a container as well as having custom pre-installed dependencies.

1. To create this cached image, first pull and run the latest Isaac Sim container from NGC.

```
$ docker pull nvcr.io/nvidia/isaac-sim:5.1.0
$ docker run --name isaac-sim --entrypoint bash -it --rm --gpus all --network=host \
    -e "ACCEPT_EULA=Y" -e "PRIVACY_CONSENT=Y" \
    nvcr.io/nvidia/isaac-sim:5.1.0
```

2. Install any dependencies (e.g. ROS or other libraries) and warm up the shader cache.

```
$ ./python.sh -m pip install stable-baselines3 tensorboard
$ ./python.sh standalone_examples/api/isaacsim.simulation_app/hello_world.py -v
$ ./runheadless.sh -v --/app/quitAfter=1000
```

3. Create the cached Docker image.

```
$ docker commit isaac-sim isaac-sim-cached
```

4. Save the Docker image to a compressed archive to transfer it to another machine, if needed.

```
$ docker save isaac-sim-cached | gzip > isaac-sim-cached.tar.gz
```

5. Load the compressed archive as a Docker image.

```
$ docker load -i isaac-sim-cached.tar.gz isaac-sim-cached
```

6. Run this cached image.

```
$ docker run --name isaac-sim-cached --entrypoint bash -it --gpus all --rm --network=host \
    -e "ACCEPT_EULA=Y" -e "PRIVACY_CONSENT=Y" \
    isaac-sim-cached
```

Setting up Docker

Once you have Docker on Linux installed, follow the instructions at [Post-installation steps for Linux](https://docs.docker.com/engine/install/linux-postinstall) to set it up so you would not need to use *sudo* to run a Docker container.

Mount a Folder to the Container

To add data from the host machine to a container, mounting a folder is needed.

```
$ sudo docker run --gpus all --rm -e "ACCEPT_EULA=Y" -v ~/docker/isaac-sim/documents:/root/Documents:rw nvcr.io/nvidia/isaac-sim:5.1.0
```

Note

Can now copy files to docker/isaac-sim/documents in your Home folder and it will show up in the Isaac Sim container at /root/Documents.

Cloud

Getting IP Addresses of AWS EC2 Instance

To get the public and private IP addresses of an AWS EC2 instance, go to the **Instances** section of the **EC2 Dashboard** and select the instance. See the image below for an example of the Private and Public IPs:

![../_images/isaac_main_aws_ip_address.png](../_images/isaac_main_aws_ip_address.png)

SSH into the AWS EC2 Instance

If you need to directly access an AWS EC2 instance that was created from the deployment above, run these steps to SSH into the instance:

```
$ ssh -i "<ssh_key_name>.pem" ubuntu@<public_ip_address>
```

Creating AWS Access Key

Create an AWS Access Key by following the instructions here:

> [Managing access keys (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_CreateAccessKey)

Creating SSH Key

**On Linux**

1. Run:

```
$ mkdir ~/.ssh
$ chmod 700 ~/.ssh
$ ssh-keygen -t rsa
```

2. Enter your passphrase twice.
3. Your public key is at **.ssh/id\_rsa.pub** in your home folder and private key at **.ssh/id\_rsa**.

**On Windows**

1. Download [PuTTYgen](https://www.puttygen.com).
2. Launch PuTTYgen, and click on “Generate a public/private key pair”.
3. Click on “Save public key” and name the file “${ssh\_key\_name}.pub”. This is your Public Key file.
4. From the “Conversions” menu, select “Export OpenSSH key” and name the file “${ssh\_key\_name}.pem”. This is your Private Key file.
5. Edit the properties of the “${ssh\_key\_name}.pem” file.

   > * Go to security settings, click “Advanced”
   > * Remove inheritance
   > * Set current user as owner of the file and full permissions to only that user.
   > * This is to prevent permission errors when trying to SSH into the instance

Nucleus

Assets on Nucleus

To access the Isaac Sim assets, access to the Internet is required.

Note

* Our Isaac Sim assets is also available in the main **/NVIDIA/Assets/Isaac** folder in every Nucleus server.

Setting the Default Nucleus Server

1. To set the default Nucleus server when running natively, open the `user.config.json` file for editing and locate the following line:

```
"persistent": {
    "isaac": {
        "asset_root": {
            "default": "omniverse://localhost/NVIDIA/Assets/Isaac/5.1",
        }
    },
},
```

2. Change `localhost` to the IP address of the Nucleus server.

Note

* Location of `user.config.json` file:

  > + Linux: `~/.local/share/ov/data/Kit/Isaac-Sim/5.0/user.config.json`
  > + Windows: `C:\Users\{username}\AppData\Local\ov\data\Kit\Isaac-Sim\5.0\user.config.json`
* The folder in the **persistent/isaac/asset\_root/default** setting should contain both the **Isaac** and the **NVIDIA** folder.

3. You could also run Isaac Sim with this flag:

```
--/persistent/isaac/asset_root/default="omniverse://<ip_address>/NVIDIA/Assets/Isaac/5.1"
```

4. To set the default Nucleus server when running in Docker, use the flag `-e "OMNI_SERVER=omniverse://<ip_address>/NVIDIA/Assets/Isaac/5.1"`, where `<ip_address>` is the IP address of the Nucleus server.

```
$ sudo docker run --gpus all -e "ACCEPT_EULA=Y" -e "OMNI_SERVER=omniverse://<ip_address>/NVIDIA/Assets/Isaac/5.1" --rm --network=host nvcr.io/nvidia/isaac-sim:5.1.0
```

Setting the Default Username and Password for Connecting to the Nucleus Server

1. Use the following commands to set the default credentials when running natively:

```
$ export OMNI_USER=<username>
$ export OMNI_PASS=<password>
```

2. To set the default credentials when running in Docker, use the flag `-e "OMNI_USER=<username>" -e "OMNI_PASS=<password>"` (the default is “admin” for each).

```
$ sudo docker run --gpus all -e "ACCEPT_EULA=Y" -e "OMNI_USER=<username>" -e "OMNI_PASS=<password>" --rm --network=host nvcr.io/nvidia/isaac-sim:5.1.0
```