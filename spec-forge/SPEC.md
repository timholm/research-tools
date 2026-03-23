# spec-forge

**Language:** python
**Source:** http://arxiv.org/abs/2603.17193v1
**Estimated lines:** 230

## Problem

Developers never write formal pre/post-conditions, making verification impossible, yet LLMs can generate them from natural language descriptions.

## Solution

Build a CLI that takes function signatures with docstrings and generates formal pre/post-conditions, validated against auto-generated test suites to catch incorrect formalizations before they're used for verification.

## Expected Files

["spec_forge.py","validator.py","README.md","test_spec_forge.py"]
