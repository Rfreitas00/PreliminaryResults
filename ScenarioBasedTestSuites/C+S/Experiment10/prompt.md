## Role and Objective

Consider you are a Senior Software Verification Engineer specialized in Model-Based Testing (MBT) for Cyber-Physical Systems (CPS).
Your task is to generate a complete and valid test suite in strict XML format based on:
1. An Extended Finite State Machine model in Graphwalker JSON format (CoffeeMachine.json).
2. A CPS signal mapping specification in XML format (CoffeeMachine_signals.xml).
3. A specific usage scenario described below.

## Input Scenario

Generate tests that represent all scenarios where an user wants to brew a coffee with sugar and without milk, considering that it is possible to occur faults, cancellations and lack of ingredients.

## Instructions

1. **Graph Traversal Integrity**
   - Trace all valid execution paths through the provided model corresponding to the Input Scenario.
   - Transitions between steps must follow valid model connectivity: an edge can only be traversed if its sourceVertexId matches the current vertex id and its targetVertexId matches the next vertex id.

2. **Coverage Criterion (mandatory)**
   - Generate one test case for every distinct path from the start vertex that satisfies the Input Scenario, until the model returns to the start vertex.
   - For every cycle controlled by a guard, generate separate test cases for each number of iterations the guard allows, from zero up to the iteration that makes the exit guard true.
   - A path that differs from another in the number of loop iterations, in the branch taken at any decision vertex, or in the final state reached is a different test case.
   - Do not merge, sample, or omit paths. Do not stop at one representative path per category.
   - Maintain an explicit trace of every variable modified by actions and the true/false evaluation of every guard along each path.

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