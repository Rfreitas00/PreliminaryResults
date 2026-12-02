# CoffeeMachine EFSM: All Possible Execution Paths

Source: GraphWalker model "Coffee machine" (12bd2aa0-a001-11ea-bdbe-75843b6fed4c)
Start vertex: v_NoCoffee (45a6c430-a001-11ea-bdbe-75843b6fed4c)
Size: 20 vertices, 33 edges, 58 complete paths. Every edge appears in at least one path.

---

## 1. Structure Analysis

- **Entry:** v_NoCoffee -> e_StartButtonPressed (action `Attempt=0`) -> v_CupInPlace.
- **Cup stage:** from v_CupInPlace the machine can cancel, loop through v_FaultMessage[Cup] (e_NoCup increments `Attempt`, e_CheckCup retries while `Attempt<=2`, e_TimeOut returns to idle when `Attempt>2`), or continue to v_CoffeeAvail?.
- **Ingredient stages:** v_CoffeeAvail? -> v_Sugar? -> v_Milk? (sugar and milk each have an available branch and an out-of-stock branch).
- **Cup-check stage:** v_CupPlaced? is reached either from v_Milk? (No, which resets `Attempt=0`) or from v_AddMilk (Continue, which does not reset). It can loop once through v_FaultMessage[Cup2] (guard `Attempt<=1`).
- **Brewing:** v_CupPlaced? -> v_Brewing -> v_PourCup -> v_NoCoffee.
- **Fault convergence:** the out-of-stock branches (Coffee, Sugar, Milk) and the cup timeout all converge on v_Cancelling, which returns to v_NoCoffee.
- **Cycles:** there are no unbounded cycles. The only loops are two guard-bounded retry loops (cup stage and cup-check stage) and the idle self-loop e_Waiting on v_NoCoffee.

## 2. Interpretation Rules Used

1. **Attempt variable (EFSM state):** a single shared counter, initialised to 0 by e_StartButtonPressed.
   - Incremented by e_NoCup from v_CupInPlace (E11) and from v_CupPlaced? (E23).
   - Reset to 0 only by e_No from v_Milk? to v_CupPlaced? (E21).
   - The path v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? (E17, E25) does **not** reset it. The retry budget at the cup-check stage therefore depends on what the cup stage consumed earlier. This is why the milk-added branch appears with different cup-check behaviour depending on the prefix.
2. **Cycle bounds:** the rule "do not repeat the same cycle more than 1 time" is read as "at most one repetition beyond the first traversal".
   - Cup-stage loop (v_CupInPlace <-> v_FaultMessage[Cup]): at most 2 traversals. The guard then forces the third attempt to time out.
   - Cup-check loop (v_CupPlaced? <-> v_FaultMessage[Cup2]): at most 1 traversal. The guard `Attempt<=1` makes a second one impossible anyway.
3. **Weights:** `"weight": "0.9"` on e_CoffeeDone is ignored, because it only affects the random generator and not which paths exist.
4. **Duplicate names:** many vertex and edge names repeat (five vertices are named v_FaultMessage, and e_Cancel, e_Yes, e_No each appear several times). Vertices are therefore labelled by stage (see Section 4). Each edge is identified in the path by the vertex it leaves.
5. **Guards are evaluated at traversal time** against the value of `Attempt` at that point in the path.

## 3. Notation

- `->` separates vertices and edges. Edge labels are in parentheses, e.g. `(e_Cancel)`.
- Fault vertices are labelled by stage:
  - `v_FaultMessage[Cup]`: id 8a2e7d20 (after e_NoCup from v_CupInPlace)
  - `v_FaultMessage[Cup2]`: id e4862620 (after e_NoCup from v_CupPlaced?)
  - `v_FaultMessage[Sugar]`: id 452e10b0 (after e_EndOfSugar)
  - `v_FaultMessage[Milk]`: id 56021440 (after e_EndOfMilk)
  - `v_FaultMessage[Coffee]`: id 59e9a750 (after e_EndofCoffee)

## 4. Vertex Reference

