# research-tools

Research and retrieval tools — RAG, scientific code analysis, ideation, formal methods

## Projects

| Project | Description |
|---------|-------------|
| [ai-json-repair](ai-json-repair/) | Local LLM models frequently return malformed JSON with markdown fences, trailing commas, single quotes, unquoted keys... |
| [counterfactual-strategy-test](counterfactual-strategy-test/) | LLMs appear strategic in games but may just be pattern-matching memorized payoff structures rather than genuinely rea... |
| [cross-domain-creativity](cross-domain-creativity/) | LLMs generate more original ideas than humans on average, but no tool systematically applies cross-domain mapping to ... |
| [cross-domain-spark](cross-domain-spark/) | LLMs generate original ideas but lack the creativity boost that humans get from forced cross-domain analogies with se... |
| [dual-path-multilingual-rag](dual-path-multilingual-rag/) | RAG systems collapse on multilingual multi-hop queries because they over-rely on English semantic understanding. |
| [green-ml-lint](green-ml-lint/) | ML codebases contain sustainability anti-patterns (wasteful recomputation, missing caching, unoptimized data loading)... |
| [hypothesis-conditioned-rag](hypothesis-conditioned-rag/) | Standard RAG retrieves topically relevant but decision-irrelevant context, failing to discriminate between answer opt... |
| [implicit-reasoning-tracer](implicit-reasoning-tracer/) | Multi-pass LLM reasoning produces structured implicit patterns across hundreds of steps, but these are invisible and ... |
| [mori-ideation](mori-ideation/) | LLM-based scientific ideation produces surface-level conceptual recombinations without modeling the reasoning from re... |
| [motivation-ideation-engine](motivation-ideation-engine/) | LLM-based scientific ideation produces surface-level concept recombinations lacking technical depth and grounding. |
| [postcondition-formalizer](postcondition-formalizer/) | Formal specifications enable thorough program verification but developers never write them — LLMs could bridge this gap. |
| [scicode-lint](scicode-lint/) | Methodology bugs in scientific Python (data leakage, incorrect cross-validation, missing seeds) produce plausible but... |
| [scicode-methodology-lint](scicode-methodology-lint/) | Scientific Python code contains methodology bugs (data leakage, missing seeds) that traditional linters cannot detect. |
| [spatial-ground](spatial-ground/) | VLMs struggle with complex metric-semantic language queries like 'two meters right of the fridge' that require compos... |
| [spec-forge](spec-forge/) | Developers never write formal pre/post-conditions, making verification impossible, yet LLMs can generate them from na... |

## Stats

- **15 projects** merged into this monorepo
- Each project lives in its own subdirectory with full source code

## License

MIT
