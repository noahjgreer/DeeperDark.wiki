# Overview
The mod allows for specific sounds to play in response to player events: sending a chat message, dying, joining the server, and taking damage.

## Configuration
Configuration is stored in the `deeperdark.yaml` file under the `playerSounds` key. Players not listed will not have custom sounds.

```yaml
playerSounds:
    FinniTheFox:
        sendMessageSound: entity.cat.ambient
        deathMessageSound: entity.cat.death
        joinMessageSound: entity.cat.stray_ambient
        hurtSound: entity.cat.hurt
        pitch: 2.0
        pitchDeviance: 0.2
    snotbane:
        sendMessageSound: entity.parrot.ambient
        deathMessageSound: entity.parrot.death
        joinMessageSound: entity.parrot.ambient
        hurtSound: entity.parrot.hurt
        pitch: 0.5
        pitchDeviance: 0.2
```

### Profile fields
- **Root** — the player's username
- `sendMessageSound` — played globally when the player sends a chat message
- `deathMessageSound` — played globally when the player dies
- `joinMessageSound` — played globally when the player joins the server
- `hurtSound` — played to nearby players (within 16 blocks) when the player takes damage; replaces the vanilla hurt sound for that player
- `pitch` — base pitch for all sounds in this profile
- `pitchDeviance` — max ± random variance added to the pitch each time a sound plays (e.g. `0.2` gives a range of ±0.2)

## Behavior
- **Global sounds** (send, death, join) play at each listener's own position so distance has no effect.
- **Hurt sound** plays at the damaged player's position and is only sent to players within 16 blocks. It replaces the vanilla player-hurt sound entirely for players that have one configured.
- The `pitchDeviance` randomness is recalculated independently each time a sound fires.

## Client Configuration
Players control their own listening preferences with `/ddclient player_sounds`.

### Toggle sounds on/off
```
/ddclient player_sounds false
/ddclient player_sounds true
```
Adds or removes the player from an exclusion list stored in the config. Excluded players do not receive any Player Sounds packets.

### Set personal volume
```
/ddclient player_sounds volume <0.0–1.0>
```
Default volume is `0.80`.

### Set your own sounds (self)
```
/ddclient player_sounds send <sound_id>
/ddclient player_sounds death <sound_id>
/ddclient player_sounds join <sound_id>
/ddclient player_sounds hurt <sound_id>
/ddclient player_sounds pitch <0.01–4.0>
/ddclient player_sounds pitchdeviance <0.0–2.0>
```

### Set another player's sounds (operators only)
```
/ddclient player_sounds set <player> send <sound_id>
/ddclient player_sounds set <player> death <sound_id>
/ddclient player_sounds set <player> join <sound_id>
/ddclient player_sounds set <player> hurt <sound_id>
/ddclient player_sounds set <player> pitch <0.01–4.0>
/ddclient player_sounds set <player> pitchdeviance <0.0–2.0>
```

Sound IDs support vanilla shorthand (`entity.cat.ambient`), explicit namespaces (`minecraft:entity.cat.ambient`), and mod sounds (`deeperdark:entity.snake.ambient`).

## Migration from Chat Sounds
If upgrading from an older config that used `chatSounds`, rename the key to `playerSounds` in your `deeperdark.yaml`. The `chatSoundExclusions` and `chatSoundVolumes` keys should also be renamed to `playerSoundExclusions` and `playerSoundVolumes` respectively.
