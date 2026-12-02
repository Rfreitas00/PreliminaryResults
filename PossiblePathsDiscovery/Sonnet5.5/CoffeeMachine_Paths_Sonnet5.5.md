# Coffee Machine - EFSM Path Analysis (GraphWalker)

## 1. Model Structure Analysis

**Model:** "Coffee machine" - 20 vertices, 33 edges, start vertex `v_NoCoffee` (idle state, also the terminal state).
**Internal variable:** `Attempt` (integer), initialised to `0` by the model-level action.
**Weights/generator:** `weight: 0.9` on `e_CoffeeDone` and the `weighted_random(edge_coverage(100))` generator are ignored; they do not affect which paths are valid.

### 1.1 Vertices
`v_FaultMessage` appears 5 times with different IDs; they are disambiguated below by context.

| Vertex | Role |
|---|---|
| v_NoCoffee | Idle / start / terminal |
| v_CupInPlace | Cup check after start (first retry loop) |
| v_FaultMessage[cup check] | Cup missing, guards on `Attempt` |
| v_CoffeeAvail? | Coffee availability check |
| v_FaultMessage[coffee] | Out of coffee |
| v_Sugar? | Sugar choice |
| v_SugarAvail? / v_AddSugar / v_NoSugar | Sugar available / added / out of sugar |
| v_FaultMessage[sugar] | Out of sugar |
| v_Milk? | Milk choice |
| v_MilkAvail? / v_AddMilk / v_NoMilk | Milk available / added / out of milk |
| v_FaultMessage[milk] | Out of milk |
| v_CupPlaced? | Cup check before brewing (second retry loop) |
| v_FaultMessage[cup placed] | Cup missing, guards on `Attempt` |
| v_Brewing / v_PourCup | Brewing and pouring |
| v_Cancelling | Cancel/refill recovery, returns to idle |

### 1.2 Flow
`v_NoCoffee` -> `v_CupInPlace` -> `v_CoffeeAvail?` -> `v_Sugar?` -> (`v_SugarAvail?` -> `v_AddSugar`) -> `v_Milk?` -> (`v_MilkAvail?` -> `v_AddMilk`) -> `v_CupPlaced?` -> `v_Brewing` -> `v_PourCup` -> `v_NoCoffee`. Every fault and cancel branch ends in `v_NoCoffee`, directly or via `v_Cancelling`. The model has no dead ends.

### 1.3 Actions and guards on `Attempt`
| Edge | Guard | Action |
|---|---|---|
| e_StartButtonPressed (NoCoffee -> CupInPlace) | - | `Attempt=0` |
| e_NoCup (CupInPlace -> FaultMessage[cup check]) | - | `Attempt++` |
| e_CheckCup (FaultMessage[cup check] -> CupInPlace) | `Attempt<=2` | - |
| e_TimeOut (FaultMessage[cup check] -> NoCoffee) | `Attempt>2` | - |
| e_No (Milk? -> CupPlaced?) | - | `Attempt=0` |
| e_NoCup (CupPlaced? -> FaultMessage[cup placed]) | - | `Attempt++` |
| e_CheckCup (FaultMessage[cup placed] -> CupPlaced?) | `Attempt<=1` | - |
| e_TimeOut (FaultMessage[cup placed] -> Cancelling) | `Attempt>1` | - |

### 1.4 EFSM observations that shape the path set
- **First retry loop (CupInPlace):** 0, 1 or 2 retries are possible before moving on; a third failed check (`Attempt=3`) forces a timeout to idle.
- **`Attempt` leaks into the second loop:** `e_Yes` on `v_Milk?` (milk wanted) does **not** reset `Attempt`, so `v_CupPlaced?` starts with the value left over from the first loop (0, 1 or 2). A start value of 0 allows one retry at `v_CupPlaced?`; start values 1 and 2 allow none (the first failed check times out). Only `e_No` on `v_Milk?` (no milk) resets `Attempt` to 0. This looks like a possible model defect worth reviewing.
- **Cycle handling:** the two retry loops are bounded by their guards and are fully expanded (as in the few-shot example). `e_Waiting` is a self-loop on idle and is traversed once. All other paths stop at the first return to `v_NoCoffee`.
- **Path count:** 58 valid paths.

