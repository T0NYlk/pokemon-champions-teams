# Mudanças do Champions em relação a Scarlet/Violet (detectadas no código do Showdown)

> Gerado automaticamente em 2026-12-15 06:02 UTC a partir do Pokémon Showdown (mod `champions`, commit `a458f9d8c3`). Regulação atual: **Reg M-D**. Não edite à mão: rode o workflow de atualização.

Golpes e habilidades que funcionam diferente no Champions. Sempre use estes valores, nunca os de SV.

## Golpes alterados

| Golpe | O que mudou | Texto no Champions | Texto em SV |
|---|---|---|---|
| Apple Acid | basePower: 80 → 90 | 100% chance to lower the target's Sp. Def by 1. | 100% chance to lower the target's Sp. Def by 1. |
| Baneful Bunker | PP (escala Champions): 12 → 8 | Protects from moves. Contact: poison. | Protects from moves. Contact: poison. |
| Beak Blast | basePower: 100 → 120; PP (escala Champions): 16 → 8 | Burns on contact with the user before it moves. | Burns on contact with the user before it moves. |
| Belch | efeito alterado (ver descrição) | Fails unless the user has eaten a Berry. | Cannot be selected until the user eats a Berry. |
| Bone Rush | basePower: 25 → 30 | Hits 2-5 times in one turn. | Hits 2-5 times in one turn. |
| Burn Up | ajuste interno | User's Fire type becomes typeless; must be Fire. | User's Fire type becomes typeless; must be Fire. |
| Clangorous Soul | precisão: 100 → nunca erra | User loses 33% of its max HP. +1 to all stats. | User loses 33% of its max HP. +1 to all stats. |
| Corrosive Gas | ajuste interno | Removes adjacent Pokemon's held items. | Removes adjacent Pokemon's held items. |
| Crabhammer | accuracy: 90 → 95 | High critical hit ratio. | High critical hit ratio. |
| Crush Claw | ganhou flags: slicing | 50% chance to lower the target's Defense by 1. | 50% chance to lower the target's Defense by 1. |
| Curse | efeito alterado (ver descrição) | Curses if Ghost, else -1 Spe, +1 Atk, +1 Def. | Curses if Ghost, else -1 Spe, +1 Atk, +1 Def. |
| Dire Claw | ganhou flags: slicing | 30% chance to sleep, poison, or paralyze target. | 50% chance to sleep, poison, or paralyze target. |
| Disable | ajuste interno | For 4 turns, disables the target's last move used. | For 4 turns, disables the target's last move used. |
| Double Shock | ganhou flags: punch | User's Electric type: typeless; must be Electric. | User's Electric type: typeless; must be Electric. |
| Dragon Cheer | ganhou flags: sound | Ally: Crit ratio +1, or +2 if ally is Dragon type. | Ally: Crit ratio +1, or +2 if ally is Dragon type. |
| Dragon Claw | ganhou flags: slicing | No additional effect. | No additional effect. |
| Electrify | ajuste interno | Changes the target's move to Electric this turn. | Changes the target's move to Electric this turn. |
| Encore | ajuste interno | Target repeats its last move for its next 3 turns. | Target repeats its last move for its next 3 turns. |
| Fake Out | efeito alterado (ver descrição) | Hits first. First turn out only. 100% flinch chance. | Hits first. First turn out only. 100% flinch chance. |
| Fire Lash | basePower: 80 → 90 | 100% chance to lower the target's Defense by 1. | 100% chance to lower the target's Defense by 1. |
| First Impression | basePower: 90 → 100; efeito alterado (ver descrição) | Nearly always goes first. First turn out only. | Nearly always goes first. First turn out only. |
| Freeze-Dry | efeito alterado (ver descrição) | Super effective on Water. | 10% chance to freeze. Super effective on Water. |
| Frost Breath | accuracy: 90 → 100 | Always results in a critical hit. | Always results in a critical hit. |
| Grav Apple | basePower: 80 → 90 | Target: 100% -1 Def. During Gravity: 1.5x power. | Target: 100% -1 Def. During Gravity: 1.5× power. |
| Growth | type: Normal → Grass | Raises user's Attack and Sp. Atk by 1; 2 in Sun. | Raises user's Attack and Sp. Atk by 1; 2 in Sun. |
| Howl | ganhou flags: bypasssub | Raises the user's and ally's Attack by 1. | Raises the user's and ally's Attack by 1. |
| Infernal Parade | basePower: 60 → 65 | 30% burn. 2x power if target is already statused. | 30% burn. 2× power if target is already statused. |
| Iron Head | ajuste interno | 20% chance to make the target flinch. | 30% chance to make the target flinch. |
| King's Shield | PP (escala Champions): 12 → 8 | Protects from damaging attacks. Contact: -1 Atk. | Protects from damaging attacks. Contact: -1 Atk. |
| Last Resort | efeito alterado (ver descrição) | Fails unless each known move has been used. | Fails unless each known move has been used. |
| Light of Ruin | ajuste interno | Has 1/2 recoil. | Has 1/2 recoil. |
| Make It Rain | accuracy: 100 → 95 | Lowers the user's Sp. Atk by 2. Hits foe(s). | Lowers the user's Sp. Atk by 1. Hits foe(s). |
| Metal Sound | accuracy: 85 → 100 | Lowers the target's Sp. Def by 2. | Lowers the target's Sp. Def by 2. |
| Meteor Assault | basePower: 150 → 170 | User cannot move next turn. | User cannot move next turn. |
| Milk Drink | target: self → adjacentAllyOrSelf | Heals the user by 50% of its max HP. | Heals the user by 50% of its max HP. |
| Moonblast | ajuste interno | 10% chance to lower the target's Sp. Atk by 1. | 30% chance to lower the target's Sp. Atk by 1. |
| Mountain Gale | basePower: 100 → 120 | 30% chance to make the target flinch. | 30% chance to make the target flinch. |
| Night Daze | basePower: 85 → 90 | 40% chance to lower the target's accuracy by 1. | 40% chance to lower the target's accuracy by 1. |
| Night Slash | PP (escala Champions): 16 → 20 | High critical hit ratio. | High critical hit ratio. |
| No Retreat | ajuste interno | Raises all stats by 1 (not acc/eva). Traps user. | Raises all stats by 1 (not acc/eva). Traps user. |
| Octolock | ajuste interno | Traps target, lowers Def and SpD by 1 each turn. | Traps target, lowers Def and SpD by 1 each turn. |
| Order Up | efeito alterado (ver descrição) | Curly|Droopy|Stretchy eaten: +1 Atk|Def|Spe. | Curly|Droopy|Stretchy eaten: +1 Atk|Def|Spe. |
| Power Shift | ajuste interno | Switches user's Attack and Defense stats. | Switches user's Attack and Defense stats. |
| Protect | PP (escala Champions): 12 → 8 | Prevents moves from affecting the user this turn. | Prevents moves from affecting the user this turn. |
| Psyshield Bash | basePower: 70 → 90 | 100% chance to raise the user's Defense by 1. | 100% chance to raise the user's Defense by 1. |
| Rage Fist | ajuste interno | +50 BP/hit on user. Max 6 hits. Resets on switch-out. | +50 power for each time user was hit. Max 6 hits. |
| Rock Slide | accuracy: 90 → 95 | 20% chance to make the foe(s) flinch. | 30% chance to make the foe(s) flinch. |
| Salt Cure | ajuste interno | Deals 1/16 max HP each turn; 1/8 on Steel, Water. | Deals 1/8 max HP each turn; 1/4 on Steel, Water. |
| Sandstorm | PP (escala Champions): 12 → 8 | For 5 turns, a sandstorm rages. Rock: 1.5x SpD. | For 5 turns, a sandstorm rages. Rock: 1.5× SpD. |
| Screech | accuracy: 85 → 100 | Lowers the target's Defense by 2. | Lowers the target's Defense by 2. |
| Shadow Claw | ganhou flags: slicing | High critical hit ratio. | High critical hit ratio. |
| Slash | basePower: 70 → 80 | High critical hit ratio. | High critical hit ratio. |
| Snap Trap | type: Grass → Steel | Traps and damages the target for 4-5 turns. | Traps and damages the target for 4-5 turns. |
| Snipe Shot | basePower: 80 → 85 | High critical hit ratio. Cannot be redirected. | High critical hit ratio. Cannot be redirected. |
| Snowscape | PP (escala Champions): 12 → 8 | For 5 turns, snow falls. Ice: 1.5x Def. | For 5 turns, snow falls. Ice: 1.5× Def. |
| Spiky Shield | PP (escala Champions): 12 → 8 | Protects from moves. Contact: loses 1/8 max HP. | Protects from moves. Contact: loses 1/8 max HP. |
| Spirit Shackle | basePower: 80 → 90 | Prevents the target from switching out. | Prevents the target from switching out. |
| Steel Wing | accuracy: 90 → 100 | 10% chance to raise the user's Defense by 1. | 10% chance to raise the user's Defense by 1. |
| Storm Throw | ajuste interno | Always results in a critical hit. | Always results in a critical hit. |
| Strength Sap | PP (escala Champions): 12 → 8 | User heals HP=target's Atk stat. Lowers Atk by 1. | User heals HP=target's Atk stat. Lowers Atk by 1. |
| Stuff Cheeks | efeito alterado (ver descrição) | Fails unless a Berry is held. User eats Berry, Def +2. | Must hold Berry to use. User eats Berry, Def +2. |
| Syrup Bomb | accuracy: 85 → 90 | Target's Speed is lowered by 1 stage for 3 turns. | Target's Speed is lowered by 1 stage for 3 turns. |
| Toxic Thread | ajuste interno | Lowers the target's Speed by 2 and poisons it. | Lowers the target's Speed by 1 and poisons it. |
| Trick-or-Treat | ajuste interno | Adds Ghost to the target's type(s). | Adds Ghost to the target's type(s). |
| Trop Kick | basePower: 70 → 85 | 100% chance to lower the target's Attack by 1. | 100% chance to lower the target's Attack by 1. |
| Wish | PP (escala Champions): 12 → 8 | Next turn, 50% of the user's max HP is restored. | Next turn, 50% of the user's max HP is restored. |

