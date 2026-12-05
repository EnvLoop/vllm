# EnvLoop runtime

The Qwen4 candidate branch `codex/qwen4-upstream-sync-20261205` merges upstream
`main` at `fb913c6e1854be2a6cc0f865a18506e027398275` and the existing
`env-loop-main` history. It includes the upstream Qwen4 MoE implementation,
Qwen4 renderer, reasoning and tool parsers, and deployment recipes.
It supports independent Q/K/V and legacy fused QKV LoRA adapters for Qwen3.5,
GLM packed projection adapters, and batch token row mapping for GPU prompt
logprobs, including the fixed token scoring path. Conflicting fused and split
adapters fail before packing. Unsupported non-GPU prompt LoRA implementations
fail explicitly rather than silently applying the wrong sampled row mapping.

EnvHub owns runtime image packaging. Qwen4 changes native CUDA and Rust
interfaces relative to v0.33.0, so the old v0.33.0 Python overlay builder cannot
package this candidate. Build the native extensions from the selected upstream
source or use a commit-pinned upstream wheel after verifying that compiled
sources and build requirements match. Keep the fork source, wheel commit,
wheel hash and image digest in the build provenance. Editable installations
must retain their source directory for the entire image lifetime.

Model execution still requires a supported NVIDIA GPU. Package installation,
CPU imports and model registration do not establish GPU execution, accuracy,
LoRA compatibility or performance. Existing deployed images and Runner pins
remain separate from this candidate.

Recipe handoff, model selection, middleware, metrics and checkpoint publication
remain in envloop-recipe. Recipes do not modify the installed engine at startup.
`vllm.envloop_runtime.CAPABILITIES` lets a Recipe reject an incompatible runtime.
