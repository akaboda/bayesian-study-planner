
# Bayesian Study Planner
COSC 329 - Learning Analytics

## Project Overview

This project aims to develop a personalized study planning system using a Bayesian network and a calendar API.

The system will consider:
- Difficulty of at least three course concepts
- Student mastery of each concept
- Days remaining until an exam
- Current student stress level

The Bayesian network will estimate the student's study needs based on these factors.

The system will then use an expected utility calculation to choose between three actions:
1. Schedule an intense 5-hour study session
2. Schedule a light 1-hour review session
3. Schedule a rest day

The selected action will be integrated with a calendar API to help students organize their study schedules.

## Original Project Plan

1. Review the project requirements and identify the main features.
2. Design a Bayesian network with approximately 10 variables or fewer.
3. Handcraft and document the conditional probability tables (CPTs).
4. Implement the Bayesian network in Python using pgmpy.
5. Define at least three study actions and a utility function.
6. Use Bayesian inference and expected utility to select the best action.
7. Integrate the system with a calendar API.
8. Test the system using different student scenarios.
9. Record a video demonstrating the working features.
10. Complete the documentation, report, and final submission.


## Current Project Status

- Project setup: Complete
- GitHub repository setup: Complete
- Bayesian network design: Complete
- Bayesian network implementation: Complete
- Handcrafted CPT implementation: Complete
- Network validation: Complete
- Bayesian inference: Complete
- Study action implementation: Complete
- Utility function: Complete
- Expected utility calculation: Complete
- Automatic action selection: Complete
- Interactive terminal application: Complete
- Calendar integration: Not started
- Testing: In progress
- Video demonstration: Not started
- Final report: Not started


## Known Bugs

No bugs identified yet.

## Bayesian Network Design

The Bayesian network models a student's study needs across three mathematics concepts: Algebra, Calculus, and Statistics.

### Variables

The network contains nine binary variables:

1. Algebra Difficulty: Easy / Hard
2. Algebra Mastery: Low / High
3. Calculus Difficulty: Easy / Hard
4. Calculus Mastery: Low / High
5. Statistics Difficulty: Easy / Hard
6. Statistics Mastery: Low / High
7. Exam Proximity: Soon / Later
8. Stress Level: Low / High
9. Study Need: Low / High

### Network Relationships

Each concept's difficulty directly influences the student's mastery of that concept.

- Algebra Difficulty -> Algebra Mastery
- Calculus Difficulty -> Calculus Mastery
- Statistics Difficulty -> Statistics Mastery

The three mastery variables, exam proximity, and stress level influence the probability of high study need.

### Initial Handcrafted CPT: Algebra Mastery

| Algebra Difficulty | P(Low Mastery) | P(High Mastery) |
|---|---|---|
| Easy | 0.20 | 0.80 |
| Hard | 0.70 | 0.30 |

These probabilities are manually assigned based on the assumption that students are generally more likely to master easier concepts than harder ones. They are illustrative model parameters, not probabilities learned from student data.


### Handcrafted CPT: Calculus Mastery

| Calculus Difficulty | P(Low Mastery) | P(High Mastery) |
|---|---|---|
| Easy | 0.25 | 0.75 |
| Hard | 0.80 | 0.20 |

The probabilities assume that students are more likely to have low mastery when Calculus concepts are difficult.

### Handcrafted CPT: Statistics Mastery

| Statistics Difficulty | P(Low Mastery) | P(High Mastery) |
|---|---|---|
| Easy | 0.15 | 0.85 |
| Hard | 0.65 | 0.35 |

The probabilities assume that students are more likely to master easier Statistics concepts than harder ones.

All CPT values are handcrafted assumptions rather than probabilities learned from real student data.


### Prior Probability: Exam Proximity

Exam proximity is determined by the number of days remaining until the exam.

- Soon: 3 days or fewer
- Later: More than 3 days

| Exam Proximity | Probability |
|---|---|
| Soon | 0.50 |
| Later | 0.50 |

These are neutral prior probabilities. The actual exam proximity will be calculated from the student's exam date.

### Prior Probability: Stress Level

| Stress Level | Probability |
|---|---|
| Low | 0.50 |
| High | 0.50 |

These probabilities are neutral assumptions. The student will provide their current stress level as an input.


### Handcrafted CPT: Study Need

Study Need has five parent variables:
- Algebra Mastery
- Calculus Mastery
- Statistics Mastery
- Exam Proximity
- Stress Level

Because each parent has two possible states, the Study Need CPT contains 32 parent-state combinations.

To generate these probabilities consistently, the following rule is used:

P(High Study Need) = 0.10 + 0.15A + 0.20C + 0.15S + 0.20E + 0.10T

Where:
- A = 1 if Algebra Mastery is Low, otherwise 0
- C = 1 if Calculus Mastery is Low, otherwise 0
- S = 1 if Statistics Mastery is Low, otherwise 0
- E = 1 if Exam Proximity is Soon, otherwise 0
- T = 1 if Stress Level is High, otherwise 0

P(Low Study Need) = 1 - P(High Study Need)

The baseline probability is 0.10. Low mastery, an approaching exam, and high stress increase the probability of high study need.

Calculus receives a slightly higher weight because the model assumes it requires more preparation.

All probability values are handcrafted assumptions for demonstration purposes. The model is not trained on real student data.

The full 32-column CPT is generated programmatically in `bayesian_model.py` using Python's `itertools.product`. Each conditional probability distribution sums to 1, and the Bayesian network successfully passes `model.check_model()` validation.


