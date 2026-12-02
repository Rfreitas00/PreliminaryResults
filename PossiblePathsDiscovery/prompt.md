# Role and Objective

You are a software verification engineer specialized in Model Based Testing. Your task is to analyze the GraphWalker Extended Finite State Machine (EFSM) model in JSON format provided below and extract the complete list of all possible valid execution paths (sequence of vertices and edges) by strictly respecting model variables, actions, and guards.

#Traversal and Logic Rules

To determine the paths, follow these steps:
	1. Identify the initial state using the "startElementId" field (ID: 45a6c430-a001-11ea-bdbe-75843b6fed4c -> vertex "v_NoCoffee"). 
	2. Extended State & Guard Evaluation (EFSM Rules): 
	- Track Internal Variables: Dynamically maintain the current value of all internal variables along each path. 
	- Execute Actions: When traversing an edge with an "actions" field, update the variable state accordingly before moving to the target vertex. 
	- Evaluate Guards: An edge containing a "guard" field can only be traversed if its guard condition evaluates to true based on the current variable values. If a guard condition evaluates to false, that edge is invalid and cannot be traversed.
	3. Handle cycles: To avoid infinite sequences, consider a complete path once it reaches a terminal node or closes a cycle. The terminal node should be v_NoCoffee, as it represents the idle state, waiting for a new utilization (do not repeat the same cycle more than 1 time in a single path).
	4. Assign a clear, human-readable scenario title to each path that summarizes its functional outcome, formatted as: 
	- Path [N] - "[Descriptive Scenario Name]": 
	[Initial Vertex] -> (Edge1) -> [Vertex2] -> (Edge2) -> ... -> [Final Vertex]

# Demonstration Example (Few-Shot)

Example Input: Vertices: A, B, C. Edges: 
	- e1 (A -> B), actions: ["count = 0;"] 
	- e_retry (B -> B), guard: "count < 2;", actions: ["count++;"] 
	- e_done (B -> C), guard: "count >= 2;"
	
Expected Paths: 
	- Path 1 - "Retry Loop Until Max Reached and Transition to C": A -> e1 -> B -> e_retry -> B -> e_retry -> B -> e_done -> C
	
#Coffee Machine Model

