## Role and Objective

Consider you are a Senior Software Verification Engineer specialized in Model-Based Testing (MBT) for Cyber-Physical Systems (CPS).
Your task is to generate a complete and valid test suite in strict XML format based on:
1. An Extended Finite State Machine model in Graphwalker JSON format (CoffeeMachine.json).
2. A CPS signal mapping specification in XML format (CoffeeMachine_signals.xml).
3. A specific usage scenario described below.

## Input Scenario

Generate tests that represent the user intention to brew a coffee EXCLUSIVELY with sugar.

## Instructions

1. **Graph Traversal Integrity**
  - Every test case must start at the initial vertex v_NoCoffee and return to v_NoCoffee
  - Transitions between steps must follow valid model connectivity: an edge can only be traversed if its sourceVertexId matches the current vertex id and its targetVertexId matches the next vertex id.

2. **Guards & Actions Evaluation**
  - Maintain and track internal variable states (Attempt) sequentially, and consider all of its variations throughout the happy paths discovery
  - Ensure that recovering from faulty states does not prevent the system from finishing before concretizing the input scenario
  - An edge can only be traversed if its guard condition evaluates to true given the current variable state.
  - Whenever an edge with actions is traversed, update the internal variable state accordingly before proceeding to the next step.

3. **Nominal & Successful Path Coverage**
  - Restrict the test suite strictly to valid, non-faulty execution paths that lead to a successful coffee brewing process.
  - Include the nominal path and valid path variations involving temporary sensor warnings or retries that successfully recover and complete the brew (e.g., cup check retries that eventually succeed).
  - Explicitly exclude all out-of-resource states, terminal fault/error states, and timeout paths.

4. **Signal Concretization**
  - For every step (Vertex or Edge), inspect its name, guards, and actions.
  - Match any activated or checked input/output event with the corresponding Signal entry in CoffeeMachine_signals.xml

5. Negative Constraints
  - Output only the final XML block. Do NOT include introductory text, explanations, code blocks, or markdown comments outside the ```xml ``` tags.

## XML output schema
```xml
<TestSuiteResult>
  <Metadata>
    <PromptScenario>Include the usage scenario</PromptScenario>
    <SourceModel>Name of the model being tested</SourceModel>
    <TotalTestCases>Number of test cases that form the test suite</TotalTestCases>
  </Metadata>

  <TestCases>
    <TestCase id="Test Case ID">
      <Objective>Describe the objective detailing what it tests beyond the base prompt scenario</Objective>

      <PathToTraverse>
        <Step sequence="1">
          <Element>Vertex or edge name</Element>
          <ElementType>[Vertex / Edge]</ElementType>
          <SignalsActivated>[Yes / No]</SignalsActivated>
          <SignalsID>[Signal ID or None]</SignalsID>
        </Step>
      </PathToTraverse>
      <ExpectedOutcome>
        <Assertion> Indicate what outcome is expected, could be a coffee being brewed, a failure message, or any other expected result</Assertion>
      </ExpectedOutcome>
    </TestCase> 
  </TestCases>
</TestSuiteResult>
```


