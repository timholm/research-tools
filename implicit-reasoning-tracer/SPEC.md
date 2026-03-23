# implicit-reasoning-tracer

**Language:** python
**Source:** http://arxiv.org/abs/2603.19138v1
**Estimated lines:** 250

## Problem

Multi-pass LLM reasoning produces structured implicit patterns across hundreds of steps, but these are invisible and unstudied.

## Solution

Build a trace analysis tool that extracts and classifies implicit reasoning patterns (early pruning, path lock-in, targeted backtracking, knowledge-guided prioritization) from LLM agent traces. Visualizes temporal roles and measures pattern stability across runs.

## Expected Files

["tracer.py","pattern_classifier.py","visualizer.py","README.md","test_tracer.py"]