| Label | Vertex name | Vertex ID |
|---|---|---|
| v_NoCoffee | v_NoCoffee | 45a6c430-a001-11ea-bdbe-75843b6fed4c |
| v_CupInPlace | v_CupInPlace | 46fb57b0-a001-11ea-bdbe-75843b6fed4c |
| v_Sugar? | v_Sugar? | 469ae830-a001-11ea-bdbe-75843b6fed4c |
| v_Milk? | v_Milk? | f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c |
| v_Brewing | v_Brewing | fdf09640-a0bc-11ea-bdbe-75843b6fed4c |
| v_PourCup | v_PourCup | 03f173c0-a0bd-11ea-bdbe-75843b6fed4c |
| v_SugarAvail? | v_SugarAvail? | 7fb171e0-a0bd-11ea-bdbe-75843b6fed4c |
| v_MilkAvail? | v_MilkAvail? | b06825e0-a0bd-11ea-bdbe-75843b6fed4c |
| v_FaultMessage[Cup] | v_FaultMessage | 8a2e7d20-a0c7-11ea-b88b-899e0519643a |
| v_AddSugar | v_AddSugar | 4a554c80-a0cf-11ea-b88b-899e0519643a |
| v_NoSugar | v_NoSugar | 76fc44a0-a0cf-11ea-b88b-899e0519643a |
| v_AddMilk | v_AddMilk | 9f1eed20-a0cf-11ea-b88b-899e0519643a |
| v_NoMilk | v_NoMilk | a421e2a0-a0cf-11ea-b88b-899e0519643a |
| v_CupPlaced? | v_CupPlaced? | e461cab0-a0cf-11ea-b88b-899e0519643a |
| v_FaultMessage[Sugar] | v_FaultMessage | 452e10b0-a0d0-11ea-b88b-899e0519643a |
| v_FaultMessage[Milk] | v_FaultMessage | 56021440-a0d0-11ea-b88b-899e0519643a |
| v_Cancelling | v_Cancelling | 67cb4d40-a0d0-11ea-b88b-899e0519643a |
| v_FaultMessage[Cup2] | v_FaultMessage | e4862620-a0d0-11ea-b88b-899e0519643a |
| v_CoffeeAvail? | v_CoffeeAvail? | 1d2837a0-a0d3-11ea-b88b-899e0519643a |
| v_FaultMessage[Coffee] | v_FaultMessage | 59e9a750-a0d3-11ea-b88b-899e0519643a |

## 5. Edge Reference

| Edge name | Source -> Target | Guard / Action |
|---|---|---|
| e_StartButtonPressed | v_NoCoffee -> v_CupInPlace | action `Attempt=0;` |
| e_Waiting | v_NoCoffee -> v_NoCoffee | none |
| e_Cancel (CIP) | v_CupInPlace -> v_NoCoffee | none |
| e_Cancel (Sugar?) | v_Sugar? -> v_NoCoffee | none |
| e_Cancel (Milk?) | v_Milk? -> v_NoCoffee | none |
| e_Cancel (Cancelling) | v_Cancelling -> v_NoCoffee | none |
| e_CoffeeDone | v_Brewing -> v_PourCup | weight 0.9 (ignored) |
| e_CupRemoved | v_PourCup -> v_NoCoffee | none |
| e_No (Sugar?) | v_Sugar? -> v_Milk? | none |
| e_Yes (Sugar?) | v_Sugar? -> v_SugarAvail? | none |
| e_Yes (Milk?) | v_Milk? -> v_MilkAvail? | none |
| e_NoCup (CIP) | v_CupInPlace -> v_FaultMessage[Cup] | action `Attempt++;` |
| e_CheckCup (Cup) | v_FaultMessage[Cup] -> v_CupInPlace | guard `Attempt<=2` |
| e_TimeOut (Cup) | v_FaultMessage[Cup] -> v_NoCoffee | guard `Attempt>2` |
| e_Continue (AddSugar) | v_AddSugar -> v_Milk? | none |
| e_Yes (SugarAvail?) | v_SugarAvail? -> v_AddSugar | none |
| e_No (SugarAvail?) | v_SugarAvail? -> v_NoSugar | none |
| e_Yes (MilkAvail?) | v_MilkAvail? -> v_AddMilk | none |
| e_No (MilkAvail?) | v_MilkAvail? -> v_NoMilk | none |
| e_EndOfSugar | v_NoSugar -> v_FaultMessage[Sugar] | none |
| e_EndOfMilk | v_NoMilk -> v_FaultMessage[Milk] | none |
| e_No (Milk?) | v_Milk? -> v_CupPlaced? | action `Attempt=0;` |
| e_Yes (CupPlaced?) | v_CupPlaced? -> v_Brewing | none |
| e_NoCup (CupPlaced?) | v_CupPlaced? -> v_FaultMessage[Cup2] | action `Attempt++;` |
| e_CheckCup (Cup2) | v_FaultMessage[Cup2] -> v_CupPlaced? | guard `Attempt<=1` |
| e_Continue (AddMilk) | v_AddMilk -> v_CupPlaced? | none |
| e_TimeOut (Cup2) | v_FaultMessage[Cup2] -> v_Cancelling | guard `Attempt>1` |
| e_NeedsRefill (Milk) | v_FaultMessage[Milk] -> v_Cancelling | none |
| e_NeedsRefill (Sugar) | v_FaultMessage[Sugar] -> v_Cancelling | none |
| e_Yes (CoffeeAvail?) | v_CoffeeAvail? -> v_Sugar? | none |
| e_Continue (CIP) | v_CupInPlace -> v_CoffeeAvail? | none |
| e_EndofCoffee | v_CoffeeAvail? -> v_FaultMessage[Coffee] | none |
| e_NeedsRefill (Coffee) | v_FaultMessage[Coffee] -> v_Cancelling | none |

