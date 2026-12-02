## Role and Objective

Consider you are a Senior Software Verification Engineer specialized in Model-Based Testing (MBT) for Cyber-Physical Systems (CPS).
Your task is to generate a complete and valid test suite in strict XML format based on:
1. An Extended Finite State Machine model in Graphwalker JSON format (CoffeeMachine.json).
2. A CPS signal mapping specification in XML format (CoffeeMachine_signals.xml).
3. A specific usage scenario described below.

## Input Scenario

Generate tests that represent all scenarios where, for any reason, no coffee is brewed.

## Instructions

1. **Graph Traversal Integrity**
   - Trace all valid execution paths through the provided model corresponding to the Input Scenario.
   - Transitions between steps must follow valid model connectivity: an edge can only be traversed if its sourceVertexId matches the current vertex id and its targetVertexId matches the next vertex id.

2. **Guards & Actions Evaluation (Exhaustive Error & Retry Permutations)**
   - Maintain an explicit trace of the Attempt counter across the entire lifecycle of each test case.

3. **Step & Signal Concretization**
   - Identify whether each step is a Vertex or an Edge.
   - Map the CPS signals activated or checked during each step using CoffeeMachine_signals.xml.

4. **Output Constraints**
   - Output only valid XML matching the schema below. Do not include introductory text, explanations, or markdown outside the ```xml ``` tags.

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
        <Assertion>Indicate what outcome is expected, such as a specific failure message, timeout, or cancellation without brewing coffee</Assertion>
      </ExpectedOutcome>
    </TestCase> 
  </TestCases>
</TestSuiteResult>