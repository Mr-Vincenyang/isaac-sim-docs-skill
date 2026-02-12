# Alibaba Cloud Deployment[#](#alibaba-cloud-deployment "Link to this heading")

## Requirements[#](#requirements "Link to this heading")

The requirements for running NVIDIA Isaac Sim on Alibaba Cloud are:

* An Alibaba Cloud account with ECS Instance access that is able to create a Virtual Machine with GPU support.
* A GPU-accelerated compute-optimized instance with the following recommended specifications:

  > + **GPU**: NVIDIA Tesla T4
  > + **Instance type**: ecs.gn6i-c40g1.10xlarge
  > + **Image**: Ubuntu Server 18.04 LTS

## Setup[#](#setup "Link to this heading")

To launch the Alibaba ECS Instance, use the following steps:

1. Go to the [Alibaba Cloud homepage](https://us.alibabacloud.com/). Click **Log In**.
2. Select **RAM User** to log in.

   > ![Alibaba Cloud log in](../_images/isaac_cloud_alibaba_1.jpg)
3. As shown in the figure below, click the upper left corner, select **Cloud Server ECS**, click **Instance**, and click **Create Instance** to enter the instance creation interface.

   > ![Create instance entry](../_images/isaac_cloud_alibaba_2.gif)
   >
   > ![Create instance UI](../_images/isaac_cloud_alibaba_3.jpg)
4. Create instance - basic configuration.

   > As shown in the figure below, the basic configuration (configure as needed):
   >
   > * Choose payment mode.
   > * Select the region and available area.
   > * Select the instance, here select **T4** GPU.
   > * The usage time of preemptible instances.
   > * Number of purchased instances: **1**.
   > * Select image: **Ubuntu**, **18.04 64 bit**.
   > * Select storage, and set the cloud disk size to **500G**.
   > * Click **Next: Network and Security Groups**.
   > ![Basic config](../_images/isaac_cloud_alibaba_4.gif)
5. Create instance - Network and Security Group as shown below, network and security group (configure as needed).

   > ![Network and security group](../_images/isaac_cloud_alibaba_5.gif)
6. Select the network, you can select an existing network, such as **isaac-sim-vpc-sh / vpc-uf6uov4wgyl1ru928mlbk** in this example. Or create a new **VPC**, click **Go to the console to create>**. A new **private network** can be created.
7. Select a security group, you can select an existing security group, such as **isaac-sim-open-all-ports/sg-uf6ix68ocmepok99yn2v** in this example. Or create a new security group, click **New Security Group>**. You can create a new **Security Group**.

   > Note
   >
   > * Pay special attention here to ensure that all the ports required by Isaac Sim are opened and secure.
   > * For details, see [Isaac Sim WebRTC Streaming Client](manual_livestream_clients.html#isaac-sim-setup-livestream-webrtc).
   >
   > ![Streaming ports](../_images/isaac_cloud_alibaba_6.jpg)
8. Open ports as needed.

   > ![Open network ports](../_images/isaac_cloud_alibaba_7.jpg)
9. Click **Next: System Configuration**.
10. Create instance - system configuration as shown below, the system configuration (configure as needed).

    > * Login credentials, select **key pair**.
    > * Login name, select **root**.
    > * Key pair, you can choose an existing key, or create a new key, the key is a file in **.pem** format.
    > * Instance name.
    > * Click **Next: Group Settings**.
    > ![System configuration](../_images/isaac_cloud_alibaba_8.gif)
11. Create instance - group configuration.

    > * The default setting is good.
    > * Click **Confirm Order**.
12. Confirm the order.

    > * Click **Create instance**.
    > ![Create instance](../_images/isaac_cloud_alibaba_9.jpg)
13. After the instance has been created successfully, you can start the instance, and access the instance through the public network IP.

    > ![Run instance](../_images/isaac_cloud_alibaba_10.jpg)
14. See [Container Installation](./install_container.md) to install NVIDIA drivers and other
    dependencies on the VM.
15. Proceed to [Container Deployment](install_container.html#isaac-sim-setup-remote-headless-container).

On this page