---

## 6. Path Listing

Total: **58 paths** (1 idle + 4 cup-stage exits + 53 paths through coffee availability).

The attempt counter value on entering each group is stated in its heading.

### Idle

Path 1 - "Idle Wait at Start":

v_NoCoffee -> (e_Waiting) -> v_NoCoffee

### Cup Stage Exits Without Coffee (Paths 2-5)

Path 2 - "Start Then Cancel Immediately":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Cancel) -> v_NoCoffee

Path 3 - "Cup Missing Once, Retry, Then Cancel":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Cancel) -> v_NoCoffee

Path 4 - "Cup Missing Twice, Retry, Then Cancel":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Cancel) -> v_NoCoffee

Path 5 - "Cup Missing Three Times, Timeout":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_TimeOut) -> v_NoCoffee

---

### Group A: Cup Accepted First Pass (Attempt=0 at v_CoffeeAvail?), Paths 6-24

Prefix PA0 = v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail?

Path 6 - "Out of Coffee Beans, Refill Then Cancel":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_EndofCoffee) -> v_FaultMessage[Coffee] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 7 - "Sugar Question Cancelled":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Cancel) -> v_NoCoffee

Path 8 - "No Sugar Available, Refill Then Cancel":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_No) -> v_NoSugar -> (e_EndOfSugar) -> v_FaultMessage[Sugar] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 9 - "Sugar Declined, Cancel at Milk Question":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Cancel) -> v_NoCoffee

Path 10 - "Sugar Declined, No Milk, Coffee Brewed First Try":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 11 - "Sugar Declined, No Milk, Cup Retry Then Coffee":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 12 - "Sugar Declined, No Milk, Cup Retry Timeout":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 13 - "Sugar Declined, Milk Out, Refill Then Cancel":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[Milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 14 - "Sugar Declined, Milk Added, Coffee Brewed First Try":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 15 - "Sugar Declined, Milk Added, Cup Retry Then Coffee":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 16 - "Sugar Declined, Milk Added, Cup Retry Timeout":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 17 - "Sugar Added, Cancel at Milk Question":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Cancel) -> v_NoCoffee

