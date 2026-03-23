# ai-json-repair

**Language:** python
**Source:** https://www.reddit.com/r/LocalLLaMA/comments/1s0nfuz/small_npm_package_for_parsing_malformed_json_from/
**Estimated lines:** 150

## Problem

Local LLM models frequently return malformed JSON with markdown fences, trailing commas, single quotes, unquoted keys, and surrounding text that standard parsers reject.

## Solution

A Python library with a single repair function that applies cascading recovery passes including markdown extraction, bracket matching, quote normalization, comment stripping, and trailing comma removal.

## Expected Files

["ai_json_repair.py","test_repair.py","README.md"]
