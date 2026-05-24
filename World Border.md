# Overview
DeeperDark includes a custom world border system that is separate from and operates independently of the vanilla world border. It defines a circular safe zone centered on a configurable origin point. Players and mobs that venture outside this radius are pushed back toward the center with increasing force. This system runs on the server tick and is entirely configuration-driven.

# Behavior

## Player Pushback
When a player moves outside the safe zone, a repulsive force is applied toward the center of the border on every server tick. The force is **exponential**: the further outside the border the player is, the stronger the push. The formula applied is:

```
force = (exp(overlap * 0.1) - 1) * 0.2 * forceMultiplier
```

Where `overlap` is the distance in blocks that the player is beyond the safe radius. Force is capped at `4.0` blocks per tick to prevent extreme velocity.

By default, this pushback only affects players in **Survival mode**. Creative and Spectator mode players are unaffected. This behavior is configurable via `pushSurvivalModeOnly`.

## Vehicle Handling
If a player is riding a vehicle (boat, minecart, horse, etc.), the force is applied to the vehicle rather than the player directly. The controlling passenger is used to determine whether the vehicle should be pushed.

## Mob Pushback
Mobs that stray outside the border receive a **linear** pushback force:

```
force = overlap * 0.05 * forceMultiplier
```

Mob pushback is capped at `0.5` blocks per tick. If a mob is more than **16 blocks** beyond the safe radius, it is **despawned** immediately rather than pushed back. Mob pushing can be disabled entirely via `allowEntitySpawning`, which defaults to `false` (mobs are pushed back).

# Configuration
All world border settings are found in `deeperdark.yaml`:

| Key | Default | Description |
|---|---|---|
| `originX` | — | X coordinate of the border center |
| `originZ` | — | Z coordinate of the border center |
| `safeRadius` | `1000.0` | Radius in blocks of the safe zone |
| `forceMultiplier` | `0.5` | Scales the repulsion force for both players and mobs |
| `allowEntitySpawning` | `false` | When `false`, mobs outside the border are pushed back |
| `pushSurvivalModeOnly` | `true` | When `true`, the border only pushes Survival mode players |

# Commands
Border commands are under `/dd border` and require operator permission.

| Command | Description |
|---|---|
| `/dd border origin <x> <z>` | Set the center of the border |
| `/dd border radius <radius>` | Set the safe zone radius in blocks |
| `/dd border force <multiplier>` | Set the pushback force multiplier |
| `/dd border info` | Print current border configuration |
| `/dd border config allow_entity_spawning [bool]` | Toggle mob pushback outside the border |
| `/dd border config push_survival_only [bool]` | Toggle whether only survival players are pushed |

# Notes
- This system does not replace the vanilla world border. Both can be active simultaneously.
- The border is **circular**, not square.
- No visual indicator for this border is currently rendered (this differs from the vanilla border, which has a visible wall effect).
