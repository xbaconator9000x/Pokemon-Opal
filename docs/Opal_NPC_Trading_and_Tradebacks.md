# Pokémon Opal — NPC Trading and Tradebacks

Status: Gameplay design record (implementation pending)
Region: Gondara

## Design intent

Make NPC trades flexible, reversible and useful for single-player trade evolutions without removing the actual trading mechanic. Ordinary trading NPCs should feel like people willing to negotiate a fair exchange, not one-time vending machines.

## Initial trade

- Each participating NPC offers a specific individual Pokémon. The player may select an eligible Pokémon rather than being restricted to one requested species.
- Compare the offered and requested species/form's current base stat total (BST), using Opal's own species data, before either Pokémon evolves.
- Accept equal or higher BST, and allow a configurable tolerance below the NPC's offered BST. Proposed starting tolerance: 10% (minimum accepted BST = ceiling(0.90 × offered BST)); playtest before locking this value.
- Example: an NPC offering Alakazam should refuse a Pidgey but accept a Gengar. A low-BST trader offering Spearow should accept a Kadabra or Graveler.
- Level, IVs, EVs and held items do not contribute to BST. Check separate progression restrictions for special offers; eggs and plot-protected Pokémon are not ordinary trade candidates. Ensure obtainable early-game offers cannot undermine progression.
- Preview the exact Pokémon and ask for confirmation before the exchange. A rejected or cancelled selection consumes nothing.

Example dialogue:
> I've got a Spearow! Got anything you'd like to trade for it?
>
> Hmm, I was hoping for something a bit stronger. Got another Pokémon?

## Tradebacks

- After a completed trade, the same NPC retains the exact Pokémon the player traded away, including any evolution caused by that trade.
- When spoken to again, the NPC offers to reverse the exchange. There is no time limit. Declining leaves the tradeback available.
- BST and initial offer eligibility checks are bypassed on a tradeback, provided the player returns the exact individual Pokémon originally received from that NPC.
- Returning an evolved, renamed, trained or otherwise legitimately modified version of that original Pokémon is valid. A different Pokémon of the same species is not valid.
- The NPC returns the player's original individual, not a regenerated copy, preserving its original trainer, personality, shininess, IVs, EVs, nature, nickname, moves and other persistent data, subject to normal evolution and trade effects.
- Both directions trigger ordinary trade evolution checks, including held-item requirements and any normal item consumption. A tradeback does not undo evolution or restore consumed items.
- Once the exchange is reversed, the NPC may offer their now-returned Pokémon again for a new eligible trade. It is the actual returned individual, not a freshly generated duplicate.
- Only one outstanding exchange per trader. A new initial exchange cannot overwrite the NPC's held Pokémon before its tradeback is resolved.
- If the player releases or trades away the NPC's original Pokémon, a tradeback cannot proceed unless that exact individual is recovered. The NPC explains why; no substitute or free replacement is generated.

Example dialogue:
> Aww, didn't like my Spearow? Okay, do you want to trade back?

Use the original offered species name in this flavour line or adapt it to the individual's current name/species.

## Examples

| NPC offer | Player offer | Initial exchange | Tradeback |
|---|---|---|---|
| Spearow | Kadabra | Accepted; Kadabra evolves into Alakazam | Return Spearow, receive original Alakazam |
| Spearow | Graveler | Accepted; Graveler evolves into Golem | Return Spearow, receive original Golem |
| Spearow | Scyther holding Metal Coat | Accepted; Scyther evolves into Scizor and consumes Metal Coat | Return Spearow, receive original Scizor |
| Alakazam | Pidgey | Refused due to BST | Not applicable |
| Alakazam | Gengar | Accepted (comparable BST) | Return Alakazam, receive original Gengar |
| Haunter | Kadabra | Accepted if current Opal BSTs meet tolerance; both evolve | Return the same Gengar, receive original Alakazam |

## Persistence and safeguards

Store a stable trader ID, state (available / outstanding exchange), the exact NPC-held Pokémon record, and a persistent unique identity for the individual currently held by the player. Identity must survive evolution, PC storage, party movement, nicknaming and save/load; do not rely on species or nickname alone. Use an identity scheme compatible with the eventual ROM base and save format.

Resolve each transaction atomically with the normal trade/evolution pipeline; cancellations, resets and save/load must not duplicate or destroy Pokémon. Do not regenerate NPC Pokémon or reset held items, experience or other data on repeated cycles. Normal progression, party capacity and ownership safeguards still apply.

## World placement and balance

Place at least one accessible, low-BST ordinary trader before the earliest intended trade evolution opportunity. This gives players a predictable way to evolve their own Pokémon via trading, without needing another cartridge, a multiplayer connection, or a dedicated evolution item. Higher-value NPC offers retain their fair-trade requirements. Tune individual offers and progression gates independently rather than imposing artificial cooldowns or tradeback fees.

## Acceptance criteria

- Lower-than-threshold initial offers are rejected, while equal, higher and in-tolerance BST offers are accepted.
- Tradebacks succeed regardless of a changed BST when the correct individual is returned.
- Trade evolutions work in both directions, including items; consumed items are not duplicated.
- Wrong individuals, cancellations and interrupted exchanges do not change ownership.
- Save/load, storage, evolution and renaming preserve tradeback eligibility.
- A completed tradeback restores the NPC to an available state for further trades without creating duplicate Pokémon.
