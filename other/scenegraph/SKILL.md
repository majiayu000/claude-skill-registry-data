---
name: scenegraph
description: Creates and wires UEFN Scene Graph entities, components and Entity Prefabs from Verse, with read-back and authority checks. Use when a feature needs entities that move, grant items, carry custom cameras or replace a placed-device-only design.
---

# Scene Graph entities in Verse

## Result

Entities are a different object model from placed Creative devices. This skill keeps entity work in one shape: query the entity, add only the components the feature needs, let the server own state, and read the result back before calling it done. Prefabs are reusable entity definitions, not snapshots of a device graph.

## When to use

- A moving actor, projectile, pickup or NPC needs custom behaviour beyond a device.
- A feature needs a camera modifier, an inventory grant or a custom player controller.
- An Entity Prefab must be spawned, queried or changed at runtime.

**When not to use:** configuring a placed Creative device (use `uefn-level-devices`), writing plain Verse with no entities (use `verse`), or deciding which MCP tool exists (use `mcp-tool-contracts`).

## Workflow

1. State what the entity must own: transform, mesh, inventory, camera or behaviour. Do not add components "just in case".
2. Pick the smallest prefab that already exists. Create a new one only when no existing prefab carries the needed component set.
3. Write the component code with server authority for state changes; client changes stay cosmetic.
4. Spawn or query the entity through the Scene Graph API, not by guessing an actor reference.
5. Wait for the spawn or query to resolve before touching the entity's components.
6. Grant items through the entity inventory path, never by inventing a device that is not in the level.
7. Read back the entity's components and values after the change.
8. Destroy test entities in the same script when the check is a lab probe; leave shipped entities in the prefab only.

## Errors (symptom, cause, remedy)

- **Component missing after spawn:** the spawn was not awaited. Wait, then query again.
- **Two clients disagree about position:** state was changed on the client. Move the change to server authority.
- **Item grant does nothing:** the inventory component was absent or the wrong grant path was used. Add the component and retry through the inventory.
- **Prefab changes do not appear:** an instance was edited instead of the prefab. Change the definition and respawn the probe.
- **Camera modifier never applies:** the camera component was added to the wrong entity. Attach it to the player entity and read back.

## See also

`verse`, `uefn-level-devices`, `uefn-mcp-lab-guard`, `uefn-create-use-remove-one-script`, `npc-ai`
