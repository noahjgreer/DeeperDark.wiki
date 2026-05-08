# Overview
Boxes are container blocks that function similarly to shulker boxes: they hold items and retain their contents when broken. Unlike shulker boxes, boxes do not require silk touch to collect — breaking a box always drops the block with its inventory intact. Boxes come in three tiers, each supporting a different number of item slots and a distinct GUI layout.

Boxes can be found in the **Functional Blocks** creative tab.

# Tiers

## Flimsy Box
The Flimsy Box has **3 item slots** displayed in a single row. It uses a custom box GUI.

## Sturdy Box
The Sturdy Box has **6 item slots** displayed in two rows. It uses a custom box GUI.

## Reinforced Box
The Reinforced Box has **9 item slots** displayed in a 3×3 grid. It uses the vanilla Dispenser GUI layout.

# Properties

All box tiers share the following block properties:

| Property | Value |
|---|---|
| Hardness | 1.0 |
| Sound Type | Box (custom) |
| Push Reaction | Normal |

# Sounds
When the first player opens a box, `item.deeperdark.box.open` plays. When the last player closes the box, `item.deeperdark.box.close` plays. Both sounds are emitted as block-source audio.

# Upgrading
A box can be upgraded to the next tier using the crafting table. Place the box in the center of the 3×3 grid, surrounded by **8 paper**. The resulting box will be one tier higher and will carry over all items from the original box.

| Upgrade | Recipe |
|---|---|
| Flimsy → Sturdy | 8 Paper + Flimsy Box |
| Sturdy → Reinforced | 8 Paper + Sturdy Box |

The upgrade preserves the full contents of the source box. No items are lost during the upgrade.

# Crafting
> Crafting recipes for the base boxes (Flimsy Box) have not yet been specified in this documentation. Check the in-game recipe book for current crafting details.

# Technical Notes
- Boxes use a single shared `BlockEntityType` (`deeperdark:box`) across all three tiers.
- The tier is determined from the `BlockState` at the time the `BlockEntity` is created.
- The Reinforced Box delegates to `DispenserMenu` for its 3×3 display.
- Boxes broadcast `CONTAINER_OPEN` and `CONTAINER_CLOSE` game events for sculk sensor interaction.
