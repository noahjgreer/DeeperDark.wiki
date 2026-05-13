# Overview
Item Vaults are storage blocks that hold an **unlimited quantity** of items, but are restricted to a fixed number of **distinct item types**. Unlike chests or boxes, a vault never runs out of space for an item type it already holds — it can store up to 2,147,483,647 (Integer.MAX\_VALUE) of any single item. Vaults come in three tiers, each supporting a different number of item types.

Vaults can be found in the **Functional Blocks** creative tab.

When broken, a vault drops itself as a block item and **retains all stored items** — nothing is lost. Vaults take **30 seconds** to break regardless of the tool used, and can be broken with any tool or bare hands. Breaking in Creative mode is instant, as normal.

A floating item display rotates above the vault in the world, cycling through all stored item types every 3 seconds. Mycelium particles drift around the block passively.

# Tiers

## Small Item Vault
Holds **1 item type**. Uses a compact single-slot GUI layout.

## Medium Item Vault
Holds **3 item types**. Uses a taller GUI with three vault slots arranged in a triangular pattern.

## Large Item Vault
Holds **9 item types**. Uses a wide GUI with nine vault slots in a 3×3 grid. The "Contents" subheader and player inventory label are hidden to save space.

# Interaction

## Depositing Items
- **Left-click a vault slot** while holding compatible items: deposits as many as possible into the vault.
- **Shift-click an inventory slot**: deposits the entire stack directly into the vault (if the vault already holds that item type, or has a free type slot).

## Withdrawing Items
- **Left-click a vault slot** with an empty cursor: places up to one full stack (up to 64) onto the cursor.
- **Right-click a vault slot** with an empty cursor, or with a matching item on the cursor: takes exactly **1 item** from the vault onto the cursor.
- **Shift-click a vault slot**: withdraws up to one full stack and moves it directly to your inventory.

## Hopper Automation
Hoppers pointed at a vault will **insert** items into it automatically. Hoppers **cannot extract** from vaults — vaults are deposit-only for automation.

# GUI

The vault GUI is divided into three panels:

1. **Statistics Panel** (left side) — Lists each stored item type with its count and a small icon. Counts are comma-formatted (e.g. `1,234,567`). Long item names are truncated with an ellipsis (`...`) to fit the panel width. Empty type slots are not shown.
2. **Vault Slots** (right side) — One display slot per item type. Slots show the representative item but suppress the stack-count overlay (the statistics panel provides that information instead). Clicking these slots is how you withdraw items.
3. **Player Inventory** (bottom) — Your inventory for convenient transfer.

# Properties

| Property | Value |
|---|---|
| Hardness | Effectively unbreakable except by time (30 s per break) |
| Tool requirement | None — any tool or bare hands works |
| Sound type | Custom (stone break/step/place/hit/fall at very low pitch) |
| Occlusion | None (transparent block — does not cull adjacent faces) |
| Rotation | Faces the direction the player is looking when placed |

# Sounds
When the first player opens a vault, `minecraft:block.ender_chest.open` plays. When the last player closes it, `minecraft:block.ender_chest.close` plays. Both sounds are emitted as block-source audio at half volume.

# Crafting

## Small Item Vault
```
H H H
H O H
H H H
```
`H` = `minecraft:iron_ingot`, `O` = `minecraft:ender_pearl`

## Medium Item Vault
```
# # #
# @ #
# # #
```
`#` = `minecraft:iron_block`, `@` = `deeperdark:ender_pearl_block`

## Large Item Vault
```
G S G
S @ S
G S G
```
`G` = `minecraft:gold_ingot`, `S` = `minecraft:shulker_shell`, `@` = `deeperdark:ender_pearl_block`

# Technical Notes

- All three vault tiers share a single `BlockEntityType` registered as `deeperdark:vault`. The tier is resolved from the `BlockState` at block entity creation time.
- Item counts are synced to the client using two `DataSlot` values per type (15 bits each, combined to 30 bits), supporting counts up to ~1 billion per type slot.
- Vault contents persist through break-and-place via the `minecraft:container` data component and a `copy_components` loot function. Stacks are split into `maxStackSize` batches on serialization and merged back on deserialization.
- The block entity pushes `ClientboundBlockEntityDataPacket` updates to clients whenever `setChanged()` is called, keeping the floating item display in sync.
- Sculk sensors receive `CONTAINER_OPEN` and `CONTAINER_CLOSE` game events when players open and close the vault.