### 1.5 Path count by outcome
| Outcome | Paths |
|---|---|
| User Cancels at Cup Check | 3 |
| Cup Not Detected - Timeout Back to Idle | 1 |
| User Cancels at Sugar Choice | 3 |
| Coffee Delivered and Cup Removed | 20 |
| Cup Not Placed Before Brewing - Timeout and Cancel | 12 |
| Out of Milk - Refill Needed and Cancel | 6 |
| User Cancels at Milk Choice | 6 |
| Out of Sugar - Refill Needed and Cancel | 3 |
| Out of Coffee - Refill Needed and Cancel | 3 |
| Idle Wait - Machine Stays in No Coffee State | 1 |

## 2. Numbered Paths

Format: `[Vertex] -> (edge) -> [Vertex]`. `Attempt trace` lists the value of `Attempt` after each action, starting from the initial value 0 (a repeated value means no change).

- Path 1 - "User Cancels at Cup Check":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0]*

- Path 2 - "User Cancels at Cup Check (1 cup-check retry at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1]*

- Path 3 - "User Cancels at Cup Check (2 cup-check retries at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2]*

- Path 4 - "Cup Not Detected - Timeout Back to Idle (3 cup-check retries at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_TimeOut) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 3, 3]*

- Path 5 - "User Cancels at Sugar Choice (2 cup-check retries at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2]*

- Path 6 - "Coffee Delivered and Cup Removed (2 cup-check retries at start, no sugar, with milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 7 - "Cup Not Placed Before Brewing - Timeout and Cancel (2 cup-check retries at start, no sugar, with milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]*

- Path 8 - "Out of Milk - Refill Needed and Cancel (2 cup-check retries at start, no sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 9 - "User Cancels at Milk Choice (2 cup-check retries at start, no sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2]*

- Path 10 - "Coffee Delivered and Cup Removed (2 cup-check retries at start, no sugar, no milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 0, 0, 0, 0]*

- Path 11 - "Coffee Delivered and Cup Removed (2 cup-check retries at start, no sugar, no milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 0, 1, 1, 1, 1, 1]*

- Path 12 - "Cup Not Placed Before Brewing - Timeout and Cancel (2 cup-check retries at start, no sugar, no milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 0, 1, 1, 2, 2, 2]*

- Path 13 - "Coffee Delivered and Cup Removed (2 cup-check retries at start, with sugar, with milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 14 - "Cup Not Placed Before Brewing - Timeout and Cancel (2 cup-check retries at start, with sugar, with milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]*

- Path 15 - "Out of Milk - Refill Needed and Cancel (2 cup-check retries at start, with sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 16 - "User Cancels at Milk Choice (2 cup-check retries at start, with sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 17 - "Coffee Delivered and Cup Removed (2 cup-check retries at start, with sugar, no milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0]*

- Path 18 - "Coffee Delivered and Cup Removed (2 cup-check retries at start, with sugar, no milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 0, 1, 1, 1, 1, 1]*

- Path 19 - "Cup Not Placed Before Brewing - Timeout and Cancel (2 cup-check retries at start, with sugar, no milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 0, 1, 1, 2, 2, 2]*

- Path 20 - "Out of Sugar - Refill Needed and Cancel (2 cup-check retries at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_No) -> v_NoSugar -> (e_EndOfSugar) -> v_FaultMessage[sugar] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 21 - "Out of Coffee - Refill Needed and Cancel (2 cup-check retries at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_EndofCoffee) -> v_FaultMessage[coffee] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2]*

- Path 22 - "User Cancels at Sugar Choice (1 cup-check retry at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1]*

- Path 23 - "Coffee Delivered and Cup Removed (1 cup-check retry at start, no sugar, with milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 24 - "Cup Not Placed Before Brewing - Timeout and Cancel (1 cup-check retry at start, no sugar, with milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2]*

- Path 25 - "Out of Milk - Refill Needed and Cancel (1 cup-check retry at start, no sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 26 - "User Cancels at Milk Choice (1 cup-check retry at start, no sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1]*

- Path 27 - "Coffee Delivered and Cup Removed (1 cup-check retry at start, no sugar, no milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0]*

- Path 28 - "Coffee Delivered and Cup Removed (1 cup-check retry at start, no sugar, no milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1]*

