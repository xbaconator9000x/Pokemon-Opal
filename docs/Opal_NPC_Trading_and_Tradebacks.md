# Pokémon Opal — NPC Trading and Tradebacks

Status: Gameplay design record (implementation pending)
Region: Gondara

## Design intent

Make NPC trades flexible, reversible and useful for single-player trade evolutions without removing the actual trading mechanic. Ordinary trading NPCs should feel like people willing to negotiate a fair exchange, not one-time vending machines.

## Initial trade

- Each participating NPC offers a specific individual Pokémon. Each trader also has a preferred requested species (optionally form-specific). The player may fulfill that traditional species request or offer an eligible alternative.
- Always present the traditional preferred-species request first. If the player accepts, allow selection of a matching individual, waiving BST regardless of the disparity; normal safety and progression restrictions still apply. If the player declines or has no eligible preferred Pokémon, offer the alternative trade menu.
- For alternative offers only, compare the NPC's offered Pokémon and player's selected species/form's current base stat total (BST), using Opal's own species data, before either Pokémon evolves. A preferred-species match remains eligible even if selected through the alternative menu.
- Accept equal or higher BST, and allow a configurable tolerance below the NPC's offered BST. Proposed starting tolerance: 10% (minimum accepted BST = ceiling(0.90 × offered BST)); playtest before locking this value.
- Example: an NPC offering Alakazam should refuse a Pidgey but accept a Gengar. A low-BST trader offering Spearow should accept a Kadabra or Graveler.
- Level, IVs, EVs and held items do not contribute to BST. Check separate progression restrictions for special offers; eggs and plot-protected Pokémon are not ordinary trade candidates. Ensure obtainable early-game offers cannot undermine progression.
- Preview the exact Pokémon and ask for confirmation before the exchange. A rejected or cancelled selection consumes nothing.

Example dialogue:
> I'm looking for a Farfetch'd! Wanna trade one for my Dragonite?

If the player declines or cannot provide the requested species:
> Aww... Well, do you have anything else you wanna trade?

If an alternative fails the BST check:
> Hmm, I was hoping for something a bit stronger. Got another Pokémon?

Preferred requests are deliberately allowed to be unequal in BST, rewarding exploration and specific catches. Designers should place valuable preferred trades appropriately for progression. The trader's preferred request persists after a completed tradeback.

## Tradebacks

- After a completed trade, the same NPC retains the exact Pokémon the player traded away, with its current species and held item unchanged by NPC-side trade evolution.
- When spoken to again, the NPC offers to reverse the exchange. There is no time limit. Declining leaves the tradeback available.
- BST and initial offer eligibility checks are bypassed on a tradeback, provided the player returns the exact individual Pokémon originally received from that NPC.
- Returning an evolved, renamed, trained or otherwise legitimately modified version of that original Pokémon is valid. A different Pokémon of the same species is not valid.
- The NPC returns the player's original individual, not a regenerated copy, preserving its original trainer, personality, shininess, IVs, EVs, nature, nickname, moves and other persistent data, subject to normal evolution and trade effects.
- Every Pokémon received by the player is processed through the normal trade evolution pipeline, including eligible held-item evolutions, regardless of whether this is an initial trade or tradeback. NPC-side evolution is deliberately cancelled; see below. A tradeback does not undo completed evolution or restore consumed items.
- Once the exchange is reversed, the NPC may offer their now-returned Pokémon again for a new eligible trade. It is the actual returned individual, not a freshly generated duplicate.
- Only one outstanding exchange per trader. A new initial exchange cannot overwrite the NPC's held Pokémon before its tradeback is resolved.
- If the player releases or trades away the NPC's original Pokémon, a tradeback cannot proceed unless that exact individual is recovered. The NPC explains why; no substitute or free replacement is generated.

Example dialogue:
> Aww, didn't like my Spearow? Okay, do you want to trade back?

Use the original offered species name in this flavour line or adapt it to the individual's current name/species.

## NPC-side evolution cancellation

When an incoming Pokémon qualifies for a trade evolution, the NPC notices and deliberately stops it before the species changes or any evolution item is consumed. Following completion of the initial exchange (or a subsequent tradeback, if applicable), play contextual dialogue:

> Huh? [Pokémon name] is evolving?! 
>
> Nah mate, cut that out! I like ya just how you are.

Use the Pokémon's nickname where appropriate, and trigger this dialogue only when a trade evolution would genuinely be eligible. The NPC retains the exact unevolved individual and its held item. This is a character-driven cancellation, not a restriction on the player's ability to evolve Pokémon.

When the player receives that individual back, process its normal trade evolution immediately and show the full evolution animation. For item-based evolution, preserve the required item during NPC custody and consume it only on successful evolution on the player's side, according to the species' normal rules. Apply the same directional rule to all participating ordinary NPC trades. For simultaneous potential evolutions, finish the player's incoming evolution sequence and then present the NPC's cancellation dialogue.

Implementation: inspect the ROM base's trade-evolution eligibility and item handling; evaluate NPC-side eligibility without committing species or inventory changes. Store the unevolved Pokémon record, and invoke or adapt the existing player-side trade evolution routine on receipt. Avoid temporarily evolving and reverting the NPC's Pokémon. Exact hooks depend on the chosen ROM base.

## Examples

| NPC offer | Player offer | Initial exchange | Tradeback |
|---|---|---|---|
| Spearow | Kadabra | Accepted; NPC stops Kadabra's evolution | Return Spearow, then watch original Kadabra evolve into Alakazam |
| Spearow | Graveler | Accepted; NPC stops Graveler's evolution | Return Spearow, then watch original Graveler evolve into Golem |
| Spearow | Scyther holding Metal Coat | Accepted; NPC stops evolution and preserves Metal Coat | Return Spearow, watch original Scyther evolve into Scizor and consume Metal Coat |
| Dragonite (preferred: Farfetch'd) | Farfetch'd | Accepted regardless of BST | Return the original Dragonite to recover Farfetch'd |
| Dragonite (preferred: Farfetch'd) | Pidgey | Alternative refused due to BST | Not applicable |
| Alakazam | Pidgey | Alternative refused due to BST | Not applicable |
| Alakazam | Gengar | Accepted (comparable BST) | Return Alakazam, receive original Gengar |
| Haunter | Kadabra | Accepted if current Opal BSTs meet tolerance; player receives Gengar, NPC keeps Kadabra unevolved | Return the same Gengar, watch original Kadabra evolve into Alakazam |

## Persistence and safeguards

Store a stable trader ID, state (available / outstanding exchange), the exact NPC-held Pokémon record, and a persistent unique identity for the individual currently held by the player. Identity must survive evolution, PC storage, party movement, nicknaming and save/load; do not rely on species or nickname alone. Use an identity scheme compatible with the eventual ROM base and save format.

Resolve each transaction atomically with the normal trade/evolution pipeline; cancellations, resets and save/load must not duplicate or destroy Pokémon. Do not regenerate NPC Pokémon or reset held items, experience or other data on repeated cycles. Normal progression, party capacity and ownership safeguards still apply.

## World placement and balance

Place at least one accessible, low-BST ordinary trader before the earliest intended trade evolution opportunity. This gives players a predictable way to evolve their own Pokémon via trading, without needing another cartridge, a multiplayer connection, or a dedicated evolution item. Higher-value NPC offers retain their fair-trade requirements. Tune individual offers and progression gates independently rather than imposing artificial cooldowns or tradeback fees.

## Acceptance criteria

- Preferred species offers bypass BST, even when dramatically weaker than the NPC's Pokémon; alternative offers below threshold are rejected, while equal, higher and in-tolerance BST alternatives are accepted.
- Declining or being unable to fulfill the preferred request opens the alternative-offer flow without consuming or changing any Pokémon. A preferred match selected in either menu is accepted.
- Tradebacks succeed regardless of a changed BST when the correct individual is returned.
- NPC-side eligible evolutions are cancelled, with contextual dialogue and no item consumption; ineligible Pokémon do not trigger cancellation dialogue.
- Player-side trade evolutions work on initial receipt and tradeback, with full evolution animation and ordinary item consumption. Consumed items are not duplicated.
- Wrong individuals, cancellations and interrupted exchanges do not change ownership.
- Save/load, storage, evolution and renaming preserve tradeback eligibility.
- A completed tradeback restores the NPC to an available state for further trades without creating duplicate Pokémon.
