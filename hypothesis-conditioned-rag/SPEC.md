# hypothesis-conditioned-rag

**Language:** python
**Source:** http://arxiv.org/abs/2603.19008v1
**Estimated lines:** 230

## Problem

Standard RAG retrieves topically relevant but decision-irrelevant context, failing to discriminate between answer options.

## Solution

Implement HCQR: given a question and candidate answers, derive a working hypothesis, then rewrite retrieval into three targeted queries — supporting evidence, discriminating evidence, and clue verification. Fuse retrieved context for evidence-oriented generation.

## Expected Files

["hcqr.py","hypothesis_engine.py","README.md","test_hcqr.py"]
