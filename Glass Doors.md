# Overview
Glass doors are transparent door blocks that function identically to vanilla doors in terms of opening and closing, but use glass textures and play glass-specific sounds. They can be opened by hand and respond to redstone signals. Glass doors are **destroyed** (not pushed) by pistons and cannot be activated by wind charges.

Glass doors are found in the **Building Blocks** creative tab.

# Variants
There are **17 glass door variants** in total: one clear glass door and one for each of the 16 vanilla dye colors.

| Block ID | Name |
|---|---|
| `deeperdark:glass_door` | Glass Door |
| `deeperdark:white_stained_glass_door` | White Stained Glass Door |
| `deeperdark:orange_stained_glass_door` | Orange Stained Glass Door |
| `deeperdark:magenta_stained_glass_door` | Magenta Stained Glass Door |
| `deeperdark:light_blue_stained_glass_door` | Light Blue Stained Glass Door |
| `deeperdark:yellow_stained_glass_door` | Yellow Stained Glass Door |
| `deeperdark:lime_stained_glass_door` | Lime Stained Glass Door |
| `deeperdark:pink_stained_glass_door` | Pink Stained Glass Door |
| `deeperdark:gray_stained_glass_door` | Gray Stained Glass Door |
| `deeperdark:light_gray_stained_glass_door` | Light Gray Stained Glass Door |
| `deeperdark:cyan_stained_glass_door` | Cyan Stained Glass Door |
| `deeperdark:purple_stained_glass_door` | Purple Stained Glass Door |
| `deeperdark:blue_stained_glass_door` | Blue Stained Glass Door |
| `deeperdark:brown_stained_glass_door` | Brown Stained Glass Door |
| `deeperdark:green_stained_glass_door` | Green Stained Glass Door |
| `deeperdark:red_stained_glass_door` | Red Stained Glass Door |
| `deeperdark:black_stained_glass_door` | Black Stained Glass Door |

# Properties

| Property | Value |
|---|---|
| Hardness | 0.3 |
| Blast Resistance | 0.3 |
| Push Reaction | Destroy |
| No Occlusion | true |
| Can Open By Hand | true |
| Can Open By Wind Charge | false |

Glass doors have very low hardness, making them easy to break by hand. Because their push reaction is `DESTROY`, any piston that would push a glass door will instead break it, dropping the item.

# Sounds
Glass doors use a custom `BlockSetType` backed by dedicated sound events:
- **Open**: `item.deeperdark.glass_door.open`
- **Close**: `item.deeperdark.glass_door.close`

These sounds play whenever the door swings open or shut, whether triggered by a player or by redstone.

# Dyeing
Any glass door (clear or stained) can be recolored in the crafting table by combining it with a **dye item**. The recipe is shapeless: one glass door and one dye, in any order, yields the stained glass door matching that dye color. This mirrors the bed-dyeing mechanic.

A clear `Glass Door` cannot be produced by dyeing — it is only available in its base form. To remove color, obtain a clear Glass Door item directly.

# Redstone
Glass doors behave like all other doors with respect to redstone: a powered signal opens the door, and removing the signal closes it. Pressure plates with `EVERYTHING` sensitivity (the glass door `BlockSetType` setting) can trigger glass doors.

# Crafting
> Crafting recipes for glass doors have not yet been specified in this documentation. Check the in-game recipe book for current crafting details.
