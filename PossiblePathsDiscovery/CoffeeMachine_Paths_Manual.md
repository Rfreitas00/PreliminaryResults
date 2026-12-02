

# Functional Scenarios

## F1 - Coffee 

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F2 - Coffee + Sugar

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F3 - Coffee + Milk 

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F4 - Coffee + Sugar + Milk

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

# Safety/Failure Scenarios

## S1 - Out of Coffee

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndOfCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee 

## S2 - Out Of Sugar

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S3 - Coffee With Sugar Out of Milk

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S4 - Coffee No Sugar Out Of Milk

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee  

# "User" Cancelling Scenarios

## C1 - CupInPlace Cancelling

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Cancel -> v_NoCoffee

## C2 - Coffee Cancelling On Sugar Decision

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

## C3 - Coffee With Sugar Cancelling on Milk Decision

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

## C4 - Coffee No Sugar Cancelling on Milk Decision

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

# Recovery Variants (Attempt value variations)

## R0 - No Cup Timeout

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_NoCoffee

## F1.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F1.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F1.R3 - Recovery Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F1.R4 - Pre-Brewing Timeout

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F1.R5 - Pre-Brewing Timeout After First Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F1.R6 - Pre-Brewing Timeout After Second Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F1.R7 - Recovery After First Startup Warning and Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F1.R8 - Recovery After Second Startup Warning and Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee
 
## F2.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F2.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F2.R3 - Recovery Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F2.R4 - Pre-Brewing Timeout

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F2.R5 - Pre-Brewing Timeout After First Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F2.R6 - Pre-Brewing Timeout After Second Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F2.R7 - Recovery After First Startup Warning and Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F2.R8 - Recovery After Second Startup Warning and Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee


## F3.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F3.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F3.R3 - Recovery Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F3.R4 - Pre-Brewing Timeout

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F3.R5 - Pre-Brewing Timeout After First Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F3.R6 - Pre-Brewing Timeout After Second Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F4.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F4.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F4.R3 - Recovery Before Brewing

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_Yes -> v_Brewing -> e_CoffeeDone -> v_PourCup -> e_CupRemoved -> v_NoCoffee

## F4.R4 - Pre-Brewing Timeout

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F4.R5 - Pre-Brewing Timeout After First Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## F4.R6 - Pre-Brewing Timeout After Second Startup Recovery

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_Yes -> v_AddMilk -> e_Continue -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S1.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S1.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_EndofCoffee -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S2.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S2.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_No -> v_NoSugar -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S3.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S3.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S4.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## S4.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Yes -> v_MilkAvail? -> e_No -> v_NoMilk -> e_EndOfMilk -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

## C1.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee

## C1.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Cancel -> v_NoCoffee

## C2.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

## C2.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Cancel -> v_NoCoffee

## C3.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

## C3.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_Cancel -> v_NoCoffee

## C4.R1 - Recovery After First Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

## C4.R2 - Recovery After Second Warning

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_No -> v_Milk? -> e_Cancel -> v_NoCoffee

# Waiting State

## W1 - Idle Waiting

v_NoCoffee -> e_Waiting -> v_NoCoffee
