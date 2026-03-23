# scicode-methodology-lint

**Language:** python
**Source:** http://arxiv.org/abs/2603.17893v1
**Estimated lines:** 280

## Problem

Scientific Python code contains methodology bugs (data leakage, missing seeds) that traditional linters cannot detect.

## Solution

A two-tier linter: use a frontier LLM at build time to generate AST-matching patterns for common ML methodology bugs, then a small local model at runtime to scan notebooks and scripts. Patterns cover preprocessing leakage, incorrect cross-validation, and missing random seeds.

## Expected Files

["scicode_lint.py","patterns.py","scanner.py","README.md","test_lint.py"]
