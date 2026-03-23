# green-ml-lint

**Language:** python
**Source:** http://arxiv.org/abs/2603.18734v1
**Estimated lines:** 250

## Problem

ML codebases contain sustainability anti-patterns (wasteful recomputation, missing caching, unoptimized data loading) that no existing linter detects.

## Solution

Build an AST-based linter that detects nine sustainability anti-patterns in ML Python code identified from production repositories, scoring energy waste potential and suggesting concrete optimizations with code examples.

## Expected Files

["green_ml_lint.py","tactics.py","README.md","test_green_ml_lint.py"]
