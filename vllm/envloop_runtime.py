"""Capabilities maintained on the frozen upstream Qwen4 baseline."""

UPSTREAM_COMMIT = "fb913c6e1854be2a6cc0f865a18506e027398275"
CAPABILITIES = frozenset({"split_qkv", "lora_prompt_logprobs", "glm_lora"})
