# NOVA — Product Direction

NOVA is a personal AI assistant built on the Cremind open-source runtime.

## Product goals

- Russian-first conversation experience.
- A single main assistant named NOVA.
- Specialized profiles/agents: ATLAS (analysis), ORBIT (planning), CIPHER (technical work), and SAGE (ideas and risk review).
- Persistent conversation history and long-term memory, with clear user controls.
- A responsive web interface that works well on iPhone and desktop.
- Optional voice input/output and integrations, enabled only when configured.
- Provider flexibility: OpenAI first, with compatible providers/local models available as alternatives.
- Secure sign-in with a persistent session; do not remove authentication or expose tokens.

## Implementation principles

1. Preserve the upstream runtime and its security boundaries wherever possible.
2. Keep NOVA-specific changes isolated and documented.
3. Do not commit API keys, tokens, passwords, private URLs, or user data.
4. Keep optional integrations disabled until explicitly configured.
5. Verify each change with the project's available tests/build checks before calling it complete.
6. Retain the upstream MIT license and attribution.

## Initial adaptation sequence

1. Establish NOVA product identity in the web interface.
2. Configure the default assistant persona and Russian-language instructions.
3. Define the specialist profiles and their responsibilities.
4. Review authentication/session persistence before changing login behavior.
5. Add voice and mobile-specific improvements after the core chat flow is verified.
6. Document deployment and setup for a phone-first workflow.

## Current status

- Base: fork of `cremind-ai/cremind`.
- Custom work branch: `nova-customization`.
- Initial browser title and About-page identity updated.
- Runtime behavior, tests, and deployment have not yet been changed or verified.
