# Overview
DeeperDark includes a number of smaller server-side features and tweaks that modify or extend vanilla behavior. Most are configurable via `deeperdark.yaml`.

---

# Fortune Enchantment Tweaks
The Fortune enchantment's drop behavior can be overridden with custom probabilities and drop caps.

| Config Key             | Default | Description                                         |
| ---------------------- | ------- | --------------------------------------------------- |
| `customFortuneEnabled` | —       | Enables the custom fortune system                   |
| `fortune1DropChance`   | —       | Drop multiplier chance for Fortune I                |
| `fortune2DropChance`   | —       | Drop multiplier chance for Fortune II               |
| `fortune3DropChance`   | —       | Drop multiplier chance for Fortune III              |
| `fortuneMaxDrops`      | —       | Maximum number of drops regardless of fortune level |

---

# Explosion Item Knockback
When enabled, items dropped in an explosion receive amplified knockback velocity, flinging them away from the blast center more dramatically than vanilla.

| Config Key                         | Default | Description                                            |
| ---------------------------------- | ------- | ------------------------------------------------------ |
| `explosionItemKnockbackEnabled`    | —       | Enables amplified item knockback from explosions       |
| `explosionItemKnockbackMultiplier` | `3.0`   | Scales the knockback velocity applied to dropped items |

---

# Piston Push Limit
The maximum number of blocks a piston can push in a single activation is configurable. Vanilla behavior is 12 blocks.

| Config Key        | Default | Description                      |
| ----------------- | ------- | -------------------------------- |
| `pistonPushLimit` | `12`    | Maximum blocks a piston can push |

---

# Enderman Block Pickup
By default, Endermen can only pick up a limited set of blocks. This setting allows Endermen to pick up any block in the game.

| Config Key                | Default | Description                                 |
| ------------------------- | ------- | ------------------------------------------- |
| `endermanPickUpAllBlocks` | —       | When `true`, Endermen can pick up any block |

---

# Baby Mob Spawning
DeeperDark can add baby variants of mobs that do not naturally spawn as babies in vanilla.

| Config Key             | Default | Description                               |
| ---------------------- | ------- | ----------------------------------------- |
| `babySkeletonsEnabled` | —       | Enables baby skeletons to spawn naturally |
| `babyCreepersEnabled`  | —       | Enables baby creepers to spawn naturally  |

---

# Charged Creeper Fishing
There is a small chance to catch a **Charged Creeper** while fishing. This is an easter egg feature with a very low probability.

| Config Key                    | Default              | Description                                 |
| ----------------------------- | -------------------- | ------------------------------------------- |
| `fishingChargedCreeperChance` | `0.0002` (1 in 5000) | Probability of fishing up a charged creeper |

---

# Zombie Follow Range
The range at which Zombies detect and pursue players can be adjusted.

| Config Key          | Default | Description                           |
| ------------------- | ------- | ------------------------------------- |
| `zombieFollowRange` | `35.0`  | Detection range for zombies in blocks |

---

# Nether Coordinate Multiplier
The Nether's coordinate scaling relative to the Overworld can be changed. Vanilla uses an 8:1 ratio (1 block in the Nether = 8 blocks in the Overworld). Setting this to `1.0` makes the dimensions 1:1.

| Config Key                   | Default | Description                        |
| ---------------------------- | ------- | ---------------------------------- |
| `netherCoordinateMultiplier` | `8.0`   | Overworld-to-Nether distance ratio |

---

# Leaves Decay (Leaves Be Gone)
A port of the "Leaves Be Gone" behavior causes leaf blocks to decay faster when the supporting log is removed. This reduces the visual clutter of floating leaf canopies after trees are chopped.

| Config Key          | Notes                             |
| ------------------- | --------------------------------- |
| Server-side feature | Configurable in `deeperdark.yaml` |

---

# Unloaded Activity Simulation
When enabled, the mod simulates activity for chunks that are not currently loaded, allowing certain world processes (like mob behavior or growth ticks) to continue to a degree even in unloaded areas.

| Config Key          | Notes                             |
| ------------------- | --------------------------------- |
| Server-side feature | Configurable in `deeperdark.yaml` |

---

# Wool Shearing Recipe
Combining a piece of **Wool** with **Shears** in a crafting table yields **4 String**. This allows players to reclaim string from wool they no longer need without needing a live sheep.

---

# Player Leashing
Players can be leashed and pulled around by other players or by leads attached to fences, using the same mechanics as leashing a mob. This is a novelty feature with no combat implications. It is only possible if the player being leashed is wearing a collar in their collar slot.
