# Tencent Cloud Deployment[#](#tencent-cloud-deployment "Link to this heading")

## Requirements[#](#requirements "Link to this heading")

Here are the requirements for running NVIDIA Isaac Sim on Tencent Cloud:

* A Tencent Cloud account with Computing Instance access that is able to create a Virtual Machine with GPU support.
* An Cloud Virtual Machine with the following recommended specifications:

  > + **GPU**: NVIDIA Tesla T4
  > + **Machine type**: [GN7](https://www.tencentcloud.com/document/product/560/19701#GN7)
  > + **Image**: Ubuntu Server 18.04.1 LTS

## Setup[#](#setup "Link to this heading")

To log in to Tencent Cloud, use the following steps:

1. Go to the [Tencent Cloud homepage](https://www.tencentcloud.com/).

   > ![Tencent Cloud homepage](../_images/isaac_cloud_tencent_1.jpg)
2. Click **Log in**.

   > ![Tencent Cloud log in](../_images/isaac_cloud_tencent_2.jpg)
3. Select enterprise user login, click **CAM user sign in**.

   > ![CAM user sign in](../_images/isaac_cloud_tencent_3.jpg)
4. Enter **Root account ID**, **Sub-user name**, and **Password**. Then click **Sign in**.

   > ![Enterprise sign in](../_images/isaac_cloud_tencent_4.jpg)
5. Enter the following page:

   > ![Log in interface](../_images/isaac_cloud_tencent_5.jpg)

To launch the Tencent Cloud Virtual Machine, use the following steps:

1. In the **Products** drop-down tab, click **04 Cloud Virtual Machine**.

   > ![Select Cloud Virtual Machine](../_images/isaac_cloud_tencent_6.jpg)
2. Click **Get Started**.

   > ![Cloud Virtual Machine](../_images/isaac_cloud_tencent_7.jpg)
3. Enter the **Cloud Virtual Machine** page, select **Instances** in the leftmost column, you can create a new instance through the **Create** button, or start an existing instance by using the **Start Up** button. Here, use the **Create** button to create a new instance.

   > ![Create instance](../_images/isaac_cloud_tencent_8.jpg)
4. Enter the **Cloud Virtual Machine (CVM)** interface as follows, and create a cloud service instance.

   > ![CVM](../_images/isaac_cloud_tencent_9.jpg)
5. For Basic configurations, choose **Spot instances** for **T4** graphics card. **China**, **Guangzhou** are selected for the region, **Random** is selected for the Availability Zone. You can also choose according to your needs.

   ![Basic configuration](../_images/isaac_cloud_tencent_10.jpg)
6. For Instance configurations, choose **GPU-based**, **GPU Compute GN7** (that is, **T4** graphics card). For the operating system of the instance, select **Ubuntu**, **18.04** version. Do not check **Install GPU driver automatically**. Select **500GB** or larger capacity for Storage.

   > ![Instance configuration](../_images/isaac_cloud_tencent_11.jpg)
7. After **Select basic configurations** is completed, click **Next: Configure network and host**, and click **Confirm**.
8. To create a network, click **create a VPC** and **a subnet** respectively to create a private network and a subnet. Then follow the prompts. For network **Bandwidth**, select **20Mbps**.

   > Note
   >
   > * When creating a **subnet**, the region selection of **Availability zone** must be the same as **Availability zone** of **Instance configurations** in **Select basic configurations** section.
   >
   > ![CVM network](../_images/isaac_cloud_tencent_12.jpg)
   >
   > ![CVM VPC](../_images/isaac_cloud_tencent_13.jpg)
9. Mandatory. Select **Security Group** to ensure that all the ports required for Isaac Sim remote connection are open. For simplicity, you can choose **Open all ports**. During actual operation, to ensure security, you must select a port that is open to the outside world.

   > Note
   >
   > * Pay special attention here, you must ensure that all the ports required by Isaac Sim are opened and secure.
   > * For details, see [Isaac Sim WebRTC Streaming Client](manual_livestream_clients.html#isaac-sim-setup-livestream-webrtc).
   >
   > ![CVM network security](../_images/isaac_cloud_tencent_14.jpg)
   >
   > ![CVM create security group](../_images/isaac_cloud_tencent_15.jpg)
   >
   > ![CVM configure security group](../_images/isaac_cloud_tencent_16.jpg)
   >
   > ![CVM select security group](../_images/isaac_cloud_tencent_17.jpg)
10. For Other Settings, create a key for **ssh** connections. You can select an existing secret key or create a new secret key. The secret key is a file in **\*.pem** format.

    > ![CVM create key](../_images/isaac_cloud_tencent_18.jpg)
11. After **Config network and host** is complete, click **Next: Confirm configuration**.

    > ![CVM confirm configuration](../_images/isaac_cloud_tencent_19.jpg)
12. After the instance has been created successfully, you can start the instance, and access the instance through the public network IP.
13. See [Container Installation](./install_container.md) to install NVIDIA Drivers and other
    dependencies on the VM.
14. Proceed to [Container Deployment](install_container.html#isaac-sim-setup-remote-headless-container).

On this page