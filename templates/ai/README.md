# Streaming assistant

Follow the parent setup and choose persistence for usage. Copy provider.ts into src/server. Install one SDK with npm install openai or npm install @anthropic-ai/sdk and configure only OPENAI_API_KEY or ANTHROPIC_API_KEY in the server environment. Pin an enabled model via AI_MODEL and implement the interface using that SDK. Start with a fake emitting text then usage.

POST /api/assistant authenticates, checks quotas, selects a versioned prompt and passes request.signal to the adapter. Map events to a ReadableStream with SSE frames and close on cancellation. Render escaped text. For structured responses buffer until final schema validation. Never execute streamed argument fragments.

Reserve worst-case cost atomically per account before sending. Record request ID, model, prompt version, token counts, latency and price version with a unique request key. Reconcile actual cost on completion and flag missing usage for reconciliation. Alert on budget thresholds. Follow integrations/README.md and run evaluations before switching models. Disconnect a test stream and verify upstream cancellation.
