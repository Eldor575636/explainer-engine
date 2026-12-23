# Mascot library (reusable across episodes)

Generated 2026-11-14 on Higgsfield (nano_banana_pro, 2k) with mascot_v2 + mascot_v3a_0 as references; prompts in prompts.json, originals in raw/.
Copy the files an episode needs into its layers/ folder (the engine loads layers/<name>.jpg).

Poses (3:4, full body on flat cream, used as cut-outs): beat event `M(at, "p_name")` (named pose, waist-up framing like the numbered poses).
| name | what he does | fits |
|---|---|---|
| p_basket | shopping basket, surprised | prices, groceries, inflation |
| p_banknotes | fans a stack of banknotes, pleased | money, salary, cash |
| p_empty_wallet | empty wallet upside down, coin falling | losing money, poverty, prices |
| p_calculator | calculator, pencil behind ear | maths, budgets, real value |
| p_receipt | very long receipt, shocked | bills, price rises |
| p_gold | gold bar, admiring | gold, savings, reserves |
| p_piggy | hugs a piggy bank, worried | savings, deposits |
| p_pointer | pointer stick, teacher | "3 reasons", explaining lists |
| p_book | reads an old history book | history, background |
| p_globe | small globe (globe is coloured: off palette, use sparingly) | world, countries |
| p_scale | balance scale, weighing | debates, pros and cons |
| p_newspaper | reads a newspaper, shocked | news, expectations, headlines |

Scenes (16:9, mascot in the left third, right half calm for tags): use as `bg` of a scene beat; keep tags on the right (default column).
| name | where | fits |
|---|---|---|
| s_bazaar | Tashkent bazaar stall, looks at a price tag | prices, everyday life |
| s_kitchen | kitchen table with receipts, calculator, piyola | family budget, questions |
| s_bank | bank counter with a teller, piggy bank | deposits, loans, banks |
| s_exchange | exchange office rate board, banknotes | currency, exchange rate, dollar |
| s_library | library, open book | history, research, "who am I" |
| s_office | flipchart with a rising chart | explaining data, growth |
| s_vault | bank vault with gold bars | gold, reserves, central banks |
| s_street | Tashkent street with shopping bags, tired | cost of living |

Add new ones the same way (same prompt prefix, both references) when an episode needs a situation that isn't here, and list them in this table.

Thumbnail poses (3:4, full body, made per episode for the A/B/C thumbnails; use as thumbnail `hero` with part 0, nparts 1):
| name | what he does | fits |
|---|---|---|
| t_gold_hug | hugs a gold bar, sly side glance | gold, hoarding, "who is buying" |
| t_gold_tower | balances a wobbling tower of gold bars, alarmed | too much in one asset, risk |
| t_gold_magnifier | magnifying glass on a tiny gold nugget, amazed | rarity, "how much is there", surprising facts |
| t_remit_gold_cash | small gold bar in one hand, much bigger dollar stack in the other, amazed | comparisons, "X times more than", remittances vs exports |
| t_remit_worried | worried at a glowing phone, hand on cheek, notes slipping from pocket | risk, "what if it stops", dependence |
| t_remit_planes | catches banknote paper planes flying in, joyful | money arriving from abroad, transfers, inflows |
| t_bank_laptop | holds a laptop, banknotes swirl up out of it, amazed, finger raised | money created digitally, "a loan = new money" |
| t_bank_crack | alarmed, holds up a small bank building that is cracking | bank runs, bank failure, "what if the bank closes" |
| t_bank_pen | confident smile, holds up a fountain pen, banknotes swirl around him | money created with a signature, lending, contracts |
| t_debt_chain | worried, drags a red iron ball chained to his ankle | debt as a burden, "who pays the debt" |
| t_debt_globe | clever smile, studies a small globe with a magnifying glass | world comparisons, "which country...?" |
| t_debt_receipt | shocked, holds an endless receipt piling on the floor | huge bills, debt totals, interest costs |
| t_btc_coin | delighted, eyes closed, hugs a big golden digital coin (no symbol) | bitcoin/crypto hype, "digital gold" |
| t_btc_pizza | shocked and sweating, holds two pizza boxes | the 10,000-bitcoin pizza, missed fortunes |
| t_btc_bubble | alarmed, points at a cracked soap bubble with a coin inside | bubbles, crashes, "future money or bubble?" |
