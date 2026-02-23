# Overview
The creature is an entity that appears only within caves by default. The creature exhibits standoffish and shy behaviors, intended to invoke uncomfortability to the player. 
# Appearance
## Filetypes
The creature comes in four different variants. They are found in the mod's assets under these filenames:

1. `assets\minecraft\textures\entity\creature0.png`

2. `assets\minecraft\textures\entity\creature1.png`

3. `assets\minecraft\textures\entity\creature2.png`

4. `assets\minecraft\textures\entity\creature3.png`

Regardless of the file chosen, the png will always be in a 1:2 ratio, (usually at a resolution of 512 x 1024).

## Entity
The creature entity appears as a billboard, (no pitch, only yaw.) The creature will be 3 blocks in height, so scaled 1 + 1/3 it's default item model height, which is a 1 x 2 block or 16 x 32 pixel model. 

# Behavior
## Spawning
The creature only spawns in caves by default (below y=`52`). 

### Validity Test
Every `600` ticks, the game rolls a percentage, by default `0.5%`. Should it match, it will then pick a random player within the world. If the player's current y level is at or below the default of `52`, then the creature's begin spawning function will begin. If the player chosen is not at or below `52`, it will proceed to the next player. If none of the players on the server are below y=`52`, then the creature will wait another `600` ticks before rerunning the spawn validity test again.

### Begin Spawning
In the event that the validity test is passed, the creature will then run through a pathtracing algorithm starting from the player who passed the test should the pathtracing algorithm fail, the fallback radial algorithm will be used.

#### Creature Preferences (Criteria)
- Never stands out in the open
- Never goes above y=`52`
- Favors hiding behind corners or concealing blocks
- Prefers spaces of `3` blocks in height, but never lower.

#### Creature Pathtracing Algorithm
The pathtracing will crawl the caves or whatever enclosed corridors / space the player is in. The crawl will continue at least until it has reached the minimum crawl distance (`60` blocks by default). At which point, if it is able to keep crawling, it will do so until it either reaches a dead end, or hits the maximum distance of `120` blocks. When the minimum and maximum pathtracing points have been found, the creature will then be placed according it's preferences. The creature's overall position will be randomly selected between the `60` and `120` crawl range, but will favor areas where its preferable criteria are met. 

#### Creature Radial Placement Algorithm
Should the pathtracing algorithm not pass the test, the creature will use a fallback radial placement algorithm. Reasons the pathracing algorithm may not pass include:

- The player's space being too compact for a valid placement. (Doesn't meet the min crawl range)
- The height of the pathtraced environment being too short to meet the creature's preferences.
- Valid pathtracing distances exceed the maximum Y. 

The radial placement algorithm disregards path tracing from the player, and instead casts a radial sphere searching for nearby cave systems. The search range for the sphere must be within the crawl distance ranges. Should caves or free space be found that meet the creature's preferences, it will assess all valid locations within the radial results and pick one at random. 

In the event that the creature's placement fails both algorithms, it will be logged in the console for further inspection at a later time. Proceeding this, the creature will go back into it's validity test cycle.

# To Be Organized
- [ ] Player gets blindness when it disappears or when they get closer to it and they also get weakness.
- [ ] Encounters with the creature that are not separated by deaths lead to more intense effects.
- [ ] Encoutners with the creature increase the regional difficulty.
- [ ] Nausea during encounter