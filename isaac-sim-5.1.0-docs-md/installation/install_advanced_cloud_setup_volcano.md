# Volcano Engine Deployment[#](#volcano-engine-deployment "Link to this heading")

## Requirements[#](#requirements "Link to this heading")

Volcano Engine provides veOmniverse services which are fully equipped with Isaac Sim, Isaac Lab, and Isaac Sim assets, all integrated with Nucleus. Additionally, Volcano Engine offers a wealth of ready-to-use USD assets, enabling to leverage high-quality resources for realistic simulations. The requirements for running Omniverse Isaac Sim on Volcano Engine simply are :

* A Volcano Engine account with access to the veOmniverse, which can create a launcher service with GPU support.
* A GPU-accelerated compute-optimized instance with the following recommended specifications:

  > + **GPU**: NVIDIA L40
  > + **Service specification**: 仿真计算ls1n2.1x
  > + **Image**: Ubuntu Server 22.04 LTS

## Setup[#](#setup "Link to this heading")

To launch veOmniverse Server, use the following steps:

1. Go to the [Volcano Engine](https://www.volcengine.com/) homepage. Follow the path in the image to select the veOmniverse product.

   > ![Volcano Engine homepage](../_images/isim_4.5_full_ref_gui_cloud_ve_1.png)
2. Click the login （登陆）button in the top right corner to log in to Volcano Engine.
3. If you haven’t applied for veOmniverse access yet, you will see the interface below. Click the “Apply for Experience”（申请体验）button as shown in the image to request service access from the Volcano team.

   > ![Apply for access](../_images/isim_4.5_full_ref_gui_cloud_ve_2.png)
4. Once you have applied for the access and received approval, you can directly log in to the [veOmniverse console](https://console.volcengine.com/omniverse) and be directed to the launcher page.
5. On the launcher page, as shown in the image below, you can create and manage launcher services that can run NVIDIA Isaac Sim and Omniverse Nucleus.

   > ![Launcher page](../_images/isim_4.5_full_ref_gui_cloud_ve_3.png)
6. Creating a launcher is a simple process. Click the “Create” button in the top left corner to enter the creation page. Fill in the basic information, select the simulation computing service “仿真计算Is1n2.1x” and proceed to create it with payment.

   > ![Creating a launcher](../_images/isim_4.5_full_ref_gui_cloud_ve_4.png)
7. Once the creation is completed, you can manage the launcher services on the list page. Simply copy the IP address and login credentials to access remotely via VDI.

   > ![Launcher services](../_images/isim_4.5_full_ref_gui_cloud_ve_5.png)
8. After logging into the launcher, the system comes pre-installed with commonly used tools such as Isaac Sim and Isaac Lab. These tools are continuously updated and ready for direct use.

On this page