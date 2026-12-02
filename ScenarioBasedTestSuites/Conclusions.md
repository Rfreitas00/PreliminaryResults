# Scenario-Based Test Case Generation — Conclusions

## 1. Coffee + Sugar Scenario

### Paths considered
 
(table splitted for readability)

| Exp. | F2 | F2.R1 | F2.R2 | F2.R3 | F2.R7 | F2.R8 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | X | X | | X | | |
| 2 | X | X | X | X | X | |
| 3 | X | X | X | X | | X |
| 4 | X | X | | X | | |
| 5 | X | X | | X | | X |
| 6 | X | X | X | X | X | |
| 7 | X | X | X | X | | |
| 8 | X | X | X | X | X | X |
| 9 | X | X | X | X | X | X |
| 10 | X | X | X | X | X | X |

| Exp. | S1 | S2 | C1 | C2 | C3 | R0 | F2.R4 | F2.R5 | F2.R6 | S1.R1 | S1.R2 | S2.R1 | S2.R2 | C1.R1 | C1.R2 | C2.R1 | C2.R2 | C3.R1 | C3.R2 | W1 | Other paths considered |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| 1 | X | X | X | X | X | X | X | | | | | | | | | | | | | X | F4, S3 |
| 2 | X | X | X | X | X | X | X | | | | | | | | | | | | | X | F4, S3, F4.R3, F4.R4, F4.R5, F4.R1 |
| 3 | X | X | X | X | X | X | X | | | | | | | | | | | | | X | |
| 4 | X | X | | X | X | X | X | | | | | | | | | | | | | | |
| 5 | X | X | X | X | X | X | X | | | | | | | | | | | | | X | |
| 6 | | | | | | | | | | | | | | | | | | | | | |
| 7 | X | X | X | X | X | X | X | | | | | | | | | | | | | X | |
| 8 | | | | | | | | | | | | | | | | | | | | | |
| 9 | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | | F4, F4.R1, F4.R2, F4.R3, F4.R4, F4.R5, F4.R6, S3, S3.R1, S3.R2 |
| 10 | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | | |

### Prompts by Experiment

| Exp. | Basis Scenario | Coverage Structure | Variables and Guards Management |
|---:|:---|:---|:---|
| 1 | Coffee with sugar | All variations from the specified scenario | No mention |
| 2 | Coffee with sugar | All variations from the specified scenario | Mentioned attempt variations |
| 3 | Coffee exclusively with sugar | Scenario-based + failures | Consider Attempt value variations |
| 4 | Coffee exclusively with sugar | Normal execution + path variations (listed all) | Track internal variable state sequentially, evaluate guards |
| 5 | Coffee exclusively with sugar | Normal execution + path variations (listed all + emphasized Attempt variations) | Track internal variable state sequentially, evaluate guards |
| 6 | Coffee exclusively with sugar | Only happy paths | Track internal variable state sequentially, evaluate guards |
| 7 | Coffee exclusively with sugar | Dynamic discovery, cover all paths | Inspect all variables/guards and test edge values |
| 8 | Coffee exclusively with sugar | Only happy paths | Ensure that faulty state does not prevent the scenario from happening |
| 9 | Coffee with sugar | One test case for every distinct path | For every cycle controlled by a guard, separate test cases |
| 10 | Coffee with sugar without milk | One test case for every distinct path | For every cycle controlled by a guard, separate test cases |

### Conclusions draft

* 100% base accuracy (`F2` case).
* When instructed to explore paths for specific scenarios, the model could not reason about the most complex faulty cases (`F2.R5`, `F2.R6`).
* Generic prompts (`"coffee with sugar"`) introduced test paths considering milk addition.
* High performance (6/6 accuracy) when the prompt was restricted to happy paths.
* The model did not consider the possibility of coffee running out before asking for sugar.
* The model failed to correlate early cup failures with late-stage resource failure (`S2.R1`/`R2`).
* The model did not consider `C1.Rs` paths, apparently because it struggles with long-range contextual tracking inside a test case.
* To succeed in path discovery, it was necessary to instruct the model to trace all valid execution paths without omissions, and to explicitly generate separate test cases for each allowed iteration of guard-controlled loops.

## 2. Faulty Scenarios (Coffee Not Brewed)

(table splitted for readability)

### Paths considered

| Exp. | S1 | S2 | S3 | S4 | C1 | C2 | C3 | C4 | R0 | F1.R4 | F1.R5 | F1.R6 | F2.R4 | F2.R5 | F2.R6 | F3.R4 | F3.R5 | F3.R6 | F4.R4 | F4.R5 | F4.R6 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | X | X | X | X | X | X | X | X | X | X | | | | | | | X | | | | X |
| 2 | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X |

| Exp. | S1.R1 | S1.R2 | S2.R1 | S2.R2 | S3.R1 | S3.R2 | S4.R1 | S4.R2 | C1.R1 | C1.R2 | C2.R1 | C2.R2 | C3.R1 | C3.R2 | C4.R1 | C4.R2 | W1 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | X | | | | | | | | | | | | | | | | X |
| 2 | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X |

### Prompts by Experiment

| Exp. | Basis Scenario | Coverage Structure | Variables and Guards Management |
|---:|:---|:---|:---|
| 1 | All scenarios where no coffee is brewed | All variations from the specified scenario | Explicit trace of the Attempt counter |
| 2 | All scenarios where no coffee is brewed | All variations from the specified scenario, one test case for every distinct path | Generate separate test cases for each number of iterations allowed by the guard |

### Conclusions draft 

* When the model was instructed to consider every distinct path for every cycle controlled by a guard, it was able to generate all possible test cases.
* In the first experiment, after analyzing the results, the expected results were passed to the LLM so that it could correct what was missing in the prompt.
* Every previous prompt failed to make clear that the model should explore alternative paths for all `"Cancelling"` and `"Faulty"` scenarios.
* The Experiment 2 prompt was adapted to the `"Coffee + Sugar"` scenario and succeeded in generating all possible paths.