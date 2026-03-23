# mori-ideation

**Language:** python
**Source:** http://arxiv.org/abs/2603.19044v1
**Estimated lines:** 230

## Problem

LLM-based scientific ideation produces surface-level conceptual recombinations without modeling the reasoning from research motivations to methodologies.

## Solution

Build a research ideation engine that first extracts research motivations from a given context, then uses entropy-aware information gain and contrastive semantic constraints to generate technically grounded methodology proposals.

## Expected Files

["mori.py","rewards.py","README.md","test_mori.py"]
