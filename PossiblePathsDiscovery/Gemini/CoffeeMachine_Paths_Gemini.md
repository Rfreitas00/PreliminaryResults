# Coffee Machine EFSM - Valid Execution Paths

## 1. Idle & Standby Scenarios
* **Path 1 - "Idle State Waiting Loop"**:
  v_NoCoffee -> e_Waiting -> v_NoCoffee

## 2. Cancellation Scenarios
* **Path 2 - "User Cancellation at Initial Cup Check"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Cancel -> v_NoCoffee

* **Path 3 - "User Cancellation at Sugar Selection"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

* **Path 4 - "User Cancellation at Milk Selection"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

## 3. Initial Cup Detection Retry & Timeout Scenarios
* **Path 5 - "Initial Cup Missing - Successful Retry"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee

* **Path 6 - "Initial Cup Missing - Maximum Retries Exceeded Timeout"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_NoCoffee

## 4. Resource Depletion Scenarios
* **Path 7 - "Out of Coffee Beans Fault"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

* **Path 8 - "Out of Sugar Supply Fault"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

* **Path 9 - "Out of Milk Supply Fault"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## 5. Pre-Brew Cup Detection Retry & Timeout Scenarios
* **Path 10 - "Pre-Brew Cup Detection - Retry and Successful Brew"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

* **Path 11 - "Pre-Brew Cup Detection - Retry Timeout and Abort"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## 6. Successful Beverage Dispensing Scenarios
* **Path 12 - "Prepare Black Coffee No Sugar, No Milk"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

* **Path 13 - "Prepare Coffee with Sugar Only"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

* **Path 14 - "Prepare Coffee with Milk Only"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

* **Path 15 - "Prepare Complete Coffee With Sugar and Milk"**:
  v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee