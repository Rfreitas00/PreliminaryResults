# Coffee Machine — Valid Execution Paths

## 1. Structural analysis

The initial vertex is `v_NoCoffee` `startElementId = 45a6c430-a001-11ea-bdbe-75843b6fed4c`. Each numbered complete scenario below begins there and, except for the idle self-loop, ends when it returns to `v_NoCoffee`. The return to `v_NoCoffee` is treated as the end of one utilization, not the start of another.

The model has these principal branches:

1. **Start and cup detection:** `v_NoCoffee` → `v_CupInPlace`. `e_StartButtonPressed` sets `Attempt=0`. A missing cup increments `Attempt`; the startup `e_CheckCup` edge is valid while `Attempt<=2`, and `e_TimeOut` is valid only when `Attempt>2`.
2. **Coffee availability:** `v_CupInPlace` → `v_CoffeeAvail?`. `e_Yes` continues to the sugar decision; `e_EndofCoffee` enters a refill-fault route and returns to idle.
3. **Sugar choice:** `v_Sugar?` permits cancellation, declining sugar which moves directly to the milk decision, or requesting sugar. If requested, `v_SugarAvail?` either adds sugar or reaches a sugar-refill fault.
4. **Milk choice:** `v_Milk?` permits cancellation, declining milk moving to `v_CupPlaced?`, or requesting milk. `v_MilkAvail?` either adds milk or reaches a milk-refill fault.
5. **Final cup and delivery:** `v_CupPlaced?` either proceeds to `v_Brewing` and `v_PourCup`, or increments `Attempt` and enters the final cup-check fault. On this check, `e_CheckCup` requires `Attempt<=1`; `e_TimeOut` requires `Attempt>1`.

### EFSM state handling

- The model-level action and `e_StartButtonPressed` initialize `Attempt` to `0`; the start-edge assignment is used for each new utilization.
- `e_NoCup` increments `Attempt` before the following guard is evaluated. Empty action entries such as `actions: [""]` have no effect.
- Edges without guards are treated as enabled when their source vertex is reached. `weight: "0.9"` on `e_CoffeeDone` affects generation preference, not validity.
- There are five distinct vertices named `v_FaultMessage`. In the paths, they are disambiguated by their function and the first eight characters of their IDs.
- The table includes 37 terminal paths under the requested limit of at most one traversal of each retry cycle. Decision alternatives are kept as separate paths even when they later share a suffix.

### Important constraint conflict: startup timeout

The startup guard `Attempt>2` can only become true after three `e_NoCup` actions. With `Attempt` initialized to zero, reaching that guard requires traversing the startup retry cycle twice the first two `e_CheckCup` edges return to `v_CupInPlace`. That is incompatible with the instruction not to repeat the same cycle more than once. Therefore, the startup-timeout sequence is **not included in the 37 paths below**. A guard-valid sequence is recorded in the final section as an excluded case so that this limitation is explicit rather than silently omitting model behavior.

The startup retry can still be traversed once and then exit via `e_Continue` or `e_Cancel`. At the final cup check, one retry is sufficient: after the first return to `v_CupPlaced?`, a second missing-cup detection makes `Attempt=2`, enabling `e_TimeOut`.

## 2. Numbered execution paths

### Path 1 - "Remain idle while waiting for a new utilization"

v_NoCoffee -> e_Waiting -> v_NoCoffee

### Path 2 - "Cancel at the initial cup check"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Cancel -> v_NoCoffee

### Path 3 - "Cancel at the initial cup check after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee

### Path 4 - "Coffee unavailable; report refill fault and return to idle"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 5 - "Cancel when asked whether to add sugar"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

### Path 6 - "Decline sugar, then cancel at the milk choice"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

### Path 7 - "Sugar requested but sugar supply is empty; request refill"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 8 - "Sugar added successfully, then cancel at the milk choice"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

### Path 9 - "Decline sugar, request milk, but milk supply is empty"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 10 - "Add sugar, request milk, but milk supply is empty"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 11 - "No sugar and no milk: cup in place, brew and serve"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 12 - "No sugar and no milk: cup initially missing at final check, retry succeeds"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 13 - "No sugar and no milk: repeated final cup absence triggers timeout"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 14 - "Sugar added and no milk: cup in place, brew and serve"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 15 - "Sugar added and no milk: cup initially missing at final check, retry succeeds"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 16 - "Sugar added and no milk: repeated final cup absence triggers timeout"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 17 - "No sugar and milk added: cup in place, brew and serve"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 18 - "No sugar and milk added: cup initially missing at final check, retry succeeds"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 19 - "No sugar and milk added: repeated final cup absence triggers timeout"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 20 - "Sugar and milk both added: cup in place, brew and serve"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 21 - "Sugar and milk both added: cup initially missing at final check, retry succeeds"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 22 - "Sugar and milk both added: repeated final cup absence triggers timeout"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 23 - "Coffee unavailable; report refill fault and return to idle after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 24 - "Cancel when asked whether to add sugar after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

### Path 25 - "Decline sugar, then cancel at the milk choice after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

### Path 26 - "Sugar requested but sugar supply is empty; request refill after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 27 - "Sugar added successfully, then cancel at the milk choice after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

### Path 28 - "Decline sugar, request milk, but milk supply is empty after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 29 - "Add sugar, request milk, but milk supply is empty after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 30 - "No sugar and no milk: cup in place, brew and serve after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 31 - "No sugar and no milk: final cup absent; timeout using carried Attempt count after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 32 - "Sugar added and no milk: cup in place, brew and serve after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 33 - "Sugar added and no milk: final cup absent; timeout using carried Attempt count after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 34 - "No sugar and milk added: cup in place, brew and serve after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 35 - "No sugar and milk added: final cup absent; timeout using carried Attempt count after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

### Path 36 - "Sugar and milk both added: cup in place, brew and serve after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

### Path 37 - "Sugar and milk both added: final cup absent; timeout using carried Attempt count after one startup missing-cup retry"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## 3. Guard-valid startup-timeout path excluded by the one-cycle cap

**Not counted among the 37 allowed paths:** the following sequence respects every action and guard but traverses the startup retry cycle twice, so it violates the requested cycle limit.

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_NoCoffee

Counter trace: `Attempt=0` after start; then `1` after the first `e_NoCup`; `e_CheckCup` is true; then `2` after the second `e_NoCup`; `e_CheckCup` is still true; then `3` after the third `e_NoCup`, making `e_TimeOut [Attempt>2]` true.

## 4. Coverage notes

- Functional end states covered: successful brew/serve, user cancellation at each available cancellation point, coffee/sugar/milk refill fault routes, and final cup-placement timeout.
- Guard outcomes covered in the counted paths: startup `Attempt<=2` on the single allowed retry; final cup `Attempt<=1` on the one permitted retry; final cup `Attempt>1` on timeout.
- Startup `Attempt>2` is intentionally outside the counted set solely because of the user-specified maximum of one traversal of that cycle; see the excluded sequence above.
- `e_Waiting` is listed once as an idle self-loop. It is not prepended to every use-case, since that would produce redundant variants of each scenario and the loop can otherwise be repeated indefinitely.