## Habilidades alteradas ou novas

| Habilidade | Texto no Champions | Texto em SV | Nova? |
|---|---|---|---|
| Air Lock | While this Pokemon is active, the effects of weather conditions are disabled. | While this Pokemon is active, the effects of weather conditions are disabled. |  |
| Anger Shell | At 1/2 or less of this Pokemon's max HP: +1 Atk, Sp. Atk, Spe, and -1 Def, Sp. Def. | At 1/2 or less of this Pokemon's max HP: +1 Atk, Sp. Atk, Spe, and -1 Def, Sp. Def. |  |
| Arena Trap | Prevents opposing Pokemon from choosing to switch out unless they are airborne. | Prevents opposing Pokemon from choosing to switch out unless they are airborne. |  |
| As One (Glastrier) | Combination of the Unnerve and Chilling Neigh Abilities. | Combination of the Unnerve and Chilling Neigh Abilities. |  |
| As One (Spectrier) | Combination of the Unnerve and Grim Neigh Abilities. | Combination of the Unnerve and Grim Neigh Abilities. |  |
| Aura Break | While this Pokemon is active, the Dark Aura and Fairy Aura power modifier is 0.75x. | While this Pokemon is active, the Dark Aura and Fairy Aura power modifier is 0.75×. |  |
| Aura Guard | This Pokemon receives 1/2 damage from contact moves. | This Pokemon receives 1/2 damage from contact moves. | sim |
| Bad Dreams | Causes sleeping foes to lose 1/8 of their max HP at the end of each turn. | Causes sleeping foes to lose 1/8 of their max HP at the end of each turn. |  |
| Ball Fetch | No competitive use. | No competitive use. |  |
| Battery | This Pokemon's allies have the power of their special attacks multiplied by 1.3. | This Pokemon's allies have the power of their special attacks multiplied by 1.3. |  |
| Beads of Ruin | Active Pokemon without this Ability have their Special Defense multiplied by 0.75. | Active Pokemon without this Ability have their Special Defense multiplied by 0.75. |  |
| Beast Boost | This Pokemon's highest stat is raised by 1 if it attacks and KOes another Pokemon. | This Pokemon's highest stat is raised by 1 if it attacks and KOes another Pokemon. |  |
| Berserk | This Pokemon's Sp. Atk is raised by 1 when it reaches 1/2 or less of its max HP. | This Pokemon's Sp. Atk is raised by 1 when it reaches 1/2 or less of its max HP. |  |
| Chilling Neigh | This Pokemon's Attack is raised by 1 stage if it attacks and KOes another Pokemon. | This Pokemon's Attack is raised by 1 stage if it attacks and KOes another Pokemon. |  |
| Comatose | This Pokemon cannot be statused, and is considered to be asleep. | This Pokemon cannot be statused, and is considered to be asleep. |  |
| Cotton Down | If this Pokemon is hit, it lowers the Speed of all other Pokemon on the field 1 stage. | If this Pokemon is hit, it lowers the Speed of all other Pokemon on the field 1 stage. |  |
| Dancer | After another Pokemon uses a dance move, this Pokemon uses the same move. | After another Pokemon uses a dance move, this Pokemon uses the same move. |  |
| Dark Aura | While this Pokemon is active, a Dark move used by any Pokemon has 1.33x power. | While this Pokemon is active, a Dark move used by any Pokemon has 1.33× power. |  |
| Dauntless Shield | On switch-in, this Pokemon's Defense is raised by 1 stage. Once per battle. | On switch-in, this Pokemon's Defense is raised by 1 stage. Once per battle. |  |
| Dazzling | This Pokemon and its allies are protected from opposing priority moves. | This Pokemon and its allies are protected from opposing priority moves. |  |
| Defeatist | While this Pokemon has 1/2 or less of its max HP, its Attack and Sp. Atk are halved. | While this Pokemon has 1/2 or less of its max HP, its Attack and Sp. Atk are halved. |  |
| Delta Stream | On switch-in, strong winds begin until this Ability is not active in battle. | On switch-in, strong winds begin until this Ability is not active in battle. |  |
| Desolate Land | On switch-in, extremely harsh sunlight begins until this Ability is not active in battle. | On switch-in, extremely harsh sunlight begins until this Ability is not active in battle. |  |
| Dragonize | This Pokemon's Normal-type moves become Dragon type and have 1.2x power. | This Pokemon's Normal-type moves become Dragon type and have 1.2× power. | sim |
| Eelevate | This Pokemon is immune to Ground; +1 to highest stat if it KOes another Pokemon. | This Pokemon is immune to Ground; +1 to highest stat if it KOes another Pokemon. | sim |
| Embody Aspect (Cornerstone) | Terastallized Cornerstone Mask Ogerpon: On switch-in, Defense is raised by 1 stage. | Terastallized Cornerstone Mask Ogerpon: On switch-in, Defense is raised by 1 stage. |  |
| Embody Aspect (Hearthflame) | Terastallized Hearthflame Mask Ogerpon: On switch-in, Attack is raised by 1 stage. | Terastallized Hearthflame Mask Ogerpon: On switch-in, Attack is raised by 1 stage. |  |
| Embody Aspect (Teal) | Terastallized Teal Mask Ogerpon: On switch-in, Speed is raised by 1 stage. | Terastallized Teal Mask Ogerpon: On switch-in, Speed is raised by 1 stage. |  |
| Embody Aspect (Wellspring) | Terastallized Wellspring Mask Ogerpon: On switch-in, Special Defense is raised by 1 stage. | Terastallized Wellspring Mask Ogerpon: On switch-in, Special Defense is raised by 1 stage. |  |
| Emergency Exit | This Pokemon switches out when it reaches 1/2 or less of its maximum HP. | This Pokemon switches out when it reaches 1/2 or less of its maximum HP. |  |
| Fire Mane | This Pokemon's offensive stat is multiplied by 1.5 while using a Fire-type attack. | This Pokemon's offensive stat is multiplied by 1.5 while using a Fire-type attack. | sim |
| Flare Boost | While this Pokemon is burned, its special attacks have 1.5x power. | While this Pokemon is burned, its special attacks have 1.5× power. |  |
| Flash Fire | This Pokemon's Fire attacks do 1.5x damage if hit by one Fire move; Fire immunity. | This Pokemon's Fire attacks do 1.5× damage if hit by one Fire move; Fire immunity. |  |
| Flower Gift | If user is Cherrim and Sun is active, it and allies' Attack and Sp. Def are 1.5x. | If user is Cherrim and Sun is active, it and allies' Attack and Sp. Def are 1.5×. |  |
| Full Metal Body | Prevents other Pokemon from lowering this Pokemon's stat stages. | Prevents other Pokemon from lowering this Pokemon's stat stages. |  |
| Galvanize | This Pokemon's Normal-type moves become Electric type and have 1.2x power. | This Pokemon's Normal-type moves become Electric type and have 1.2× power. |  |
| Gorilla Tactics | This Pokemon's Attack is 1.5x, but it can only select the first move it executes. | This Pokemon's Attack is 1.5×, but it can only select the first move it executes. |  |
| Grim Neigh | This Pokemon's Sp. Atk is raised by 1 stage if it attacks and KOes another Pokemon. | This Pokemon's Sp. Atk is raised by 1 stage if it attacks and KOes another Pokemon. |  |
| Gulp Missile | When hit after Surf/Dive, attacker takes 1/4 max HP and -1 Defense or paralysis. | When hit after Surf/Dive, attacker takes 1/4 max HP and -1 Defense or paralysis. |  |
| Hadron Engine | On switch-in, summons Electric Terrain. During Electric Terrain, Sp. Atk is 1.3333x. | On switch-in, summons Electric Terrain. During Electric Terrain, Sp. Atk is 1.3333×. |  |
| Healer | 50% chance this Pokemon's ally has its status cured at the end of each turn. | 30% chance this Pokemon's ally has its status cured at the end of each turn. |  |
| Honey Gather | No competitive use. | No competitive use. |  |
| Ice Face | If Eiscue, the first physical hit it takes deals 0 damage. Effect is restored in Snow. | If Eiscue, the first physical hit it takes deals 0 damage. Effect is restored in Snow. |  |
| Ice Scales | This Pokemon receives 1/2 damage from special attacks. | This Pokemon receives 1/2 damage from special attacks. |  |
| Intrepid Sword | On switch-in, this Pokemon's Attack is raised by 1 stage. Once per battle. | On switch-in, this Pokemon's Attack is raised by 1 stage. Once per battle. |  |
| Iron Barbs | Pokemon making contact with this Pokemon lose 1/8 of their max HP. | Pokemon making contact with this Pokemon lose 1/8 of their max HP. |  |
| Lingering Aroma | Making contact with this Pokemon has the attacker's Ability become Lingering Aroma. | Making contact with this Pokemon has the attacker's Ability become Lingering Aroma. |  |
| Magnet Pull | Prevents opposing Steel-type Pokemon from choosing to switch out. | Prevents opposing Steel-type Pokemon from choosing to switch out. |  |
| Mega Sol | This Pokemon's moves are used as if the effects of Sun were active. | This Pokemon's moves are used as if the effects of Sun were active. | sim |
| Mind's Eye | Fighting, Normal moves hit Ghost. Accuracy can't be lowered, ignores evasiveness. | Fighting, Normal moves hit Ghost. Accuracy can't be lowered, ignores evasiveness. |  |
| Misty Surge | On switch-in, this Pokemon summons Misty Terrain. | On switch-in, this Pokemon summons Misty Terrain. |  |
| Multitype | If this Pokemon is an Arceus, its type changes to match its held Plate. | If this Pokemon is an Arceus, its type changes to match its held Plate. |  |
| Mycelium Might | This Pokemon's Status moves go last in their priority bracket and ignore Abilities. | This Pokemon's Status moves go last in their priority bracket and ignore Abilities. |  |
| Natural Cure | This Pokemon has its non-volatile status condition cured when it switches out. | This Pokemon has its non-volatile status condition cured when it switches out. |  |
| Neuroforce | This Pokemon's attacks that are super effective against the target do 1.25x damage. | This Pokemon's attacks that are super effective against the target do 1.25× damage. |  |
| Neutralizing Gas | While this Pokemon is active, Abilities have no effect. | While this Pokemon is active, Abilities have no effect. |  |
| Normalize | This Pokemon's moves are changed to be Normal type and have 1.2x power. | This Pokemon's moves are changed to be Normal type and have 1.2× power. |  |
| Orichalcum Pulse | On switch-in, summons Sun. During Sun, Attack is 1.3333x. | On switch-in, summons Sun. During Sun, Attack is 1.3333×. |  |
| Pastel Veil | This Pokemon and its allies cannot be poisoned. On switch-in, cures poisoned allies. | This Pokemon and its allies cannot be poisoned. On switch-in, cures poisoned allies. |  |
| Perish Body | Making contact with this Pokemon starts the Perish Song effect for it and the attacker. | Making contact with this Pokemon starts the Perish Song effect for it and the attacker. |  |
| Piercing Drill | This Pokemon's contact moves ignore a target's protection and deal 1/4 the usual damage. | This Pokemon's contact moves ignore a target's protection and deal 1/4 the usual damage. | sim |
| Poison Puppeteer | Pecharunt: If this Pokemon poisons a target, the target also becomes confused. | Pecharunt: If this Pokemon poisons a target, the target also becomes confused. |  |
| Power Construct | If Zygarde 10%/50%, changes to Complete if at 1/2 max HP or less at end of turn. | If Zygarde 10%/50%, changes to Complete if at 1/2 max HP or less at end of turn. |  |
| Power Spot | This Pokemon's allies have the power of their moves multiplied by 1.3. | This Pokemon's allies have the power of their moves multiplied by 1.3. |  |
| Power of Alchemy | This Pokemon copies the Ability of an ally that faints. | This Pokemon copies the Ability of an ally that faints. |  |
| Primordial Sea | On switch-in, heavy rain begins until this Ability is not active in battle. | On switch-in, heavy rain begins until this Ability is not active in battle. |  |
| Prism Armor | This Pokemon receives 3/4 damage from supereffective attacks. | This Pokemon receives 3/4 damage from supereffective attacks. |  |
| Propeller Tail | This Pokemon's moves cannot be redirected to a different target by any effect. | This Pokemon's moves cannot be redirected to a different target by any effect. |  |
| Protosynthesis | Sun active or Booster Energy used: highest stat is 1.3x, or 1.5x if Speed. | Sun active or Booster Energy used: highest stat is 1.3×, or 1.5× if Speed. |  |
| Quark Drive | Electric Terrain active or Booster Energy used: highest stat is 1.3x, or 1.5x if Speed. | Electric Terrain active or Booster Energy used: highest stat is 1.3×, or 1.5× if Speed. |  |
| RKS System | If this Pokemon is a Silvally, its type changes to match its held Memory. | If this Pokemon is a Silvally, its type changes to match its held Memory. |  |
| Regenerator | This Pokemon restores 1/3 of its maximum HP, rounded down, when it switches out. | This Pokemon restores 1/3 of its maximum HP, rounded down, when it switches out. |  |
| Rocky Payload | This Pokemon's offensive stat is multiplied by 1.5 while using a Rock-type attack. | This Pokemon's offensive stat is multiplied by 1.5 while using a Rock-type attack. |  |
| Run Away | No competitive use. | No competitive use. |  |
| Schooling | If user is Wishiwashi, changes to School Form if it has > 1/4 max HP, else Solo Form. | If user is Wishiwashi, changes to School Form if it has > 1/4 max HP, else Solo Form. |  |
| Serene Grace | This Pokemon's moves have their secondary effect chance doubled. | This Pokemon's moves have their secondary effect chance doubled. |  |
| Shadow Shield | If this Pokemon is at full HP, damage taken from attacks is halved. | If this Pokemon is at full HP, damage taken from attacks is halved. |  |
| Shields Down | If Minior, switch-in/end of turn it changes to Core at 1/2 max HP or less, else Meteor. | If Minior, switch-in/end of turn it changes to Core at 1/2 max HP or less, else Meteor. |  |
| Soul-Heart | This Pokemon's Special Attack is raised by 1 stage when another Pokemon faints. | This Pokemon's Special Attack is raised by 1 stage when another Pokemon faints. |  |
| Special Order | On switch-in, this Pokemon's Sp. Atk is raised by 1 stage. | On switch-in, this Pokemon's Sp. Atk is raised by 1 stage. | sim |
| Spicy Spray | If this Pokemon is hit by an attack, the attacker becomes burned. | If this Pokemon is hit by an attack, the attacker becomes burned. | sim |
| Stalwart | This Pokemon's moves ignore substitutes and cannot be redirected by any effect. | This Pokemon's moves cannot be redirected to a different target by any effect. |  |
| Steam Engine | This Pokemon's Speed is raised by 6 stages after it is damaged by Fire/Water moves. | This Pokemon's Speed is raised by 6 stages after it is damaged by Fire/Water moves. |  |
| Steelworker | This Pokemon's offensive stat is multiplied by 1.5 while using a Steel-type attack. | This Pokemon's offensive stat is multiplied by 1.5 while using a Steel-type attack. |  |
| Sword of Ruin | Active Pokemon without this Ability have their Defense multiplied by 0.75. | Active Pokemon without this Ability have their Defense multiplied by 0.75. |  |
| Tablets of Ruin | Active Pokemon without this Ability have their Attack multiplied by 0.75. | Active Pokemon without this Ability have their Attack multiplied by 0.75. |  |
| Tangling Hair | Pokemon making contact with this Pokemon have their Speed lowered by 1 stage. | Pokemon making contact with this Pokemon have their Speed lowered by 1 stage. |  |
| Tera Shell | Terapagos: If full HP, attacks taken have 0.5x effectiveness unless naturally immune. | Terapagos: If full HP, attacks taken have 0.5× effectiveness unless naturally immune. |  |
| Tera Shift | If this Pokemon is a Terapagos, it transforms into its Terastal Form on entry. | If this Pokemon is a Terapagos, it transforms into its Terastal Form on entry. |  |
| Teraform Zero | Terapagos: Terastallizing ends the effects of weather and terrain. Once per battle. | Terapagos: Terastallizing ends the effects of weather and terrain. Once per battle. |  |
| Teravolt | This Pokemon's moves and their effects ignore the Abilities of other Pokemon. | This Pokemon's moves and their effects ignore the Abilities of other Pokemon. |  |
| Tinted Lens | This Pokemon's attacks that are not very effective on a target deal double damage. | This Pokemon's attacks that are not very effective on a target deal double damage. |  |
| Toxic Boost | While this Pokemon is poisoned, its physical attacks have 2x power. | While this Pokemon is poisoned, its physical attacks have 1.5× power. |  |
| Toxic Chain | This Pokemon's attacks have a 30% chance of badly poisoning. | This Pokemon's attacks have a 30% chance of badly poisoning. |  |
| Triage | This Pokemon's healing moves have their priority increased by 3. | This Pokemon's healing moves have their priority increased by 3. |  |
| Truant | This Pokemon skips every other turn instead of using a move. | This Pokemon skips every other turn instead of using a move. |  |
| Turboblaze | This Pokemon's moves and their effects ignore the Abilities of other Pokemon. | This Pokemon's moves and their effects ignore the Abilities of other Pokemon. |  |
| Unseen Fist | This Pokemon's contact moves ignore a target's protection and deal 1/4 the usual damage. | This Pokemon's contact moves ignore the target's protection, except Max Guard. |  |
| Vessel of Ruin | Active Pokemon without this Ability have their Special Attack multiplied by 0.75. | Active Pokemon without this Ability have their Special Attack multiplied by 0.75. |  |
| Victory Star | This Pokemon and its allies' moves have their accuracy multiplied by 1.1. | This Pokemon and its allies' moves have their accuracy multiplied by 1.1. |  |
| Well-Baked Body | This Pokemon's Defense is raised 2 stages if hit by a Fire move; Fire immunity. | This Pokemon's Defense is raised 2 stages if hit by a Fire move; Fire immunity. |  |
| Wimp Out | This Pokemon switches out when it reaches 1/2 or less of its maximum HP. | This Pokemon switches out when it reaches 1/2 or less of its maximum HP. |  |
| Wind Power | This Pokemon gains the Charge effect when hit by a wind move or Tailwind begins. | This Pokemon gains the Charge effect when hit by a wind move or Tailwind begins. |  |
| Wind Rider | Attack raised by 1 if hit by a wind move or Tailwind begins. Wind move immunity. | Attack raised by 1 if hit by a wind move or Tailwind begins. Wind move immunity. |  |
| Wonder Guard | This Pokemon can only be damaged by supereffective moves and indirect damage. | This Pokemon can only be damaged by supereffective moves and indirect damage. |  |
| Wonder Skin | Status moves with accuracy checks are 50% accurate when used on this Pokemon. | Status moves with accuracy checks are 50% accurate when used on this Pokemon. |  |
| Zen Mode | If Darmanitan, at end of turn changes Mode to Standard if > 1/2 max HP, else Zen. | If Darmanitan, at end of turn changes Mode to Standard if > 1/2 max HP, else Zen. |  |

## Regras gerais do sistema (Champions)

- PP: todos os golpes usam a escala do Champions (máx. 20). Conversão: 5→8, 10→12, 15→16, 20+→20.
- Stats no nível 50: PV = base + 75 + SP; outros = (base + 20 + SP) × natureza. 66 SP no total, máx. 32 por stat. IVs sempre 31.
- Paralisia: 1/8 de chance de não agir (em SV é 1/4). Sono: dura 2 ou 3 turnos (1/3 de chance de acordar no 2º). Congelamento: no máx. 3 turnos, 1/4 de chance de descongelar por turno.
- Commander: golpes mirados no Tatsugiri que está dentro do Dondozo são redirecionados para outro alvo; golpes em área ignoram o Tatsugiri antes do cálculo, então o Dondozo leva o dano sem a redução de área (0,75x).
- Mega Evolução não se desfaz quando o Pokémon desmaia. Uma Mega por batalha.
- Trick Room: sem o "underflow" de velocidade (Pokémon muito rápidos não viram mais rápidos sob TR).
