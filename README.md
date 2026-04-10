<<<<<<< HEAD
# serializability-checker
=======
# Serializability Checker

## Project Overview
This project implements a Serializability Checker for transaction schedules.

It determines whether a given schedule is conflict serializable by:
- Parsing operations
- Detecting conflicts
- Building a dependency graph
- Detecting cycles

## Concept
A schedule is **serializable** if its dependency graph is **acyclic**.

## Features
- Input: Transaction schedule
- Conflict detection
- Dependency graph generation
- Cycle detection
- Final result:
  - Serializable ✅
  - Not Serializable ❌

## Project Structure
src/
parser.py
conflict_detector.py
graph_builder.py
cycle_detector.py
graph_drawer.py
main.py

inputs/
outputs/


## Input Format
Example:

W2(x), W1(x), R3(x), R1(x)


## How to Run


python src/main.py


## Team Members
- Likhith → Parser + Conflict Detection
- Supriya → Graph + Cycle Detection
- Siri → Testing + Documentation
>>>>>>> likhith-parser-conflicts
