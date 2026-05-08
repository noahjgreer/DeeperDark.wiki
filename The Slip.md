# Overview
The Slip is a custom dimension added by DeeperDark. It is a surreal, room-based environment generated from handcrafted structure templates rather than typical terrain noise. Entry into The Slip requires constructing and activating a portal in the **End** dimension.

# Getting There

## Portal Construction (End → Slip)
The entry portal is built in the **End** dimension. The structure consists of a **5×5 frame of Blue Ice** with a **3×3 water center**. To activate the portal, use a **Water Bucket** on the center section of a valid Blue Ice frame.

Upon activation:
- A Light block is placed above the center of the portal.
- Portal, snowflake, and other visual particles begin emitting.
- The water blocks in the center are contained so they do not flow outward.

## Portal Construction (Slip → Overworld)
Vertical portals within The Slip allow return to the Overworld. These portals also use a **5×5 Blue Ice frame**, but they are oriented vertically (like a Nether portal). Activation requires using **Flint & Steel** on a **Packed Ice** block within the frame.

The portal can be oriented either North–South or East–West. Upon activation, a corresponding destination waypoint is created in the Overworld, marked with **Blue Ice** and **Wildflowers**.

# Coordinate Scaling
The Slip uses a **64:1 coordinate scale** relative to the Overworld:

- **End → Slip**: coordinates are divided by 64.
- **Slip → Overworld**: coordinates are multiplied by 64.

This means a player at position (640, y, 640) in the End will arrive near (10, y, 10) in The Slip, and leaving The Slip at (10, y, 10) will place them around (640, y, 640) in the Overworld. When searching for an existing return portal, the game extends its search radius to account for this scaling (up to 192 blocks).

# Portal Cooldown
After teleporting through any Slip portal, a **100-tick (5-second) cooldown** is applied. During this window the player cannot teleport again, preventing immediate re-entry or accidental bounce-back.

# Terrain Generation
The Slip's terrain is generated entirely from structure templates rather than procedural noise. Three room template types are used:

| Template | Frequency |
|---|---|
| `room0` | Default room (~55% of placements) |
| `room1` | Alternative room (~40% of placements) |
| `room_hole` | Vertical shaft room (~5% of placements) |

Rooms are stacked vertically and can be rotated in any of the four cardinal orientations (`NONE`, `CLOCKWISE_90`, `CLOCKWISE_180`, `COUNTERCLOCKWISE_90`). The rotation for each room is determined deterministically from its position, ensuring the dimension generates consistently across world loads.

If the structure templates are unavailable at load time, a fallback placeholder generation is used.

# F3 Debug Menu
The Slip's custom chunk generator exposes information in the F3 debug overlay, allowing developers to inspect generation details.

# Deactivation
Breaking any block that forms part of a portal frame will deactivate that portal.
