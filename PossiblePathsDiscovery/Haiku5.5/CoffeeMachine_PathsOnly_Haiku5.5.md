## 6. Path Listing

Total: **58 paths** 1 idle + 4 cup-stage exits + 53 paths through coffee availability.

The attempt counter value on entering each group is stated in its heading.

### Idle

Path 1 - "Idle Wait at Start":

v_NoCoffee -> e_Waiting -> v_NoCoffee

### Cup Stage Exits Without Coffee Paths 2-5

Path 2 - "Start Then Cancel Immediately":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Cancel -> v_NoCoffee

Path 3 - "Cup Missing Once, Retry, Then Cancel":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee

Path 4 - "Cup Missing Twice, Retry, Then Cancel":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee

Path 5 - "Cup Missing Three Times, Timeout":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_NoCoffee

---

### Group A: Cup Accepted First Pass Attempt=0 at v_CoffeeAvail?, Paths 6-24

Prefix PA0 = v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail?

Path 6 - "Out of Coffee Beans, Refill Then Cancel":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 7 - "Sugar Question Cancelled":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

Path 8 - "No Sugar Available, Refill Then Cancel":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 9 - "Sugar Declined, Cancel at Milk Question":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

Path 10 - "Sugar Declined, No Milk, Coffee Brewed First Try":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 11 - "Sugar Declined, No Milk, Cup Retry Then Coffee":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 12 - "Sugar Declined, No Milk, Cup Retry Timeout":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 13 - "Sugar Declined, Milk Out, Refill Then Cancel":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 14 - "Sugar Declined, Milk Added, Coffee Brewed First Try":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 15 - "Sugar Declined, Milk Added, Cup Retry Then Coffee":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 16 - "Sugar Declined, Milk Added, Cup Retry Timeout":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 17 - "Sugar Added, Cancel at Milk Question":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

Path 18 - "Sugar Added, No Milk, Coffee Brewed First Try":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 19 - "Sugar Added, No Milk, Cup Retry Then Coffee":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 20 - "Sugar Added, No Milk, Cup Retry Timeout":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 21 - "Sugar Added, Milk Out, Refill Then Cancel":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 22 - "Sugar Added, Milk Added, Coffee Brewed First Try":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 23 - "Sugar Added, Milk Added, Cup Retry Then Coffee":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 24 - "Sugar Added, Milk Added, Cup Retry Timeout":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

---

### Group B: One Cup Retry Before Coffee Attempt=1 at v_CoffeeAvail?, Paths 25-41

Prefix PA1 = v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail?

Note: on the Milk-Added branch the attempt counter is not reset, so the cup-check stage starts at Attempt=1 and allows no retry guard `Attempt<=1` fails after the increment. Only the Milk-No branch resets it.

Path 25 - "Out of Coffee Beans, Refill Then Cancel after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 26 - "Sugar Question Cancelled after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

Path 27 - "No Sugar Available, Refill Then Cancel after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 28 - "Sugar Declined, Cancel at Milk Question after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

Path 29 - "Sugar Declined, No Milk, Coffee Brewed First Try cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 30 - "Sugar Declined, No Milk, Cup Retry Then Coffee cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 31 - "Sugar Declined, No Milk, Cup Retry Timeout cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 32 - "Sugar Declined, Milk Out, Refill Then Cancel after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 33 - "Sugar Declined, Milk Added, Coffee Brewed First Try counter kept at 1":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 34 - "Sugar Declined, Milk Added, Cup Timeout Without Retry counter kept at 1":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 35 - "Sugar Added, Cancel at Milk Question after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

Path 36 - "Sugar Added, No Milk, Coffee Brewed First Try cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 37 - "Sugar Added, No Milk, Cup Retry Then Coffee cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 38 - "Sugar Added, No Milk, Cup Retry Timeout cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 39 - "Sugar Added, Milk Out, Refill Then Cancel after one cup retry":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 40 - "Sugar Added, Milk Added, Coffee Brewed First Try counter kept at 1":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 41 - "Sugar Added, Milk Added, Cup Timeout Without Retry counter kept at 1":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

---

### Group C: Two Cup Retries Before Coffee Attempt=2 at v_CoffeeAvail?, Paths 42-58

Prefix PA2 = v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail?

Same structure as Group B. Milk-Added branches keep Attempt=2 and the cup-check stage times out immediately on its first missing cup.

Path 42 - "Out of Coffee Beans, Refill Then Cancel after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 43 - "Sugar Question Cancelled after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

Path 44 - "No Sugar Available, Refill Then Cancel after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 45 - "Sugar Declined, Cancel at Milk Question after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

Path 46 - "Sugar Declined, No Milk, Coffee Brewed First Try cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 47 - "Sugar Declined, No Milk, Cup Retry Then Coffee cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 48 - "Sugar Declined, No Milk, Cup Retry Timeout cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 49 - "Sugar Declined, Milk Out, Refill Then Cancel after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 50 - "Sugar Declined, Milk Added, Coffee Brewed First Try counter kept at 2":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 51 - "Sugar Declined, Milk Added, Cup Timeout Without Retry counter kept at 2":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 52 - "Sugar Added, Cancel at Milk Question after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

Path 53 - "Sugar Added, No Milk, Coffee Brewed First Try cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 54 - "Sugar Added, No Milk, Cup Retry Then Coffee cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 55 - "Sugar Added, No Milk, Cup Retry Timeout cup counter reset":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 56 - "Sugar Added, Milk Out, Refill Then Cancel after two cup retries":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

Path 57 - "Sugar Added, Milk Added, Coffee Brewed First Try counter kept at 2":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

Path 58 - "Sugar Added, Milk Added, Cup Timeout Without Retry counter kept at 2":

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee