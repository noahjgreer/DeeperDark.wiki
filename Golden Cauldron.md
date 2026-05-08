# Overview
The Golden Cauldron is a decorative and functional variant of the vanilla cauldron. It behaves identically to a standard cauldron in terms of filling, emptying, and precipitation interactions, but features a gold texture and distinct sound profile. The Golden Cauldron can be found in the **Functional Blocks** creative tab.

# Properties

| Property | Value |
|---|---|
| Hardness | 2.0 |
| Requires Correct Tool | true |
| Sound Type | Metal |

# States
The Golden Cauldron exists in four block states depending on its contents:

| Block ID | Contents | Light Level |
|---|---|---|
| `deeperdark:golden_cauldron` | Empty | 0 |
| `deeperdark:water_golden_cauldron` | Water (levels 1–3) | 0 |
| `deeperdark:lava_golden_cauldron` | Lava | 15 |
| `deeperdark:powder_snow_golden_cauldron` | Powder Snow (levels 1–3) | 0 |

Only the empty `golden_cauldron` state has a corresponding item. The filled states are technical block states and cannot be obtained directly as items.

# Interactions

The Golden Cauldron supports all the same interactions as its vanilla counterpart:

## Filling
| Item Used | Result |
|---|---|
| Water Bucket | Becomes Water Golden Cauldron (level 3) |
| Lava Bucket | Becomes Lava Golden Cauldron |
| Powder Snow Bucket | Becomes Powder Snow Golden Cauldron (level 3) |

A lava bucket cannot be used to fill the cauldron if the cauldron is submerged in water.

## Water Interactions
The Water Golden Cauldron accepts the same interactions as the vanilla water cauldron, including:
- Water bottles (fills cauldron, returns glass bottle)
- Dye interactions (dyeing leather armor, banners, etc.)
- Washing items in the cauldron

## Emptying
The water and powder snow variants require **level 3** to be emptied with a bucket. Attempting to fill a bucket from a partially-filled cauldron has no effect.

| Interaction | Result |
|---|---|
| Empty Bucket on Water (level 3) | Returns Water Bucket, cauldron becomes empty |
| Empty Bucket on Lava | Returns Lava Bucket, cauldron becomes empty |
| Empty Bucket on Powder Snow (level 3) | Returns Powder Snow Bucket, cauldron becomes empty |

## Precipitation
The Golden Cauldron fills with water from rain and with powder snow from snowfall, identical to the vanilla cauldron.

## Stalactite Drip
Pointed dripstone above a Golden Cauldron will fill it with water or lava via dripping, consistent with vanilla behavior.

# Crafting
> The crafting recipe for the Golden Cauldron has not yet been specified in this documentation. Check the in-game recipe book for current crafting details.
