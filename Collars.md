# Basic Explanation
The color is an item that occupies the collar slot, and can hold up to five items within it. These "sub-items" are called trinkets and are referred to as such from here on out. Certain trinkets can provide temporary or permanent effects to the wearer of the collar. 

# Crafting
A collar can be crafted using three leather in a horizontal line in a crafting table. 

# GUI
## Inventory
Players will have a new inventory slot which only allows for the placement of the collar. It is positioned on the opposite side of the helmet slot, two slots above the shield slot. Like other equipment slots, the collar slot will have a sprite overlay when empty. 
> The sprite overlay used for the slot can be found in `assets/minecraft/textures/gui/sprites/container/slot/collar.png`
Collar items are the only thing capable of being placed into the collar slot.

### Item Behavior
The collar item itself is not stackable, and can be renamed. It has a hover tooltip which shows the items inside, similar to how a shulker box might. 

The collar cannot lose durability itself, but can show the durability of trinkets that may be damaged within it (see [Trinket Durability Passthrough](#durability-passthrough)).

### Item Appearance
The collar's item texture itself consists of several layers, but the base layers will be focused on here. For how its contents affect it's presentation, see the [next section](#trinket-item-stacking). 

The base texture for the collar can be found in `assets/deeperdark/textures/items/collar.png`. The collar behaves similar to leather armor, in that it can be dyed. As such, the collar depends on a color overlay, just as leather armor does. By default, it uses the default leather brown color, but it can be dyed in multiple configurations to suit the color the user is looking for. 

Just as with leather armor, a collar can be washed in a cauldron to remove its dye, should the user wish to do so. If a user places dye in a crafting table along with the collar, it will not remove the properties/nbt of the collar in the output result. Things such as name, inner contents, and any other relevant nbt data will persist. 

#### Trinket Item Stacking
Some trinkets have the intended effect of changing the visual of the item. The way this is done is through applying images on top of the texture for the base collar sprite. This makes the collar feel more immersive with what is actually on it. The order for the texture stacking is very particular, so as to look the best it can. The correct order for textures, which can be toggle on and off depending on their presence in the trinket slots, is as follows, from top, to bottom (collar).

```
trinket_glow_berries
trinket_blaze_rod
trinket_magnet
trinket_bell
trinket_gold
trinket_sponge
collar_overlay
collar (! - With dying applied - !)
```

## Collar GUI
The collar has a GUI that can be accessed when a player right clicks whilst holding the collar in their main or offhand, when they aren't looking at another container that would override the open interaction, and when they are not currently in a container. When these conditions are met, the collar's container screen will open, allowing the player to configure the trinkets within the collar. There are five available slots, and as such, the collar makes use of the `hopper.png` container that is found in the vanilla game. The name found on the GUI will either be the translation tag, or the custom name, should a player give the item one. 

When a player alters the inner contents of the collar, the item's appearance will update accordingly.

# Special Trinkets
Even though any item can be place into one of the `5` trinket slots, certain items have special properties.

## Glow Berries
### Visual Appearance
When glow berries are placed into the trinket slot, the collar's item display will activate the `trinket_glow_berries` layer. This layer will display glow berries atop the collar.

### Gameplay Impact
When the user has glow berries as a trinket on their collar, it will emit a dynamic light source that does not require the player holding a torch. The emmission will be `75%` the brightness of a regular torch.

## Blaze Rod
### Visual Appearance
When a blaze rod is placed into the trinket slot, the collar's item display will activate the `trinket_blaze_rod` layer. This layer will display the blaze rod overlay on top of the collar in its respective z-index.

### Gameplay Impact
When the user has a blaze rod equipped on their collar, they will gain fire resistance. The amount of time a player can be exposed to fire is a maximum of `1200 ticks`. During that time, durability will be taken from the Blaze Rod each tick. (That's right, blaze rods now have a durability of `1200`. Yes, they can now have mending and unbreaking applied to them through means of an anvil). The blaze rod's durability will pass through to the collar's durability for ease of access for the player. (See [Trinket Durability Passthrough](#durability-passthrough)). Should the blaze rod be broken, a item break sound with a pitch of `2.0` will play, and the player will now be susceptible to fire damage again. 

#### A note on Blaze Rods
Now that blaze rods can recieve damage, this means that damaged blaze rods are *no longer* elgible to be crafted into blaze powder, or into a brewing stand. (Only new blaze rods can.) Blaze rods can be repaired using an anvil and blaze powder, or another blaze rod. 

## Magnet
### Visual Appearance
When a magnet of any type is placed into the trinket slot of a collar, the collar's item display will activate the `trinket_magnet` layer. This layer will display the magnet overlay on top of the collar item in its respective z-index.

### Gameplay Impact
When a user has the magnet in a trinket slot of the collar, the magnet will inflict its behavior on surrounding items as though the player were holding the magnet directly. The downside to having a magnet as a collar trinket is that it's `radius` and `passive_pull` will be reduced to `50%` and `75%` their original value. When the magnet is removed from the collar, both the magnet and collar will behave as they did previously. 

## Bell
### Visual Appearance
When a bell is placed into the trinket slot of a collar, the collar's item display will activate the `trinket_bell` layer. This layer will display the bell on top of the collar item in its respective z-index.

### Gameplay Impact
When a user has the bell in a trinket slot of a collar, `item.deeperdark.collar.jingle` will play as the player walks around, following the similar sound event rules as footsteps. This has no gameplay impact, and is only a novelty.

## Gold
### Visual Appearance
When a user places a `gold_ingot` into the trinket slot of a collar, the collar's item display will activate the `trinket_gold` layer. This layer will display the gold overlay on top of the collar item in its respective z-index position.

### Gameplay Impact
When a user has a `gold_ingot` in the trinket slot of a collar, Piglins will treat the player passively and not attack unless attacked. The intention for this behavior is to directly mimmick the Piglin's passive behavior observed when the player is wearing gold armor in their vecinity. 

## Sponge
### Visual Appearance
When a user places a sponge into the trinket slot of a collar, the collar's item display will activate the `trinket_sponge` layer. This layer will display the sponge overlay on top of the collar item in its respective z-index position. 

### Gameplay Impact
When a user has a sponge in the trinket slot of a collar, users will be granted temporary water breathing effects when underwater. However, granted breathability will only last `2400 ticks.` During this time, duribility will be taken from the sponge. (That's right, sponges now have a durability of `2400`. No, they cannot be enchanted with mending and unbreaking). The sponge's durability will pass through to the collar's durability for ease of access for the player. (See [Trinket Durability Passthrough](#durability-passthrough)). 

When a sponge loses all durability, a wet sponge sound will play for the player. During that moment, the sponge will be converted to a wet sponge in the trinket slot, and water breathing effects will no longer be applied to the player. To remedy this, the player can either cook the wet sponge or place the wet sponge in the nether, or if the player enters the nether whilst wearing the wet sponge in a trinket spot, the sponge will play the `sizzle` sound, at which point the sponge will be converted back to a dry sponge, and the player can use it again. If the player enters fire for 30 seconds, this will also reset the sponge. If the player enters lava without dying for 15 seconds, the sponge will also reset. 

## Wheat, Seeds, and other Mob "Attractables"
If the player puts an item that mobs have the capacity to be attracted to into a trinket slot, then animals will be attracted to the player. There will be no visual change in appearance for the collar. 

## Pumpkins
If the player puts a pumpkin of any type into a trinket slot, then Endermen will no longer react hostile to the player looking into their eyes. 

# Durability Passthrough
Although the collar itself cannot be damaged, it still reflects the damage of items within the collar. It by checking the durability of items within the collar. If there is an item within the collar that has the capacity to be damaged, then it will account for the damage of that item, mix the results with other durabilities present within the collar, and then present it as a durability bar on the collar itself. Should the damaged items be removed from the trinket, then the collar's durability bar will adjust accordingly. A formula for how the durability bar is displayed on the collar can be seen below. 

```math
D = \frac{\displaystyle\sum_{i=1}^{n} d_i}{\displaystyle\sum_{i=1}^{n} m_i}
```

Where:
- `n` = number of durability receiving items in the container
- `d_i` = current durability of item `i`
- `m_i` = maximum durability of item `i`
- `D` = resulting durability bar percentage.