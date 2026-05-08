# Overview
Compact Blocks are storage blocks crafted from bulk quantities of common materials. They allow players to compress stackable items into a single block for space-efficient storage or use as construction material. All compact blocks can be found in the **Building Blocks** creative tab.

# Variants

## Gunpowder Block
A compressed block of gunpowder.

| Property | Value |
|---|---|
| Block ID | `deeperdark:gunpowder_block` |
| Hardness | 0.5 |
| Requires Correct Tool | true |
| Sound Type | Tuff Bricks |

## Leather Block
A compressed block of leather. The Leather Block is unique in that it is most efficiently broken using a **sword or shears**, which mine it 30× faster than the base speed. It can be harvested without any tool.

| Property | Value |
|---|---|
| Block ID | `deeperdark:leather_block` |
| Hardness | 1.0 |
| Sound Type | Wet Sponge |
| Best Tool | Sword or Shears |

> The sound type is intentional — the wet sponge sound set gives the block a soft, organic feel appropriate for a block of compressed leather.

## Flint Block
A compressed block of flint.

| Property | Value |
|---|---|
| Block ID | `deeperdark:flint_block` |
| Hardness | 0.6 |
| Blast Resistance | 4.0 |
| Requires Correct Tool | true |
| Sound Type | Deepslate |

The Flint Block has notably higher blast resistance than its hardness would suggest, making it more resilient to explosions.

## Rotten Flesh Block
A compressed block of rotten flesh. Like the Leather Block, the Rotten Flesh Block is best broken with a **sword or shears**, which mine it 30× faster.

| Property | Value |
|---|---|
| Block ID | `deeperdark:rotten_flesh_block` |
| Hardness | 0.8 |
| Sound Type | Weeping Vines |
| Best Tool | Sword or Shears |

## Ender Pearl Block
A compressed block of ender pearls.

| Property | Value |
|---|---|
| Block ID | `deeperdark:ender_pearl_block` |
| Hardness | 0.5 |
| Requires Correct Tool | true |
| Sound Type | Custom (Ender Pearl Block) |

# Crafting
All compact blocks follow the standard 9-item compression pattern: arrange 9 of the corresponding item in a full 3×3 crafting grid to produce one block. To recover the items, place the block in a crafting grid to uncraft it (9:1 ratio in both directions).

| Block | Material |
|---|---|
| Gunpowder Block | 9 Gunpowder |
| Leather Block | 9 Leather |
| Flint Block | 9 Flint |
| Rotten Flesh Block | 9 Rotten Flesh |
| Ender Pearl Block | 9 Ender Pearls |

> Confirm the exact recipes in the in-game recipe book, as the above assumes standard compression ratios.

# Sword/Shear Mining
The Leather Block and Rotten Flesh Block use a custom `SwordShearableBlock` implementation. When the tool being used is a sword or shears, the effective mining speed divisor is set to `30`, making the block mine extremely quickly. Any other tool or bare hands use the standard speed derived from the block's hardness.