## Texture Locations
| Name | Path |
|---|---|
| Small Vault GUI | `assets/deeperdark/textures/gui/container/vault_1.png` |
| Medium Vault GUI | `assets/deeperdark/textures/gui/container/vault_3.png` |
| Large Vault GUI | `assets/deeperdark/textures/gui/container/vault_9.png` |

### Small Item Vault
| Name | Path |
|---|---|
| Top | `assets/deeperdark/textures/block/small_item_vault_top.png` |
| Bottom | `assets/deeperdark/textures/block/small_item_vault_bottom.png` |
| Sides | `assets/deeperdark/textures/block/small_item_vault_side.png` |

### Medium Item Vault
| Name | Path |
|---|---|
| Top | `assets/deeperdark/textures/block/medium_item_vault_top.png` |
| Bottom | `assets/deeperdark/textures/block/medium_item_vault_bottom.png` |
| Sides | `assets/deeperdark/textures/block/medium_item_vault_side.png` |

### Large Item Vault
| Name | Path |
|---|---|
| Top | `assets/deeperdark/textures/block/large_item_vault_top.png` |
| Bottom | `assets/deeperdark/textures/block/large_item_vault_bottom.png` |
| Sides | `assets/deeperdark/textures/block/large_item_vault_side.png` |

## Language Keys
| Key | Value |
|---|---|
| `block.deeperdark.small_item_vault` | `Small Item Vault` |
| `block.deeperdark.medium_item_vault` | `Medium Item Vault` |
| `block.deeperdark.large_item_vault` | `Large Item Vault` |
| `container.deeperdark.small_item_vault` | `Small Item Vault` |
| `container.deeperdark.medium_item_vault` | `Medium Item Vault` |
| `container.deeperdark.large_item_vault` | `Large Item Vault` |
| `container.deeperdark.vault_contents` | `Contents` |

## GUI Element Positions

### Vault Name Label
| Tier | X | Y |
|---|---|---|
| Small | `7` | `6` |
| Medium | `7` | `6` |
| Large | `7` | `6` |

### "Contents" Subheader (`container.deeperdark.vault_contents`)
| Tier | X | Y | Notes |
|---|---|---|---|
| Small | `25` | `23` | Visible |
| Medium | `14` | `24` | Visible |
| Large | — | — | Hidden |

### Player Inventory Label
| Tier | Notes |
|---|---|
| Small | Standard position |
| Medium | Shifted down 2 px from standard |
| Large | Hidden |

### Vault Slots
#### Small Item Vault
| Slot | X | Y |
|---|---|---|
| 1 | `137` | `32` |
| Player inventory | `8` | `84` |

#### Medium Item Vault
| Slot | X | Y |
|---|---|---|
| 1 | `134` | `51` |
| 2 | `121` | `77` |
| 3 | `147` | `77` |
| Player inventory | `8` | `140` |

#### Large Item Vault
| Slot | X | Y |
|---|---|---|
| 1 | `149` | `38` |
| 2 | `175` | `38` |
| 3 | `201` | `38` |
| 4 | `149` | `64` |
| 5 | `175` | `64` |
| 6 | `201` | `64` |
| 7 | `149` | `90` |
| 8 | `175` | `90` |
| 9 | `201` | `90` |
| Player inventory | `36` | `137` |

## Statistics Panel Boundaries
| Tier | X Start | X End | Y Start | Row Height |
|---|---|---|---|---|
| Small | `37` | `117` | `40` | `11 px` |
| Medium | `26` | `105` | `40` | `11 px` |
| Large | `28` | `129` | `24` | `11 px` |

*Item icons are rendered at 62.5% scale (10 px) left-aligned to the panel X start, with stat text beginning 12 px to the right of that.*

## GUI Dimensions
| Tier | Width | Height |
|---|---|---|
| Small | `176` | `166` |
| Medium | `176` | `222` |
| Large | `226` | `220` |