- Path 29 - "Cup Not Placed Before Brewing - Timeout and Cancel (1 cup-check retry at start, no sugar, no milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 2, 2, 2]*

- Path 30 - "Coffee Delivered and Cup Removed (1 cup-check retry at start, with sugar, with milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 31 - "Cup Not Placed Before Brewing - Timeout and Cancel (1 cup-check retry at start, with sugar, with milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2]*

- Path 32 - "Out of Milk - Refill Needed and Cancel (1 cup-check retry at start, with sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 33 - "User Cancels at Milk Choice (1 cup-check retry at start, with sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 34 - "Coffee Delivered and Cup Removed (1 cup-check retry at start, with sugar, no milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0]*

- Path 35 - "Coffee Delivered and Cup Removed (1 cup-check retry at start, with sugar, no milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1]*

- Path 36 - "Cup Not Placed Before Brewing - Timeout and Cancel (1 cup-check retry at start, with sugar, no milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 2, 2, 2]*

- Path 37 - "Out of Sugar - Refill Needed and Cancel (1 cup-check retry at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_No) -> v_NoSugar -> (e_EndOfSugar) -> v_FaultMessage[sugar] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 38 - "Out of Coffee - Refill Needed and Cancel (1 cup-check retry at start)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_NoCup) -> v_FaultMessage[cup check] -> (e_CheckCup) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_EndofCoffee) -> v_FaultMessage[coffee] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1]*

- Path 39 - "User Cancels at Sugar Choice":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0]*

- Path 40 - "Coffee Delivered and Cup Removed (no sugar, with milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 41 - "Coffee Delivered and Cup Removed (no sugar, with milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 42 - "Cup Not Placed Before Brewing - Timeout and Cancel (no sugar, with milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 43 - "Out of Milk - Refill Needed and Cancel (no sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 44 - "User Cancels at Milk Choice (no sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0]*

- Path 45 - "Coffee Delivered and Cup Removed (no sugar, no milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 46 - "Coffee Delivered and Cup Removed (no sugar, no milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 47 - "Cup Not Placed Before Brewing - Timeout and Cancel (no sugar, no milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_No) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 48 - "Coffee Delivered and Cup Removed (with sugar, with milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 49 - "Coffee Delivered and Cup Removed (with sugar, with milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 50 - "Cup Not Placed Before Brewing - Timeout and Cancel (with sugar, with milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_Yes) -> v_AddMilk -> (e_Continue) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 51 - "Out of Milk - Refill Needed and Cancel (with sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Yes) -> v_MilkAvail? -> (e_No) -> v_NoMilk -> (e_EndOfMilk) -> v_FaultMessage[milk] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 52 - "User Cancels at Milk Choice (with sugar)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0]*

- Path 53 - "Coffee Delivered and Cup Removed (with sugar, no milk)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 54 - "Coffee Delivered and Cup Removed (with sugar, no milk, 1 cup-placed retry)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_Yes) -> v_Brewing -> (e_CoffeeDone) -> v_PourCup -> (e_CupRemoved) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 55 - "Cup Not Placed Before Brewing - Timeout and Cancel (with sugar, no milk, 2 cup-placed retries)":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_Yes) -> v_AddSugar -> (e_Continue) -> v_Milk? -> (e_No) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_CheckCup) -> v_CupPlaced? -> (e_NoCup) -> v_FaultMessage[cup placed] -> (e_TimeOut) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 56 - "Out of Sugar - Refill Needed and Cancel":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_Yes) -> v_Sugar? -> (e_Yes) -> v_SugarAvail? -> (e_No) -> v_NoSugar -> (e_EndOfSugar) -> v_FaultMessage[sugar] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 57 - "Out of Coffee - Refill Needed and Cancel":
  v_NoCoffee -> (e_StartButtonPressed) -> v_CupInPlace -> (e_Continue) -> v_CoffeeAvail? -> (e_EndofCoffee) -> v_FaultMessage[coffee] -> (e_NeedsRefill) -> v_Cancelling -> (e_Cancel) -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0]*

- Path 58 - "Idle Wait - Machine Stays in No Coffee State":
  v_NoCoffee -> (e_Waiting) -> v_NoCoffee
  *Attempt trace: [0, 0]*