### Prior Probabilities: Concept Difficulty

The three concept difficulty variables are root nodes in the Bayesian network and therefore require prior probability distributions.

| Concept | P(Easy) | P(Hard) |
|---|---|---|
| Algebra | 0.60 | 0.40 |
| Calculus | 0.30 | 0.70 |
| Statistics | 0.50 | 0.50 |

These probabilities are handcrafted assumptions for a fictional mathematics course.

Calculus is assumed to be more difficult on average than Algebra and Statistics. The values are not based on empirical student data.

When concept difficulty is provided as an observation, the model uses that information during inference.


## Project File Structure

- `bayesian_model.py`: Defines the Bayesian network,
  handcrafted CPTs, and network validation.

- `inference.py`: Performs Bayesian inference using
  VariableElimination and contains seven test scenarios.

- `utility.py`: Defines study actions, outcome probabilities,
  expected utility calculations, and action selection.

- `main.py`: Collects student inputs and displays personalized
  study recommendations.

- `README.md`: Documents project design, implementation,
  testing, limitations, and progress.

- `.gitignore`: Excludes virtual environments, temporary
  files, and sensitive configuration files.

Additional files will be documented as they are created.

## Initial Validation

The Bayesian network was implemented using pgmpy.

Initial validation confirmed:
- All 9 variables were created.
- All 8 directed relationships were defined.
- All 9 variables have probability distributions.
- The Study Need CPT contains 32 parent-state combinations.
- `model.check_model()` returned True.

These checks confirm that the network is structurally and probabilistically valid. They do not yet establish that its predictions are accurate or that it behaves as intended in different student scenarios.


Bayesian inference has been implemented using pgmpy's VariableElimination algorithm. Seven student scenarios have been created to evaluate how different levels of mastery, concept difficulty, exam proximity, and stress affect the probability of high study need.


## Decision-Making System

The system uses expected utility to select the most beneficial
study action based on the student's inferred study need and
current stress level.

### Available Actions

| Action | Duration |
|---|---|
| Intensive Study | 5 hours |
| Light Review | 1 hour |
| Rest Day | 0 hours |

### Probability of Exam Success

| Action | Low Study Need | High Study Need |
|---|---|---|
| Intensive Study | 0.95 | 0.85 |
| Light Review | 0.90 | 0.60 |
| Rest Day | 0.85 | 0.30 |

Intensive studying is assumed to improve exam preparation,
particularly for students with high study needs.

Students with low study needs are assumed to have a higher
probability of success even when studying less.

### Probability of High Stress After an Action

| Action | Currently Low Stress | Currently High Stress |
|---|---|---|
| Intensive Study | 0.40 | 0.90 |
| Light Review | 0.15 | 0.45 |
| Rest Day | 0.05 | 0.15 |

Intensive studying is assumed to increase the likelihood of
high stress, while resting is assumed to support stress recovery.

These probabilities are handcrafted assumptions and are not
derived from empirical student data.

### Utility Function

The utility function assigns the following values:

- Exam success: +100
- Exam failure: 0
- High stress: -50
- Low stress: 0

Expected utility is calculated as:

EU(action) = 100 * P(Exam Success | action, evidence)
             - 50 * P(High Stress | action, evidence)

The probability of exam success is calculated by weighting
the action-specific success probabilities using the Bayesian
network's inferred study need distribution.

The probability of high stress is calculated using the
student's current stress distribution and the action-specific
stress probabilities.

The action with the highest expected utility is selected.

The utility weights reflect a design choice that prioritizes
exam success while assigning a meaningful penalty to stress.

## Scenario Testing

Seven scenarios were tested using Bayesian inference and
expected utility.

| Scenario | P(High Study Need) | Recommended Action | Expected Utility |
|---|---|---|---|
| Struggling student | 0.7370 | Light Review | 45.39 |
| Well-prepared student | 0.1000 | Light Review | 79.50 |
| Exam approaching | 0.3000 | Light Review | 73.50 |
| Low mastery in all subjects | 0.6000 | Intensive Study | 69.00 |
| High stress | 0.2000 | Rest Day | 66.50 |
| Difficult concepts | 0.7625 | Light Review | 44.62 |
| Easy concepts | 0.2025 | Light Review | 76.42 |

All seven scenarios executed successfully.

All inferred study need probability distributions summed to 1.

All three study actions were recommended under different
student circumstances.

## Interactive Application

The main.py file allows students to enter:

- Difficulty of each mathematics concept
- Mastery of each concept
- Current stress level
- Exam date

Students may select Unknown for mastery, allowing the
Bayesian network to infer mastery from concept difficulty.

Exam proximity is automatically calculated from the exam date.

The application displays:

- Days remaining until the exam
- Inferred study need probabilities
- Estimated exam success for each action
- Estimated high stress for each action
- Expected utility for each action
- Recommended action and study duration

## Running the Application

Run the interactive application:

    python main.py

Run Bayesian inference scenario tests:

    python inference.py

Run expected utility scenario tests:

    python utility.py

Validate the Bayesian network:

    python bayesian_model.py

## Model Limitations

- Probability values are handcrafted rather than learned
  from real student data.
- Utility weights reflect subjective design assumptions.
- Mastery, difficulty, stress, and study need are represented
  using binary states.
- Exam proximity is simplified into two categories.
- The model recommends a single study action rather than
  optimizing an entire multi-day study plan.
- Successful execution does not establish real-world
  predictive accuracy.
- Calendar integration has not yet been implemented.
