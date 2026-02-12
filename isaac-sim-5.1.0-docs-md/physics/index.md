# Physics[#](#physics "Link to this heading")

On a high-level, simulations with Omniverse™ Physics work as follows:

* The USD Physics schema of robot and environment assets are parsed and corresponding objects are created in the PhysX SDK backend.
* Then, for each discrete-time step of the simulation, Physics advances the PhysX SDK objects given their current state and additional inputs such as, for example, control-policy torques.
* The updated state is written back to USD by default, where the state can be further processed by the user, a reinforcement-learning policy, or other extensions such as the Omniverse RTX Renderer.
* Omniverse™ Physics propagates runtime changes to physics parameters in USD to the PhysX SDK objects.

* [Physics Simulation Fundamentals](./simulation_fundamentals.md)
  + [Physics in USD Schemas](simulation_fundamentals.html#physics-in-usd-schemas)
  + [Simulation Timeline](simulation_fundamentals.html#simulation-timeline)
    - [Configuring Frame Rate](simulation_fundamentals.html#configuring-frame-rate)
    - [Configuring Simulation Timesteps](simulation_fundamentals.html#configuring-simulation-timesteps)
  + [Simulation Components](simulation_fundamentals.html#simulation-components)
    - [Rigid Body](simulation_fundamentals.html#rigid-body)
    - [Colliders](simulation_fundamentals.html#colliders)
    - [Contacts and Friction](simulation_fundamentals.html#contacts-and-friction)
    - [Joints](simulation_fundamentals.html#joints)
  + [Articulation](simulation_fundamentals.html#articulation)
  + [Stepping an OmniGraph with Physics](simulation_fundamentals.html#stepping-an-omnigraph-short-with-physics)
  + [Simulation Residuals](simulation_fundamentals.html#simulation-residuals)
* [Omniverse™ Physics and PhysX SDK Limitations](./physics_resources.md)

## Tools[#](#tools "Link to this heading")

* [Physics Simulation Management](https://docs.omniverse.nvidia.com/kit/docs/omni_physics/latest/extensions/ux/source/omni.physx.ui/docs/dev_guide/sim_management.html "(in Omni Physics)")
* [Physics Inspector](./joint_inspector.md)
* [Physics Static Collision Extension](./physics_static_collision.md)
* [Simulation Data Visualizer](./ext_isaacsim_inspect_physics.md)
* [Physics Debug Window](https://docs.omniverse.nvidia.com/kit/docs/omni_physics/latest/extensions/ux/source/omni.physx.ui/docs/dev_guide/physics_debug_wnd.html "(in Omni Physics)")

## Additional Resources[#](#additional-resources "Link to this heading")

* Omniverse™ Physics [core documentation](https://docs.omniverse.nvidia.com/kit/docs/omni_physics/latest/index.html "(in Omni Physics)") and [programming guide](./https://docs.omniverse.nvidia.com/kit/docs/omni_physics/latest/index.md)
* [USD Physics Schemas](./https://openusd.org/release/api/usd_physics_page_front.md) and PhysX SDK-engine-specific [Physx Schemas](./https://docs.omniverse.nvidia.com/kit/docs/omni_usd_schema_physics/latest/annotated.md)
* Explore further Omniverse [simulation extensions](https://docs.omniverse.nvidia.com/extensions/latest/ext_simulation.html#simoverview "(in Omniverse Extensions)").
* [PhysX SDK](./https://nvidia-omniverse.github.io/PhysX/physx/5.4.2/index.md)
* [Omniverse Visual Debugger](./https://nvidia-omniverse.github.io/PhysX/physx/5.4.2/docs/OmniVisualDebugger.md)
* [Flow: Fluid Dynamics](https://docs.omniverse.nvidia.com/extensions/latest/ext_fluid-dynamics.html "(in Omniverse Extensions)")
* [NVIDIA Warp](./https://nvidia.github.io/warp/index.md)

On this page