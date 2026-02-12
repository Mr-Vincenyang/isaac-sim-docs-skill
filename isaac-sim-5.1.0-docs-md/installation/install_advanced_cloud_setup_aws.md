# AWS Deployment[#](#aws-deployment "Link to this heading")

## Requirements[#](#requirements "Link to this heading")

The requirements for running NVIDIA Isaac Sim on Amazon Web Services (AWS) are:

1. An AWS account that is able to launch an EC2 instance with RTX GPU support.
2. An Amazon EC2 [key pair](./https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.md) for authentication.
3. An Amazon EC2 [security group](./https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.md) to control access to ports:

   * TCP Port 22 for SSH
   * TCP Port 8443 for NICE DCV
   * TCP Port 49100 for WebRTC streaming
   * UDP Port 47998 for WebRTC streaming
4. [PuTTY](./https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.md), or other SSH terminal client to connect to the AMI instance.
5. [NICE DCV Client](https://www.amazondcv.com) or Remote Desktop app (For Windows EC2 instance).

## Setup[#](#setup "Link to this heading")

Follow these steps to launch an AWS EC2 instance:

1. Navigate to the [AWS Marketplace](https://aws.amazon.com/marketplace/search/results?searchTerms=isaac+sim) and search for “isaac sim”.
2. Select one of the instance type below:

Linux Instance

**NVIDIA Isaac Sim™ Development Workstation (Linux)**

* This will create an EC2 instance based on Ubuntu.

Windows Instance

**NVIDIA Isaac Sim™ Development Workstation (Windows)**

* This will create an EC2 instance based on Windows Server.

3. To deploy an AWS EC2 instance, click the **View purchase options** button.
4. If you have not already subscribed to the software, you will need to *Accept Terms* the first time. (This may take a few minutes to complete.)
5. When the subscription is complete, click the **Continue to Configuration** button.
6. On the *Configure this software* page, click the **Continue to Launch** button.
7. On the *Launch this software* page:

   * Set the **Choose Action** option to **Launch through EC2**.
   * Click the **Launch** button.
8. On the *Launch an instance* page, name your instance.
9. Set the *Instance type* to **g6e.2xlarge**, if not already listed. (Only the g6e.2xlarge instance type is supported.)
10. Set the *Key Pair (login)* to use your pre-configured [key pair](./https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.md).
11. In the *Network settings* section, select the **Select existing security group** option. In the **Common security groups** dropdown, select your [security group](./https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.md).
12. In the **Summary** section on the right side of the page, click **Launch instance**.
13. Locate your named instance in the table. It will take a few moments for the instance state to change from *Initializing* to *Running*. Once it’s running, it’s available to be connected to.

## Connect[#](#connect "Link to this heading")

Follow the instructions below depending on the EC2 instance type selected in the previous section:

Linux Instance

1. Copy the Public IP Address of your instance. You can find this by:

   * Clicking the checkbox next to your instance to select it.
   * In the information panel below the table, find the **Public IPv4 address** and copy it.
2. Open up PuTTY

   * In the *Host Name (or IP Address)* input, paste your instances Public IPv4 address.
   * Expand *Connection > SSH > Auth >* **Credentials**. Browse to the location of your Key Pair, and select it.
   * Select **Open** in the PuTTY dialog to connect.

   Note

   Using the Terminal, you can connect using the command `ssh -i <my_key_pair>.pem ubuntu@<public_ip>`.
3. When you are connected to the AMI, change the password. The password **must** be changed for NICE DCV to connect in a later step.

   * Change the password for the Ubuntu account in order to use the Amazon DCV client. Use the following command to change the password: `sudo passwd ubuntu`.

   Note

   The password needs to be set via SSH each time a new instance is created, this is by design for security.

   * Enter a new password.
   * Check your session is running by using the following command: `sudo dcv list-sessions`. (There should be a ‘console’ session running.)
4. Open the locally installed NICE DCV Client and enter the Public IP Address of your instance in this format `https://<public_ip>:8443`, followed by clicking **Connect**.

   * If you see the Server Identity Check message, click **Trust and Connect**.
   * Log in by entering the username `ubuntu` and the password that was set in a previous step, followed by clicking **Login**.
   * The Ubuntu desktop GUI will now be displayed in the NICE DCV window.

   Note

   You can also use the NICE DCV Web Browser Client by navigating to `https://<public_ip>:8443` on a browser.

Windows Instance

1. Select your instance from the EC2 page and from the toolbar select **Connect**.
2. On the *Connect to instance* page select the **RDP Client** tab.
3. Set your username and then select **Get password**.
4. Upload your private key file associated with the instance and select **Decrypt password**.
5. Use this username and password to log in when you connect with the [NICE DCV Client](https://www.amazondcv.com) or Remote Desktop app.
6. Open the locally installed NICE DCV Client and enter the Public IP Address of your instance in this format `https://<public_ip>:8443`, followed by clicking **Connect**.

   * If you see the Server Identity Check message, click **Trust and Connect**.
   * Log in by entering the username and the password that was set in a previous step, followed by clicking **Login**.
   * The Windows desktop GUI will now be displayed in the NICE DCV window.

   Note

   You can also use the NICE DCV Web Browser Client by navigating to `https://<public_ip>:8443` on a browser.

You have now logged in and your AWS instance is ready for use.

## Running Isaac Sim[#](#running-isaac-sim "Link to this heading")

1. Follow the instructions below depending on the EC2 instance type selected in the previous section:

Linux Instance

1. Open Terminal and run the commands below:

```
sudo chown -R ubuntu.root /opt/IsaacSim
cd ~/IsaacSim
./warmup.sh
./isaac-sim.sh
```

Note

The warm up script may take 15 minutes or longer to complete.

Windows Instance

1. Using the File Explorer, navigate to `C:\IsaacSim`.
2. Run `warmup.bat`.
3. Run `isaac-sim.bat`.

Note

The warm up script may take 15 minutes or longer to complete.

2. Proceed to [Quick Tutorials](../introduction/quickstart_index.html#isaac-sim-intro-quickstart-series) to begin the first Basic Tutorial.

See also

[Using Omniverse AMIs on the AWS Marketplace](https://docs.omniverse.nvidia.com/developer_workstations/latest/aws/overview.html "(in Omniverse Developer Workstations)")

## Running Isaac Sim Container[#](#running-isaac-sim-container "Link to this heading")

1. Follow the instructions below on a Linux EC2 instance:

Linux Instance

1. Open ports for WebRTC Streaming:

```
sudo ufw allow 49100/tcp
sudo ufw allow 47998/udp
```

2. Install the NVIDIA Container Toolkit:

```
# Configure the repository
$ curl -fsSL https://nvidia.github.io/libnvidia-container/gpgkey | sudo gpg --dearmor -o /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg \
    && curl -s -L https://nvidia.github.io/libnvidia-container/stable/deb/nvidia-container-toolkit.list | \
    sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' | \
    sudo tee /etc/apt/sources.list.d/nvidia-container-toolkit.list \
    && \
    sudo apt-get update

# Install the NVIDIA Container Toolkit packages
$ sudo apt-get install -y nvidia-container-toolkit
$ sudo systemctl restart docker

# Configure the container runtime
$ sudo nvidia-ctk runtime configure --runtime=docker
$ sudo systemctl restart docker

# Verify NVIDIA Container Toolkit
$ docker run --rm --runtime=nvidia --gpus all ubuntu nvidia-smi
```

3. Pull the [Isaac Sim Container](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/isaac-sim):

```
$ docker pull nvcr.io/nvidia/isaac-sim:5.1.0
```

4. Create the cached volume mounts on host:

```
$ mkdir -p ~/docker/isaac-sim/cache/main/ov
$ mkdir -p ~/docker/isaac-sim/cache/main/warp
$ mkdir -p ~/docker/isaac-sim/cache/computecache
$ mkdir -p ~/docker/isaac-sim/config
$ mkdir -p ~/docker/isaac-sim/data/documents
$ mkdir -p ~/docker/isaac-sim/data/Kit
$ mkdir -p ~/docker/isaac-sim/logs
$ mkdir -p ~/docker/isaac-sim/pkg
$ sudo chown -R 1234:1234 ~/docker/isaac-sim
```

5. Run the Isaac Sim container with an interactive Bash session:

```
$ docker run --name isaac-sim --entrypoint bash -it --gpus all -e "ACCEPT_EULA=Y" --rm --network=host \
    -e "PRIVACY_CONSENT=Y" \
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

* By using the `-e "ACCEPT_EULA=Y"` flag, you accept the license agreement of the image found at [NVIDIA Omniverse License Agreement](./common/NVIDIA_Omniverse_License_Agreement.md).
* By using the `-e "PRIVACY_CONSENT=Y"` flag, you opt-in to the data collection agreement found at [Data Collection & Usage](./common/data-collection.md). You may opt-out by not setting this flag.
* The `-e "PRIVACY_USERID=<email>"` flag can optionally be set for tagging the session logs.
* Add the `--runtime=nvidia` flag if there are issues detecting the GPU in the container.

6. Start Isaac Sim with native livestream mode:

```
$ PUBLIC_IP=$(curl -s ifconfig.me) && ./runheadless.sh --/app/livestream/publicEndpointAddress=$PUBLIC_IP --/app/livestream/port=49100
```

7. Connect to the same public IP address of the instance using the [Isaac Sim WebRTC Streaming Client](manual_livestream_clients.html#isaac-sim-setup-livestream-webrtc) app.

See also

* [Container Deployment](install_container.html#isaac-sim-setup-remote-headless-container)
* [Livestream Clients](manual_livestream_clients.html#isaac-sim-manual-livestream-client)

On this page