---
tag: gateway
author: jay-flowers
category: gotcha
created_at: 2026-12-17T19:29:27Z
identity: gateway-20261217T192927-jay-flowers
tier: draft
as_of: "website@51d2f60c3dd19c02bb89edff90c6a0aa34f2b048"
---

After the sandbox gateway env-var correction to ANTHROPIC_API_KEY=gateway, that variable name carries two meanings in the website docs: the placeholder value `gateway` injected when a cloud provider is detected (gateway mode), and the real direct Anthropic key forwarded when it is not. Pages documenting both modes side by side (devenv-setup.md, reference/sandbox.md) should add a one-sentence pointer to the provider-precedence rule on reference/gateway.md ("Vertex AI is checked first... the more specific provider wins") so readers know which value wins when both are configured.
