# Overview
The vault is a block that is capable of holding an infinite amount of items of a limited type. The vault block comes in three teirs. The first tier is only capable of holding one item. The second tier can hold up to three items, and the third tier can hold up to nine types of items. 

The vault is a block that can be placed in the world. It has a tile entity that stores the items within it. The vault can be accessed by right-clicking on it, which will open the GUI. The vault can be broken and will drop itself as an item, but it will not drop any of the items stored within it. The vault takes 30 seconds to break, regardless of the tool used, and is breakable with any or no tool.

# GUI
The vault is comprised of three sections. The first section contains a "statistics" box, where it lists the amount of each type of item present within the vault. The second section are the slots that hold the items stored within the vault. The third section is the player's own inventory for ease of access during transfer.

Players will be able to put items into the vault by placing them into the input slot. Players are also able to take items out of the vault by clicking on one of the items in the vault table. There will be no numbers for the items themselves in the table, but numbers will be displayed in the statistics box to the left of the vault table. When a user clicks on an item in the vault table, they will have either a full stack, or the remainder of the stack if the vault has less than a full stack of that item on the cursor. Players can also shift click to make withdrawls faster, but it will always go one stack at a time. 

# Crafting
## Small Vault
A small vault is crafted using the following pattern:
```
HHH
HOH
HHH
```
Where `H` = `minecraft:iron_ingot`, and `O` = `minecraft:ender_pearl`
## Medium Vault
A medium vault is crafted using the following pattern:
```
###
#@#
###
```
Where `#` = `minecraft:iron_block`, and `@` = `deeperdark:ender_pearl_block`
## Large Vault
A large vault is crafted using the following pattern:
```
GSG
S@S
GSG
```
Where `G` = `minecraft:gold_ingot`, and `S` = `minecraft:shulker_shell`, and `@` = `deeperdark:ender_pearl_block`

# Technical Details
## Texture Locations
| Name                     | Path                                                   |
| ------------------------ | ------------------------------------------------------ |
| Vault Small GUI Texture  | `assets/deeperdark/textures/gui/container/vault_1.png` |
| Vault Medium GUI Texture | `assets/deeperdark/textures/gui/container/vault_3.png` |
| Vault Large GUI Texture  | `assets/deeperdark/textures/gui/container/vault_9.png` |
### Small Item Vault
| Name               | Path                                                           |
| ------------------ | -------------------------------------------------------------- |
| Vault Block Top    | `assets/deeperdark/textures/block/small_item_vault_top.png`    |
| Vault Block Bottom | `assets/deeperdark/textures/block/small_item_vault_bottom.png` |
| Vault Block Sides  | `assets/deeperdark/textures/block/small_item_vault_side.png`   |
### Medium Item Vault
| Name               | Path                                                            |
| ------------------ | --------------------------------------------------------------- |
| Vault Block Top    | `assets/deeperdark/textures/block/medium_item_vault_top.png`    |
| Vault Block Bottom | `assets/deeperdark/textures/block/medium_item_vault_bottom.png` |
| Vault Block Sides  | `assets/deeperdark/textures/block/medium_item_vault_side.png`   |
### Large Item Vault
| Name               | Path                                                           |
| ------------------ | -------------------------------------------------------------- |
| Vault Block Top    | `assets/deeperdark/textures/block/large_item_vault_top.png`    |
| Vault Block Bottom | `assets/deeperdark/textures/block/large_item_vault_bottom.png` |
| Vault Block Sides  | `assets/deeperdark/textures/block/large_item_vault_side.png`   |

## Language Keys
| Name              | Identifier                          | Value               |
| ----------------- | ----------------------------------- | ------------------- |
| 1 Item Vault Name | `block.deeperdark.small_item_vault` | `Small Item Vault`  |
| 3 Item Vault Name | `block.deeperdark.small_item_vault` | `Medium Item Vault` |
| 9 Item Vault Name | `block.deeperdark.small_item_vault` | `Large Item Vault`  |

## Element Positions
### Text
#### Small Item Vault
| Name                 | Identifier                              | X        | Y        |
| -------------------- | --------------------------------------- | -------- | -------- |
| Inventory Title      | Unsure                                  | Standard | Standard |
| Vault Name           | `container.deeperdark.small_item_vault` | `7`      | `6`      |
| Vault Contents Title | `container.deeperdark.vault_contents`   | `25`     | `23`     |

#### Medium Item Vault
| Name                 | Identifier                              | X        | Y        |
| -------------------- | --------------------------------------- | -------- | -------- |
| Inventory Title      | Unsure                                  | Standard | Standard |
| Vault Name           | `container.deeperdark.small_item_vault` | `7`      | `6`      |
| Vault Contents Title | `container.deeperdark.vault_contents`   | `14`     | `24`     |

#### Large Item Vault
| Name                 | Identifier                              | X      | Y      |
| -------------------- | --------------------------------------- | ------ | ------ |
| Inventory Title      | Unsure                                  | Hidden | Hidden |
| Vault Name           | `container.deeperdark.large_item_vault` | `7`    | `6`    |
| Vault Contents Title | `container.deeperdark.vault_contents`   | `16`   | `26`   |

### Slots
#### Small Item Vault
| Identifier     | X     | Y    |
| -------------- | ----- | ---- |
| `vault_slot_1` | `137` | `32` |
#### Medium Item Vault
| Identifier     | X     | Y    |
| -------------- | ----- | ---- |
| `vault_slot_1` | `133` | `50` |
| `vault_slot_2` | `120` | `76` |
| `vault_slot_3` | `146` | `76` |
#### Large Item Vault
| Identifier     | X     | Y    |
| -------------- | ----- | ---- |
| `vault_slot_1` | `149` | `22` |
| `vault_slot_2` | `175` | `22` |
| `vault_slot_3` | `201` | `22` |
| `vault_slot_4` | `149` | `48` |
| `vault_slot_5` | `175` | `48` |
| `vault_slot_6` | `201` | `48` |
| `vault_slot_7` | `149` | `74` |
| `vault_slot_8` | `175` | `74` |
| `vault_slot_9` | `201` | `74` |

