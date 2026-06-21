# Overview
Moss Growth is a passive world mechanic that causes certain stone and cobblestone blocks to gradually develop mossy variants over time. This simulates the natural accumulation of moss in damp, unattended environments. The feature is configurable and enabled by default.

# Affected Blocks
The following block conversions are possible through natural moss growth:

| Original Block     | Mossy Variant            |
| ------------------ | ------------------------ |
| Cobblestone        | Mossy Cobblestone        |
| Cobblestone Wall   | Mossy Cobblestone Wall   |
| Cobblestone Slab   | Mossy Cobblestone Slab   |
| Cobblestone Stairs | Mossy Cobblestone Stairs |
| Stone Bricks       | Mossy Stone Bricks       |
| Stone Brick Wall   | Mossy Stone Brick Wall   |
| Stone Brick Slab   | Mossy Stone Brick Slab   |
| Stone Brick Stairs | Mossy Stone Brick Stairs |
| Stone Brick Pillar | Mossy Stone Brick Pillar |

Moss growth is bidirectional in the sense that these are the only transitions — mossy variants do not convert back.

# Mechanics

## Timing
Moss growth is checked every **20 ticks** (once per second). Each check, eligible blocks have a random chance to convert based on the base chance and any applicable multipliers.

## Base Chance
The default base chance is `0.001` per check (approximately once every 5–10 in-game days under typical conditions). This value is configurable via `mossBaseChance` in `deeperdark.yaml`.

## Spreading
If a block is adjacent to an existing **mossy block**, **moss carpet**, or **moss block**, its conversion chance is increased by a flat **15%** bonus. This bonus encourages organic clustering of moss in areas that are already mossy.

## Underwater Multiplier
Blocks that are in contact with water — either adjacent to a water block or in a waterlogged state — receive a **3× multiplier** to their moss chance. Moss grows significantly faster in wet environments. This is configurable via `mossUnderwaterMultiplier`.

## Stone Brick Multiplier
Stone brick variants convert at **50% the rate** of cobblestone variants by default. This reflects that carved stone bricks are more resistant to moss than raw cobblestone. This is configurable via `stoneBrickMossMultiplier`.

## De-mossing
If players want to un-moss a block, they can use an axe and right click it. When this happens, it will play the scrape sound that plays when you unwax a copper block. 

# Configuration
All moss growth settings are found in `deeperdark.yaml` under the moss growth section:

| Key                        | Default | Description                                    |
| -------------------------- | ------- | ---------------------------------------------- |
| `mossGrowthEnabled`        | `true`  | Enables or disables the feature entirely       |
| `mossBaseChance`           | `0.001` | Base probability per second per eligible block |
| `mossUnderwaterMultiplier` | `3.0`   | Multiplier applied to blocks touching water    |
| `stoneBrickMossMultiplier` | `0.5`   | Multiplier applied to stone brick variants     |
