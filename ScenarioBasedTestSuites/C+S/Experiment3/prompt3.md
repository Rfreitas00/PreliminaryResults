## Role and Objective

Consider you are a software verification engineer specialized in Model Based Testing. 
Given the attached CoffeeMachine Graphwalker model (CoffeeMachine.json), CPS signals file (CoffeeMachine_signals.xml) and the usage scenario provided below, generate a complete test suite in strict XML format matching the schema provided in scenariosOutput.xml.

## Input Scenario

Generate tests that represent the user intention to brew a coffee exclusively with sugar.

## Instructions

1. Trace valid execution paths through the provided model corresponding to the Input Scenario, considering all variations that could be projected from it, beginning always with the vertex v_NoCoffee. 
2. Consider all possible Attempt value variations and counters that could lead to warnings, retries, or timeouts.
3. Take into account the possibility of the user cancelling the process at any decision point and all reachable faulty/safety states (out of resources or sensor failures).
4. Identify whether each step is a Vertex or an Edge
5. Map the CPS signals activated or checked during each step using the provided signals XML.
6. Output only valid XML matching the schema below. Do not include introductory text, explanation or markdown outside the XML block.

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

