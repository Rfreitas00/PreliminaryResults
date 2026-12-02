## 2. Numbered Paths

Format: `[Vertex] -> edge -> [Vertex]`. `Attempt trace` lists the value of `Attempt` after each action, starting from the initial value 0 a repeated value means no change.

- Path 1 - "User Cancels at Cup Check":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0]*

- Path 2 - "User Cancels at Cup Check 1 cup-check retry at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1]*

- Path 3 - "User Cancels at Cup Check 2 cup-check retries at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2]*

- Path 4 - "Cup Not Detected - Timeout Back to Idle 3 cup-check retries at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 3, 3]*

- Path 5 - "User Cancels at Sugar Choice 2 cup-check retries at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2]*

- Path 6 - "Coffee Delivered and Cup Removed 2 cup-check retries at start, no sugar, with milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 7 - "Cup Not Placed Before Brewing - Timeout and Cancel 2 cup-check retries at start, no sugar, with milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]*

- Path 8 - "Out of Milk - Refill Needed and Cancel 2 cup-check retries at start, no sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 9 - "User Cancels at Milk Choice 2 cup-check retries at start, no sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2]*

- Path 10 - "Coffee Delivered and Cup Removed 2 cup-check retries at start, no sugar, no milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 0, 0, 0, 0]*

- Path 11 - "Coffee Delivered and Cup Removed 2 cup-check retries at start, no sugar, no milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 0, 1, 1, 1, 1, 1]*

- Path 12 - "Cup Not Placed Before Brewing - Timeout and Cancel 2 cup-check retries at start, no sugar, no milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 0, 1, 1, 2, 2, 2]*

- Path 13 - "Coffee Delivered and Cup Removed 2 cup-check retries at start, with sugar, with milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 14 - "Cup Not Placed Before Brewing - Timeout and Cancel 2 cup-check retries at start, with sugar, with milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]*

- Path 15 - "Out of Milk - Refill Needed and Cancel 2 cup-check retries at start, with sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 16 - "User Cancels at Milk Choice 2 cup-check retries at start, with sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 17 - "Coffee Delivered and Cup Removed 2 cup-check retries at start, with sugar, no milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0]*

- Path 18 - "Coffee Delivered and Cup Removed 2 cup-check retries at start, with sugar, no milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 0, 1, 1, 1, 1, 1]*

- Path 19 - "Cup Not Placed Before Brewing - Timeout and Cancel 2 cup-check retries at start, with sugar, no milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 0, 1, 1, 2, 2, 2]*

- Path 20 - "Out of Sugar - Refill Needed and Cancel 2 cup-check retries at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2]*

- Path 21 - "Out of Coffee - Refill Needed and Cancel 2 cup-check retries at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 2, 2, 2, 2, 2, 2]*

- Path 22 - "User Cancels at Sugar Choice 1 cup-check retry at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1]*

- Path 23 - "Coffee Delivered and Cup Removed 1 cup-check retry at start, no sugar, with milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 24 - "Cup Not Placed Before Brewing - Timeout and Cancel 1 cup-check retry at start, no sugar, with milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2]*

- Path 25 - "Out of Milk - Refill Needed and Cancel 1 cup-check retry at start, no sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 26 - "User Cancels at Milk Choice 1 cup-check retry at start, no sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1]*

- Path 27 - "Coffee Delivered and Cup Removed 1 cup-check retry at start, no sugar, no milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0]*

- Path 28 - "Coffee Delivered and Cup Removed 1 cup-check retry at start, no sugar, no milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1]*

- Path 29 - "Cup Not Placed Before Brewing - Timeout and Cancel 1 cup-check retry at start, no sugar, no milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 2, 2, 2]*

- Path 30 - "Coffee Delivered and Cup Removed 1 cup-check retry at start, with sugar, with milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 31 - "Cup Not Placed Before Brewing - Timeout and Cancel 1 cup-check retry at start, with sugar, with milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2]*

- Path 32 - "Out of Milk - Refill Needed and Cancel 1 cup-check retry at start, with sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 33 - "User Cancels at Milk Choice 1 cup-check retry at start, with sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 34 - "Coffee Delivered and Cup Removed 1 cup-check retry at start, with sugar, no milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0]*

- Path 35 - "Coffee Delivered and Cup Removed 1 cup-check retry at start, with sugar, no milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1]*

- Path 36 - "Cup Not Placed Before Brewing - Timeout and Cancel 1 cup-check retry at start, with sugar, no milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 2, 2, 2]*

- Path 37 - "Out of Sugar - Refill Needed and Cancel 1 cup-check retry at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]*

- Path 38 - "Out of Coffee - Refill Needed and Cancel 1 cup-check retry at start":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 1, 1, 1, 1, 1, 1]*

- Path 39 - "User Cancels at Sugar Choice":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0]*

- Path 40 - "Coffee Delivered and Cup Removed no sugar, with milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 41 - "Coffee Delivered and Cup Removed no sugar, with milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 42 - "Cup Not Placed Before Brewing - Timeout and Cancel no sugar, with milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 43 - "Out of Milk - Refill Needed and Cancel no sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 44 - "User Cancels at Milk Choice no sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0]*

- Path 45 - "Coffee Delivered and Cup Removed no sugar, no milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 46 - "Coffee Delivered and Cup Removed no sugar, no milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 47 - "Cup Not Placed Before Brewing - Timeout and Cancel no sugar, no milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 48 - "Coffee Delivered and Cup Removed with sugar, with milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 49 - "Coffee Delivered and Cup Removed with sugar, with milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 50 - "Cup Not Placed Before Brewing - Timeout and Cancel with sugar, with milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 51 - "Out of Milk - Refill Needed and Cancel with sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 52 - "User Cancels at Milk Choice with sugar":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0]*

- Path 53 - "Coffee Delivered and Cup Removed with sugar, no milk":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 54 - "Coffee Delivered and Cup Removed with sugar, no milk, 1 cup-placed retry":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]*

- Path 55 - "Cup Not Placed Before Brewing - Timeout and Cancel with sugar, no milk, 2 cup-placed retries":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 2, 2]*

- Path 56 - "Out of Sugar - Refill Needed and Cancel":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0, 0, 0, 0]*

- Path 57 - "Out of Coffee - Refill Needed and Cancel":
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee
  *Attempt trace: [0, 0, 0, 0, 0, 0]*

- Path 58 - "Idle Wait - Machine Stays in No Coffee State":
  v_NoCoffee -> e_Waiting -> v_NoCoffee
  *Attempt trace: [0, 0]*
