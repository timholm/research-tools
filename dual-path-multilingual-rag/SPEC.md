# dual-path-multilingual-rag

**Language:** python
**Source:** http://arxiv.org/abs/2603.19097v1
**Estimated lines:** 270

## Problem

RAG systems collapse on multilingual multi-hop queries because they over-rely on English semantic understanding.

## Solution

Implement DaPT: generate sub-question graphs in parallel for both the source language and English translation, merge them, then use bilingual retrieval-and-answer to solve each sub-question sequentially. Achieves 18% relative improvement on hard multi-hop benchmarks.

## Expected Files

["dapt.py","subquestion_graph.py","bilingual_retriever.py","README.md","test_dapt.py"]
