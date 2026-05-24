# Item Magnet
## Basic Explanation
The item magnet comes in five different variants and is used to attract dropped items to itself.

## Crafting
Magnets can be made using quartz, redstone, and two of the following:
- Copper
- Iron
- Gold
- Diamond

![MRM, 
QRQ, 
QQQ 
Where:
`Q` is Quartz
`R` is Redstone
`M` is the Material (copper, iron, gold, or diamond).](./recipes/item_magnet.gif)

Item Magnets can also be upgraded using a Smithing Table:

![An image displaying a diamond item magnet being upgraded using a smithing table](./recipes/netherite_item_magnet.png)

## Item Use
When Holding the Item in the Mainhand or Offhand, items within a certain radius (`radius`) will be gradually pulled to the player. This pull from holding is called `passive_strength`. The radius and passive strength varies based on the material that the magnet was made out of. When the user is holding the magnet, and passive strength is inflicted on items within the radius, it will more strongly affect items that are closer than items that are far away, in an exponential curve toward the player's location.

### `activation`
When the user right clicks while holding the magnet, all blocks within a certain radius (`radius`) will *immediately* and strongly be pulled to the player, regardless of the type of magnet. Only items within the specified `radius` will be pulled though. This intense pulling will last for `1.5` seconds, or `30` ticks. When `activation` is in effect, the item will have a cooldown (similar to the cooldown shown when throwing an ender pearl).

## Configuration Defaults 
The configuration defaults are customizable through the deeperdark.yaml file.
```yaml
item_magnet:
    copper:
        radius: 10
        passive_strength: 0.25
    iron:
        radius: 25
        passive_strength: 0.5
    gold:
        radius: 35
        passive_strength: 0.625
    diamond:
        radius: 50
        passive_strength: 0.75
    netherite:
        radius: 85
        passive_strength: 1.0
```

## Enchantability
Item magnets can be enchanted with Mending and Unbreaking enchants.

## Durability
When the item right click functionality is used, the item's durability will decrease by one. The durability of the magnets depends on the unbreaking level present on the magnet, and the material the magnet is made out of. Durability is ranked as follows:
```
copper_item_magnet: 30
iron_item_magnet: 67
golden_item_magnet: 15
diamond_item_magnet: 127
netherite_item_magnet: 284
```
## Sounds
During the `activate` sequence, the sound event `deeperdark:item.magnet.activate` is called at a random pitch from 0.8-1.2.

## Special Cases
### Item Frame/Shelf Behavior
When the item magnet is placed in an item frame or onto a shelf, it will behave the same as if it is being held by the player, in that items within it's radius will be passively pulled toward the magnet.

### Dropped Item
If the magnet is dropped, then the item will attract other items to itself passively, just as if it was being held by the player.

### Experience Orbs
Experience orbs are drawn to the item magnet at 1.5 times the velocity of items, and have an effective radius of 1.5 times the radius specified in the config file for the magnet. They are also affected by the `activate` sequence.

## Filepaths
Models, items, and textures can be found in their default paths under their corresponding names.