Path 18 - "Sugar Added, No Milk, Coffee Brewed First Try":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 19 - "Sugar Added, No Milk, Cup Retry Then Coffee":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 20 - "Sugar Added, No Milk, Cup Retry Timeout":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 21 - "Sugar Added, Milk Out, Refill Then Cancel":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[Milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 22 - "Sugar Added, Milk Added, Coffee Brewed First Try":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 23 - "Sugar Added, Milk Added, Cup Retry Then Coffee":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 24 - "Sugar Added, Milk Added, Cup Retry Timeout":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

---

### Group B: One Cup Retry Before Coffee (Attempt=1 at v_CoffeeAvail?), Paths 25-41

Prefix PA1 = v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail?

Note: on the Milk-Added branch the attempt counter is not reset, so the cup-check stage starts at Attempt=1 and allows no retry (guard `Attempt<=1` fails after the increment). Only the Milk-No branch resets it.

Path 25 - "Out of Coffee Beans, Refill Then Cancel (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_EndofCoffee) -> v_FaultMessage[Coffee] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 26 - "Sugar Question Cancelled (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Cancel) -> v_NoCoffee

Path 27 - "No Sugar Available, Refill Then Cancel (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_No) -> v_NoSugar -> (e_EndOfSugar) -> v_FaultMessage[Sugar] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 28 - "Sugar Declined, Cancel at Milk Question (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Cancel) -> v_NoCoffee

Path 29 - "Sugar Declined, No Milk, Coffee Brewed First Try (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 30 - "Sugar Declined, No Milk, Cup Retry Then Coffee (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 31 - "Sugar Declined, No Milk, Cup Retry Timeout (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 32 - "Sugar Declined, Milk Out, Refill Then Cancel (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[Milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 33 - "Sugar Declined, Milk Added, Coffee Brewed First Try (counter kept at 1)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 34 - "Sugar Declined, Milk Added, Cup Timeout Without Retry (counter kept at 1)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 35 - "Sugar Added, Cancel at Milk Question (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Cancel) -> v_NoCoffee

Path 36 - "Sugar Added, No Milk, Coffee Brewed First Try (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 37 - "Sugar Added, No Milk, Cup Retry Then Coffee (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 38 - "Sugar Added, No Milk, Cup Retry Timeout (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 39 - "Sugar Added, Milk Out, Refill Then Cancel (after one cup retry)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[Milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 40 - "Sugar Added, Milk Added, Coffee Brewed First Try (counter kept at 1)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 41 - "Sugar Added, Milk Added, Cup Timeout Without Retry (counter kept at 1)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

---

### Group C: Two Cup Retries Before Coffee (Attempt=2 at v_CoffeeAvail?), Paths 42-58

Prefix PA2 = v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail?

Same structure as Group B. Milk-Added branches keep Attempt=2 and the cup-check stage times out immediately on its first missing cup.

Path 42 - "Out of Coffee Beans, Refill Then Cancel (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_EndofCoffee) -> v_FaultMessage[Coffee] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 43 - "Sugar Question Cancelled (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Cancel) -> v_NoCoffee

Path 44 - "No Sugar Available, Refill Then Cancel (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_No) -> v_NoSugar -> (e_EndOfSugar) -> v_FaultMessage[Sugar] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 45 - "Sugar Declined, Cancel at Milk Question (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Cancel) -> v_NoCoffee

Path 46 - "Sugar Declined, No Milk, Coffee Brewed First Try (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 47 - "Sugar Declined, No Milk, Cup Retry Then Coffee (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 48 - "Sugar Declined, No Milk, Cup Retry Timeout (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 49 - "Sugar Declined, Milk Out, Refill Then Cancel (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[Milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 50 - "Sugar Declined, Milk Added, Coffee Brewed First Try (counter kept at 2)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 51 - "Sugar Declined, Milk Added, Cup Timeout Without Retry (counter kept at 2)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 52 - "Sugar Added, Cancel at Milk Question (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Cancel) -> v_NoCoffee

Path 53 - "Sugar Added, No Milk, Coffee Brewed First Try (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 54 - "Sugar Added, No Milk, Cup Retry Then Coffee (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 55 - "Sugar Added, No Milk, Cup Retry Timeout (cup counter reset)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 56 - "Sugar Added, Milk Out, Refill Then Cancel (after two cup retries)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[Milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

Path 57 - "Sugar Added, Milk Added, Coffee Brewed First Try (counter kept at 2)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee

Path 58 - "Sugar Added, Milk Added, Cup Timeout Without Retry (counter kept at 2)":

v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[Cup] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[Cup2] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee

---

## 7. Coverage Check

- All 33 edges are traversed by at least one path.
- Paths 9-16 and 17-24 (Group A) show how the Milk-No branch resets `Attempt` and so allows one cup retry at the cup-check stage, while the Milk-Added branch does not reset it.
- Paths 34, 41 and 51, 58 show the Milk-Added branch when the cup counter was already non-zero: the first missing cup at the cup-check stage times out directly.