````json
{
  "models": [
    {
      "edges": [
        {
          "id": "513969b0-a001-11ea-bdbe-75843b6fed4c",
          "name": "e_StartButtonPressed",
          "sourceVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "46fb57b0-a001-11ea-bdbe-75843b6fed4c",
          "actions": ["Attempt=0;"] 
        },
        {
          "id": "25b1a8b0-a0bb-11ea-bdbe-75843b6fed4c",
          "name": "e_Waiting",
          "sourceVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "a328d740-a0bc-11ea-bdbe-75843b6fed4c",
          "name": "e_Cancel",
          "sourceVertexId": "46fb57b0-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "d40a44c0-a0bc-11ea-bdbe-75843b6fed4c",
          "name": "e_Cancel",
          "sourceVertexId": "469ae830-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "0d80f640-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "e_CoffeeDone",
          "sourceVertexId": "fdf09640-a0bc-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "03f173c0-a0bd-11ea-bdbe-75843b6fed4c",
          "weight": "0.9"
        },
        {
          "id": "2e2e70c0-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "e_CupRemoved",
          "sourceVertexId": "03f173c0-a0bd-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "7088d460-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "e_No",
          "sourceVertexId": "469ae830-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "915373d0-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "e_Yes",
          "sourceVertexId": "469ae830-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "7fb171e0-a0bd-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "b6d95160-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "e_Yes",
          "sourceVertexId": "f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "b06825e0-a0bd-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "c96d2d60-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "e_Cancel",
          "sourceVertexId": "f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "992c6120-a0c7-11ea-b88b-899e0519643a",
          "name": "e_NoCup",
          "sourceVertexId": "46fb57b0-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "8a2e7d20-a0c7-11ea-b88b-899e0519643a",
          "actions": ["Attempt++;"]
        },
        {
          "id": "9a43eba0-a0c7-11ea-b88b-899e0519643a",
          "name": "e_CheckCup",
          "sourceVertexId": "8a2e7d20-a0c7-11ea-b88b-899e0519643a",
          "targetVertexId": "46fb57b0-a001-11ea-bdbe-75843b6fed4c",
          "guard": "Attempt<=2;",
          "actions": [""]
        },
        {
          "id": "9ba4db30-a0c7-11ea-b88b-899e0519643a",
          "name": "e_TimeOut",
          "sourceVertexId": "8a2e7d20-a0c7-11ea-b88b-899e0519643a",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c",
          "guard": "Attempt>2;"
        },  
        {
          "id": "62af9510-a0cf-11ea-b88b-899e0519643a",
          "name": "e_Continue",
          "sourceVertexId": "4a554c80-a0cf-11ea-b88b-899e0519643a",
          "targetVertexId": "f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "75858320-a0cf-11ea-b88b-899e0519643a",
          "name": "e_Yes",
          "sourceVertexId": "7fb171e0-a0bd-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "4a554c80-a0cf-11ea-b88b-899e0519643a"
        },
        {
          "id": "797beaa0-a0cf-11ea-b88b-899e0519643a",
          "name": "e_No",
          "sourceVertexId": "7fb171e0-a0bd-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "76fc44a0-a0cf-11ea-b88b-899e0519643a"
        },
        {
          "id": "bf64cc30-a0cf-11ea-b88b-899e0519643a",
          "name": "e_Yes",
          "sourceVertexId": "b06825e0-a0bd-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "9f1eed20-a0cf-11ea-b88b-899e0519643a"
        },
        {
          "id": "c9461830-a0cf-11ea-b88b-899e0519643a",
          "name": "e_No",
          "sourceVertexId": "b06825e0-a0bd-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "a421e2a0-a0cf-11ea-b88b-899e0519643a"
        },
        {
          "id": "4f3f1f40-a0d0-11ea-b88b-899e0519643a",
          "name": "e_EndOfSugar",
          "sourceVertexId": "76fc44a0-a0cf-11ea-b88b-899e0519643a",
          "targetVertexId": "452e10b0-a0d0-11ea-b88b-899e0519643a"
        },
        {
          "id": "a27304b0-a0d0-11ea-b88b-899e0519643a",
          "name": "e_EndOfMilk",
          "sourceVertexId": "a421e2a0-a0cf-11ea-b88b-899e0519643a",
          "targetVertexId": "56021440-a0d0-11ea-b88b-899e0519643a"
        },
        {
          "id": "05f82920-a0d1-11ea-b88b-899e0519643a",
          "name": "e_No",
          "sourceVertexId": "f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "e461cab0-a0cf-11ea-b88b-899e0519643a",
          "actions": ["Attempt=0;"]
        },
        {
          "id": "0704b720-a0d1-11ea-b88b-899e0519643a",
          "name": "e_Yes",
          "sourceVertexId": "e461cab0-a0cf-11ea-b88b-899e0519643a",
          "targetVertexId": "fdf09640-a0bc-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "21116aa0-a0d1-11ea-b88b-899e0519643a",
          "name": "e_NoCup",
          "sourceVertexId": "e461cab0-a0cf-11ea-b88b-899e0519643a",
          "targetVertexId": "e4862620-a0d0-11ea-b88b-899e0519643a",
          "actions": ["Attempt++;"]
        },
        {
          "id": "2b36eb90-a0d1-11ea-b88b-899e0519643a",
          "name": "e_CheckCup",
          "sourceVertexId": "e4862620-a0d0-11ea-b88b-899e0519643a",
          "targetVertexId": "e461cab0-a0cf-11ea-b88b-899e0519643a",
          "guard": "Attempt<=1;"
        },
        {
          "id": "46e8c390-a0d1-11ea-b88b-899e0519643a",
          "name": "e_Continue",
          "sourceVertexId": "9f1eed20-a0cf-11ea-b88b-899e0519643a",
          "targetVertexId": "e461cab0-a0cf-11ea-b88b-899e0519643a"
        },
        {
          "id": "a0a8d690-a0d1-11ea-b88b-899e0519643a",
          "name": "e_TimeOut",
          "sourceVertexId": "e4862620-a0d0-11ea-b88b-899e0519643a",
          "targetVertexId": "67cb4d40-a0d0-11ea-b88b-899e0519643a",
          "guard": "Attempt>1;"
        },
        {
          "id": "a19f6b90-a0d1-11ea-b88b-899e0519643a",
          "name": "e_NeedsRefill",
          "sourceVertexId": "56021440-a0d0-11ea-b88b-899e0519643a",
          "targetVertexId": "67cb4d40-a0d0-11ea-b88b-899e0519643a"
        },
        {
          "id": "a2b96710-a0d1-11ea-b88b-899e0519643a",
          "name": "e_NeedsRefill",
          "sourceVertexId": "452e10b0-a0d0-11ea-b88b-899e0519643a",
          "targetVertexId": "67cb4d40-a0d0-11ea-b88b-899e0519643a"
        },
        {
          "id": "b67d3790-a0d1-11ea-b88b-899e0519643a",
          "name": "e_Cancel",
          "sourceVertexId": "67cb4d40-a0d0-11ea-b88b-899e0519643a",
          "targetVertexId": "45a6c430-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "2a8b0940-a0d3-11ea-b88b-899e0519643a",
          "name": "e_Yes",
          "sourceVertexId": "1d2837a0-a0d3-11ea-b88b-899e0519643a",
          "targetVertexId": "469ae830-a001-11ea-bdbe-75843b6fed4c"
        },
        {
          "id": "3d065430-a0d3-11ea-b88b-899e0519643a",
          "name": "e_Continue",
          "sourceVertexId": "46fb57b0-a001-11ea-bdbe-75843b6fed4c",
          "targetVertexId": "1d2837a0-a0d3-11ea-b88b-899e0519643a"
        },
        {
          "id": "8d4ed980-a0d3-11ea-b88b-899e0519643a",
          "name": "e_EndofCoffee",
          "sourceVertexId": "1d2837a0-a0d3-11ea-b88b-899e0519643a",
          "targetVertexId": "59e9a750-a0d3-11ea-b88b-899e0519643a"
        },
        {
          "id": "8e557410-a0d3-11ea-b88b-899e0519643a",
          "name": "e_NeedsRefill",
          "sourceVertexId": "59e9a750-a0d3-11ea-b88b-899e0519643a",
          "targetVertexId": "67cb4d40-a0d0-11ea-b88b-899e0519643a"
        }
      ],
      "generator": "weighted_random(edge_coverage(100))",
      "id": "12bd2aa0-a001-11ea-bdbe-75843b6fed4c",
      "name": "Coffee machine",
      "startElementId": "45a6c430-a001-11ea-bdbe-75843b6fed4c",
      "vertices": [
        {
          "id": "45a6c430-a001-11ea-bdbe-75843b6fed4c",
          "name": "v_NoCoffee",
          "properties": { "x": 30, "y": 55 }
        },
        {
          "id": "469ae830-a001-11ea-bdbe-75843b6fed4c",
          "name": "v_Sugar?",
          "properties": { "x": 513.0086219627177, "y": 99.95051743135922 }
        },
        {
          "id": "46fb57b0-a001-11ea-bdbe-75843b6fed4c",
          "name": "v_CupInPlace",
          "properties": { "x": 553.9737592439028, "y": -13.015744453658494 }
        },
        {
          "id": "f29fb4b0-a0bc-11ea-bdbe-75843b6fed4c",
          "name": "v_Milk?",
          "properties": { "x": 285.9587645261327, "y": 300.9805068668991 }
        },
        {
          "id": "fdf09640-a0bc-11ea-bdbe-75843b6fed4c",
          "name": "v_Brewing",
          "properties": { "x": 52.99962513205574, "y": 407.01274551010437 }
        },
        {
          "id": "03f173c0-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "v_PourCup",
          "properties": { "x": 49.952766639024716, "y": 239.99550158466903 }
        },
        {
          "id": "7fb171e0-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "v_SugarAvail?",
          "properties": { "x": 515.9310242982581, "y": 205.9812566027876 }
        },
        {
          "id": "b06825e0-a0bd-11ea-bdbe-75843b6fed4c",
          "name": "v_MilkAvail?",
          "properties": { "x": 287.9576399223001, "y": 404.98650475400694 }
        },
        {
          "id": "8a2e7d20-a0c7-11ea-b88b-899e0519643a",
          "name": "v_FaultMessage",
          "properties": { "x": 290.99999999999983, "y": -75.00000000000007 }
        },
        {
          "id": "4a554c80-a0cf-11ea-b88b-899e0519643a",
          "name": "v_AddSugar",
          "properties": { "x": 488.959139394077, "y": 302.9816314707318 }
        },
        {
          "id": "76fc44a0-a0cf-11ea-b88b-899e0519643a",
          "name": "v_NoSugar",
          "properties": { "x": 613.9332735059239, "y": 304.9816314707319 }
        },
        {
          "id": "9f1eed20-a0cf-11ea-b88b-899e0519643a",
          "name": "v_AddMilk",
          "properties": { "x": 291.9583896581885, "y": 516.992502641115 }
        },
        {
          "id": "a421e2a0-a0cf-11ea-b88b-899e0519643a",
          "name": "v_NoMilk",
          "properties": { "x": 398.9269007508717, "y": 517.0281150958184 }
        },
        {
          "id": "e461cab0-a0cf-11ea-b88b-899e0519643a",
          "name": "v_CupPlaced?",
          "properties": { "x": 54.95988912996542, "y": 518.9925026411153 }
        },
        {
          "id": "452e10b0-a0d0-11ea-b88b-899e0519643a",
          "name": "v_FaultMessage",
          "properties": { "x": 618.9310242982584, "y": 665.9613886017427 }
        },
        {
          "id": "56021440-a0d0-11ea-b88b-899e0519643a",
          "name": "v_FaultMessage",
          "properties": { "x": 307.93477297770073, "y": 654.9996251320556 }
        },
        {
          "id": "67cb4d40-a0d0-11ea-b88b-899e0519643a",
          "name": "v_Cancelling",
          "properties": { "x": -161.02774022787432, "y": 787.995126716725 }
        },
        {
          "id": "e4862620-a0d0-11ea-b88b-899e0519643a",
          "name": "v_FaultMessage",
          "properties": { "x": -11.021742340766455, "y": 681.9988753961674 }
        },
        {
          "id": "1d2837a0-a0d3-11ea-b88b-899e0519643a",
          "name": "v_CoffeeAvail?",
          "properties": { "x": 723.5244757590826, "y": 97.97788279128928 }
        },
        {
          "id": "59e9a750-a0d3-11ea-b88b-899e0519643a",
          "name": "v_FaultMessage",
          "properties": { "x": 730.969827070339, "y": 744.9448305534224 }
        }
      ],
      "actions": ["Attempt=0;"]
    }
  ],
  "selectedModelIndex": 0,
  "selectedElementId": null
}
````

# Final Instruction

Based on the model above, first analyze the connection's structure and the then present the numbered listing of all possible paths. This analysis will serve as starting point of a test generation framework. Generate a Markdown file containing all paths named "CoffeeMachine_Paths.md