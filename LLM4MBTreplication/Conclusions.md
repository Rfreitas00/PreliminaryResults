# LLM4MBT-Generated test suite real path coverage

This file reports the comparison between the paths generated when replicating the LLM4MBT work and the paths defined manually.

## Coverage per model analysis

| Model | Coverage Criterion | Unique Generated Paths | Valid Manual Paths Covered | Invalid / Infeasible Paths | Manual Path Coverage (%) | Paths Covered
|:---|:---:|:---:|:---:|:---:|:---:|:---:
| **Copilot-GPT5.6L** | REC (Random Edge) | 11 | 9 / 58 | 2 | 15.5% | F1, F3, S1, S2, S4, C1, C2, C4, W1
| **Copilot-GPT5.6L** | QEC (Quick Edge) | 10 | 8 / 58 | 2 | 13.8% | F4, S3, C1, C2, C3, R0, F4.R4, W1
| **Copilot-GPT5.6L** | VC (Vertex) | 6 | 5 / 58 | 1 | 8.6% | F4, S1, S3, R0, F2.R4
| **Claude-Sonnet-5.5** | REC (Random Edge) | 10 | 10/58 | 0 | 17.2% | F1, S1, S2, S4, C1, C2, C3, R0, F3.R4, W1
| **Claude-Sonnet-5.5** | QEC (Quick Edge) | 10 | 10 / 58 | 0 | 17.2% | F1, S1, S2, S4, C1, C2, C3, R0, F3.R4, W1
| **Claude-Sonnet-5.5** | VC (Vertex) | 6 | 6 / 58 | 0 | 10.3% | F4, S1, S2, S4, R0, F1.R4

## Invalid/Infeasible paths analysis

### REC-Copilot-GPT5.6L-CM

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> e_Yes -> v_SugarAvail? -> e_Yes -> v_AddSugar -> e_Continue -> v_Milk? -> e_No -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupPlaced? -> e_NoCup -> **v_FaultMessage -> e_CheckCup** -> v_CupPlaced? -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_Cancelling -> e_Cancel -> v_NoCoffee

The indicated transition is not possible, the guard Attempt<=1 is violated in e_CheckCup because Attempt value is incremented two times and at this transition is 2

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_CheckCup -> v_CupInPlace -> e_NoCup ->**v_FaultMessage -> e_CheckCup**-> v_CupInPlace -> e_NoCup -> v_FaultMessage -> e_TimeOut -> v_NoCoffee

When the system reaches the indicated transition Attempt value is 3, for it should Timeout

### QEC-Copilot-GPT5.6L-CM

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> **e_No** -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

There is not a "e_No" transition follwoing the vertex "v_CoffeeAvail?"

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> **e_No -> v_NoSugar**-> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

When the user does not ask for sugar, it is impossible for the machine fail because of lack of sugar

### VC-Copilot-GPT5.6L-CM

v_NoCoffee -> e_StartButtonPressed -> v_CupInPlace -> e_Continue -> v_CoffeeAvail? -> e_Yes -> v_Sugar? -> **e_No -> v_NoSugar** -> e_EndOfSugar -> v_FaultMessage -> e_NeedsRefill -> v_Cancelling -> e_Cancel -> v_NoCoffee

When the user does not ask for sugar, it is impossible for the machine fail because of lack of sugar

