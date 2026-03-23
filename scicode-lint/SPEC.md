# scicode-lint

**Language:** python
**Source:** http://arxiv.org/abs/2603.17893v1
**Estimated lines:** 280

## Problem

Methodology bugs in scientific Python (data leakage, incorrect cross-validation, missing seeds) produce plausible but wrong results that traditional linters cannot detect.

## Solution

Build a two-tier linter where frontier LLMs generate detection patterns at build time and a small local model executes them at runtime via AST analysis, catching methodology bugs like preprocessing leakage at 65% precision and 100% recall.

## Expected Files

["scicode_lint.py","patterns.py","README.md","test_scicode_lint.py"]
