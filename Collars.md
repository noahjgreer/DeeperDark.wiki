# Basic Explanation
The collar is an item that occupies the collar slot. Using a Collarbench, a player can modify the collar to hold up to five items within it depending on its tier. These "sub-items" are called trinkets and are referred to as such from here on out. Certain trinkets can provide temporary or permanent effects to the wearer of the collar. 

# Collarbench
## Introduction
The Collarbench is the block used to modify a crafted collar. Using the Collarbench costs experience. 

## GUI
When the player interacts with the Collarbench, the corresponding screen will open up allowing the user to make changes to their collar. They are able to put collars into the `collar_input` slot. From there, the GUI will update depending on the type of collar they have. The number of accessible slots is dependant on the amount of trinkets that tier of collar can hold. (See [Collar Tiers](#collar-tiers) for more information.) When the collar type has been disciphered, an additional visual overlay will go over the primary gui background. This overlay is dependant on the type of collar:

| Collar Type | Overlay Path                                                                |
| ----------- | --------------------------------------------------------------------------- |
| Leather     | `/assets/deeperdark/textures/gui/container/collarbench/slots_leather.png`   |
| Copper      | `/assets/deeperdark/textures/gui/container/collarbench/slots_copper.png`    |
| Iron        | `/assets/deeperdark/textures/gui/container/collarbench/slots_iron.png`      |
| Diamond     | `/assets/deeperdark/textures/gui/container/collarbench/slots_diamond.png`   |
| Netherite   | `/assets/deeperdark/textures/gui/container/collarbench/slots_netherite.png` |

> Note: These overlays are loaded as direct textures (same as the background) and must live in `textures/gui/container/`, not `textures/gui/sprites/`. The sprites directory is reserved for GUI atlas sprites and cannot be blitted directly.

With the addition of the overlay, the menu slots will also update so that the player is capable with interacting with the areas where the new overlay slots have appeared. Definitions for the positions of the interactable slots can be found in the [Collar Overlay Slot Positions](#collar-overlay-slot-positions) section. 

During the updating of the slots, the screen will also update to reveal the contents of the collar, in the last assigned positions. From here, players can either remove trinkets, or place new trinkets on.

> **Important:** Trinkets that were already on the collar when it was placed in the bench are not removable directly from the trinket slots — they are locked in place. To remove a trinket from a collar that already had one, take the output collar (leaving the unwanted trinket slot empty). If you simply close the bench without taking the output, the collar is returned with whatever trinket state it was in at close time — at no XP or fuel cost (see [Cancellation Behaviour](#cancellation-behaviour)).

### Fuel
When the slots are updated, the fuel lengths will also be updated. These are visual indicative overlays, similar to those found in brewing stands, whose pixel positions can be found in [Fuel Bar Positions](#fuel-bar-positions). The fuel bar positions indicate how much fire protection time, or drowning protection time is left on the collar. The fullness of this bar is a ratio of the supported capacity by the collar (See [Fuel Trinket Durabilities](#fuel-trinket-durabilities)), and the current state on the collar. Each bar is `3px` tall and up to `23px` wide.

Players have the ability to add either Blaze Powder or a Sponge to the `fuel_input` slot. When they do so, it will increment either the fire fuel, or water fuel respectively on the final product. Until the player takes the collar from the *output* slot, however, none of the work is finalized, and the "new" capacities will be shown as a `new_length` bar that goes beneath the corresponding fuel bar's overlay, and reflects the capacity that the collar will be at with the additional fuel. (The mask for the `new_length` indicator is set to show this progress).

#### Fuel Additions
The addition of fuel increments the amount of protection ticks by the additional amount per single item of this type:
| Item           | Additional Ticks |
| -------------- | ---------------- |
| `blaze_powder` | `30`             |
| `blaze_rod`    | `60`             |
| `sponge`       | `1000`           |

#### Costs
Altering a collar costs experience. The experience is tied to actions. The sum of all of the actions and their weight is added up to account for the total change. The cost is displayed using the translation key `container.deeperdark.collarbench.cost` at the position indicated in [Text Positions](#text-positions).

> It is important to note that there may be instances where a player moves a trinket on the collar to another slot. This does ***not*** count as adding a new trinket to the collar! It should not cost the player to reposition their trinkets!

| Interaction          | Level Cost |
| -------------------- | ---------- |
| <20% Fuel Increase   | `1 level`  |
| 20-50% Fuel Increase | `2 levels` |
| >50% Fuel Increase   | `3 levels` |
| Adding a Trinket     | `5 levels` |

If a player does not have enough experience to fulfill the exchange, then an output item will not appear, and the text that indicates the cost will appear RED, similar to an anvil. 

#### Output Item
When the criteria are met and the output is taken, the collar output item's data is updated to reflect the changes made in the table, and the fuel is added onto the collar.
> It is important to note that the amount of fuel added to the collar caps out at its capacity. It can't overflow. For example, if you add a sponge with a tick addition of `1000` to a collar that only supports a maximum water breathing time of `1200` and already has `474` ticks left, you won't get `1474` at the result; you will get `1200`, since that is the max capacity.

It is at this time that the fuel sources are taken, the levels are taken and the original collar is no longer present, and the collarbench work sound plays. 

#### Cancellation Behaviour
If a player closes the Collarbench without taking the output (e.g. by pressing Escape), the following happens:
- If **no trinket changes** were made: the collar and any fuel items are returned to the player's inventory unchanged.
- If **trinket changes were made**: the collar is returned with its **current trinket state** applied, but no XP or fuel is charged. Any trinkets the player removed during the session are already in their inventory; any they added are embedded in the returned collar. Item counts are always conserved — there is no duplication.

### Collar Item Appearance
When a player alters the inner contents of the collar through use of a Collarbench, the item's appearance will update accordingly in the final result. This includes the addition of trinket overlay textures, and the updating of the durability/fuel indicator bar. For more information, see [Durability & Fuel Passthrough](#durability--fuel-passthrough).

## Technical Details
### Translation Keys
| Definition      | Key                                          | Default Value          |
| --------------- | -------------------------------------------- | ---------------------- |
| Block Name      | `block.deeperdark.collarbench`               | `Collarbench`          |
| Container Title | `block.deeperdark.collarbench`               | `Collarbench`          |
| Experience Cost | `container.deeperdark.collarbench.cost`      | `Cost: %s`             |
| Fire Fuel Tip   | `item.deeperdark.collar.fuel.fire`           | `Fire Fuel: %s / %s`   |
| Water Fuel Tip  | `item.deeperdark.collar.fuel.water`          | `Water Fuel: %s / %s`  |
| Sound subtitle  | `subtitles.deeperdark.block.collarbench.use` | `Collar receives work` |

### GUI Positions
> Important: All X and Y positions indicate the top left of an element unless otherwise indicated. 
#### Universal Slot Positions
> Note: `fuel_input` position is both for the inputtable position (where a player can put in a valid item) and for the sprite position (the suggestive overlay.)
> Note: `collar_input` position is both for the inputtable position (where a player can put in a valid item) and for the sprite position (the suggestive overlay.)

| Identifier      | X     | Y    |
| --------------- | ----- | ---- |
| `collar_input`  | `16`  | `56` |
| `fuel_input`    | `16`  | `8`  |
| `collar_output` | `144` | `33` |
#### Collar Overlay Slot Positions
##### `slots_leather`
| Name/ID    | X    | Y    |
| ---------- | ---- | ---- |
| Trinket #1 | `80` | `56` |
##### `slots_copper`
| Name/ID    | X     | Y    |
| ---------- | ----- | ---- |
| Trinket #1 | `52`  | `44` |
| Trinket #2 | `108` | `44` |
##### `slots_iron`
| Name/ID    | X     | Y    |
| ---------- | ----- | ---- |
| Trinket #1 | `52`  | `44` |
| Trinket #2 | `108` | `44` |
| Trinket #3 | `80`  | `56` |
##### `slots_diamond`
| Name/ID    | X     | Y    |
| ---------- | ----- | ---- |
| Trinket #1 | `64`  | `16` |
| Trinket #2 | `52`  | `44` |
| Trinket #3 | `96`  | `16` |
| Trinket #4 | `108` | `44` |
##### `slots_netherite`
| Name/ID    | X     | Y    |
| ---------- | ----- | ---- |
| Trinket #1 | `64`  | `16` |
| Trinket #2 | `52`  | `44` |
| Trinket #3 | `96`  | `16` |
| Trinket #4 | `108` | `44` |
| Trinket #5 | `80`  | `56` |
#### Fuel Bar Positions
| Name/ID        | X     | Y    | Max Width |
| -------------- | ----- | ---- | --------- |
| `fire_length`  | `140` | `65` | `23px`    |
| `water_length` | `140` | `72` | `23px`    |
#### Text Positions
| Name/ID         | X        | Y    |
| --------------- | -------- | ---- |
| Container Title | Centered | `4`  |
| Experience Cost | `138`    | `55` |

# Collar Item
## Crafting
A leather collar can be crafted using three leather in a horizontal line in a crafting table. 

## Upgrades
Collar upgrades consist of surrounding the previous tiered collar in a crafting table with items of the new type. 
(E.g, Upgrading from copper to iron would involve placing the copper collar in the center of the crafting table, and then surrounding it with eight iron.)

Upgrades to the collar do not impact visual appearance. They only change the name, and the capacity of fuel trinkets. 

### Fuel Trinket Durabilities
Below is a table of the durabilities for each fuel corresponding to the collar type. These values directly correspond to ticks!:
#### Leather Collar
`water_max_capacity: 60`

`fire_max_capacity: 40` 
#### Copper Collar
`water_max_capacity: 120`

`fire_max_capacity: 100`
#### Iron Collar
`water_max_capacity: 240`

`fire_max_capacity: 180`
#### Diamond Collar
`water_max_capacity: 480`

`fire_max_capacity: 360`
#### Netherite Collar
`water_max_capacity: 960`

`fire_max_capacity: 720`

## GUI
### Inventory
Players will have a new inventory slot which only allows for the placement of the collar. It is positioned on the opposite side of the helmet slot, two slots above the shield slot. (x: 77, y: 8) Like other equipment slots, the collar slot will have a sprite overlay when empty.
> A note for the creative inventory: The collar slot in the creative inventory is positioned at (x: 127, y: 20) and also has the same sprite overlay as the survival inventory collar slot.

> The sprite overlay used for the slot can be found in `assets/minecraft/textures/gui/sprites/container/slot/collar.png`

Collar items are the only thing capable of being placed into the collar slot. A collar can be equipped by right-clicking it in the player's hand — it will snap directly into the collar slot if the slot is empty, matching the behaviour of vanilla armor items.

#### Item Behavior
The collar item itself is not stackable, and can be renamed. It has a hover tooltip which shows the items inside, similar to how a shulker box might.

For tiered collars, the tooltip also displays current fuel levels using the following translation keys:
- `item.deeperdark.collar.fuel.fire` → `Fire Fuel: <current> / <max>` (shown in gold)
- `item.deeperdark.collar.fuel.water` → `Water Fuel: <current> / <max>` (shown in aqua)

These are always shown regardless of the "Show Tooltips" setting.

In the event that a player runs out of fuel for one of the fuel types, the collar will play the standard "tool break sound" at a pitch of 2.0.

#### Effect Notes
Fuel protection works by **directly blocking damage** rather than applying status effects. No potion effects are granted to the player.

**Fire protection** (`fire_max_capacity` fuel):
- While the player is on fire, `1` fire fuel tick is consumed per game tick.
- Any fire-type damage (standing in fire, burning, lava, magma) is completely blocked while fire fuel remains.
- Fire ticks are kept active on the player while the collar is protecting them, providing a visual cue that the collar is working.

**Drowning protection** (`water_max_capacity` fuel):
- While the player is submerged and has exhausted their air supply (0 air bubbles), `1` water fuel tick is consumed per game tick.
- Drown damage is completely blocked while water fuel remains.
- A player swimming normally with air remaining does not drain water fuel — protection only activates once the air bar is fully depleted.

#### Item Appearance
The collar's item texture itself consists of several layers, but the base layers will be focused on here. For how its contents affect its presentation, see the [next section](#trinket-item-stacking). 

The base texture for the collar can be found in `assets/deeperdark/textures/items/collar.png`. The collar behaves similar to leather armor, in that it can be dyed. As such, the collar depends on a color overlay, just as leather armor does. By default, it uses the default leather brown color, but it can be dyed in multiple configurations to suit the color the user is looking for. 

Just as with leather armor, a collar can be washed in a cauldron to remove its dye, should the user wish to do so. If a user places dye in a crafting table along with the collar, it will not remove the properties/nbt of the collar in the output result. Things such as name, inner contents, and any other relevant nbt data will persist. 

##### Trinket Item Stacking
Some trinkets have the intended effect of changing the visual of the item. The way this is done is through applying images on top of the texture for the base collar sprite. This makes the collar feel more immersive with what is actually on it. The order for the texture stacking is very particular, so as to look the best it can. The correct order for textures, which can be toggled on and off depending on their presence in the trinket slots, is as follows, from top, to bottom (collar).

```
trinket_glow_berries
trinket_magnet
trinket_bell
trinket_gold
collar_overlay
collar (! - With dying applied - !)
```

## Special Trinkets
Even though any item can be placed into one of the `5` trinket slots, certain items have special properties.

### Glow Berries
#### Visual Appearance
When glow berries are placed into the trinket slot, the collar's item display will activate the `trinket_glow_berries` layer. This layer will display glow berries atop the collar.

#### Gameplay Impact
When the user has glow berries as a trinket on their collar, it will emit a dynamic light source that does not require the player holding a torch. The emission will be `75%` the brightness of a regular torch.

### Magnet
#### Visual Appearance
When a magnet of any type is placed into the trinket slot of a collar, the collar's item display will activate the `trinket_magnet` layer. This layer will display the magnet overlay on top of the collar item in its respective z-index.

#### Gameplay Impact
When a user has the magnet in a trinket slot of the collar, the magnet will inflict its behavior on surrounding items as though the player were holding the magnet directly. The downside to having a magnet as a collar trinket is that its `radius` and `passive_pull` will be reduced to `50%` and `75%` their original value. When the magnet is removed from the collar, both the magnet and collar will behave as they did previously. 

### Bell
#### Visual Appearance
When a bell is placed into the trinket slot of a collar, the collar's item display will activate the `trinket_bell` layer. This layer will display the bell on top of the collar item in its respective z-index.

#### Gameplay Impact
When a user has the bell in a trinket slot of a collar, `item.deeperdark.collar.jingle` will play as the player walks around, following the similar sound event rules as footsteps. This has no gameplay impact, and is only a novelty.

### Gold
#### Visual Appearance
When a user places a `gold_ingot` into the trinket slot of a collar, the collar's item display will activate the `trinket_gold` layer. This layer will display the gold overlay on top of the collar item in its respective z-index position.

#### Gameplay Impact
When a user has a `gold_ingot` in the trinket slot of a collar, Piglins will treat the player passively and not attack unless attacked. The intention for this behavior is to directly mimic the Piglin's passive behavior observed when the player is wearing gold armor in their vicinity. 

### Wheat, Seeds, and other Mob "Attractables"
If the player puts an item that mobs have the capacity to be attracted to into a trinket slot, then animals will be attracted to the player. There will be no visual change in appearance for the collar. 

### Pumpkins
If the player puts a pumpkin of any type into a trinket slot, then Endermen will no longer react hostile to the player looking into their eyes. 

## Durability & Fuel Passthrough
The collar's indicator bar behaviour depends on its tier.

**Tiered collars** (leather through netherite) display their **combined fuel level** on the bar rather than trinket durability:
- The bar represents `(current fire ticks + current water ticks) / (fire max + water max)`.
- The bar is **hidden** when both fuel types are completely full, matching the vanilla convention that a full durability bar is not shown.
- The bar colour transitions from green (full) to red (empty) using the standard durability colour formula.

**Non-tiered (legacy) collars** fall back to the original trinket-durability passthrough: if there is an item within the collar that has the capacity to be damaged, its damage is mixed with other durabilities present and presented as a durability bar on the collar itself. A formula for how the durability bar is displayed can be seen below. 

```math
D = \frac{\displaystyle\sum_{i=1}^{n} d_i}{\displaystyle\sum_{i=1}^{n} m_i}
```

Where:
- `n` = number of durability-receiving items in the container
- `d_i` = current durability of item `i`
- `m_i` = maximum durability of item `i`
- `D` = resulting durability bar percentage
