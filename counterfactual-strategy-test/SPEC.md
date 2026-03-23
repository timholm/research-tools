# counterfactual-strategy-test

**Language:** python
**Source:** http://arxiv.org/abs/2603.19167v1
**Estimated lines:** 230

## Problem

LLMs appear strategic in games but may just be pattern-matching memorized payoff structures rather than genuinely reasoning.

## Solution

Build a framework that generates counterfactual variants of canonical games (altered payoffs, renamed actions) and evaluates LLMs across both default and counterfactual versions. Measures incentive sensitivity, structural generalization, and true strategic reasoning capability.

## Expected Files

["strategy_tester.py","game_generator.py","evaluator.py","README.md","test_strategy.py"]
