# UPPAAi model checking experiment 

The used prompts are listed below, followed by a summary containing the actions executed by the LLM and the outputs on UPPAAi.

## Prompt 1

>Convert the @CoffeeMachine.json in a valid UPPAAL XML (that does not crash UPPAAi) and name it CoffeeMachineModel. Inspect the generated model to identify the key states of the CoffeeMachine model.

1. Gemini found and read the JSON.
2. Called WriteFile to write a script named "convert_json_to_uppaal.py"
3. Called replaceModel to open the XML in UPPAAi, detected syntactic/semantic errors and correct the conversion script
4. Loaded successfully the model into UPPAAi canvas and verified a simple query  "E<> CoffeeMachineModel.v_Brewing" that was unsatisfied
5. Corrected the conversion script again
6. The query was satisfied

## Prompt 2

> Generate and insert appropriate TCTL queries to verify key safety properties and reachability properties. Finally, verify the created queries and report the results.

1. 5 queries inserted: 
	- Index 2 and 3 failed to verify due to Unknown identifier: E
	- Index 5 failed to verify due to has no member named Attempt
 
## Prompt 3

> The model CoffeeMachine.json includes a global variable named "Attempt". Make sure to include Attempt in the UPPAAi model.

1. Gemini verified the "Attempt" variable inclusion in the model 
2. Output with how Attempt is used in transitions

## Prompt 4

> Verify the queries that you created, considering the existence of the Attempt variable and check them.

1. Gemini rewrote the model in order to correct the failing queries (index 2 and 3)
2. Queries syntax corrected and satisfaction obtained

## Prompt 5

> Complement the already created queries and generate a new batch of advanced TCTL verification queries. Include: 1. Leads-to properties (-->) for temporal progression 2. Safety invariants (A[]) binding specific fault messages to safe outcomes. 3. Reachability checks for ingredient branches (considering the ingredients availability)

1. Gemini rewrote the whole model to include newly created queries, three of them were unsatisfied
	- CoffeeMachineModel.v_CupInPlace --> CoffeeMachineModel.v_Brewing : unsatisfied (having the cup in place does not necessarily mean that a coffee will be brewed)
	- CoffeeMachineModel.v_Sugar --> CoffeeMachineModel.v_Brewing : unsatisfied (the user could choose not to have sugar in their coffee)
	- A[] (CoffeeMachineModel.v_Cancelling imply (Attempt >= 1)) : unsatisfied 
2. The model reviewed the queries and rewrote the model to introduce queries that could be satisfied
3. For some reason the queries were not changed
4. Gemini removed the unsatisfied queries and added two new queries, both failed and were removed


