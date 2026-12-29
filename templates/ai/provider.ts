export type GenerationEvent =
  | { kind: "text"; delta: string }
  | { kind: "tool"; callId: string; name: string; arguments: unknown }
  | { kind: "usage"; inputTokens: number; outputTokens: number };

export interface Provider {
  generate(request: {
    model: string;
    instructions: string;
    input: string;
    maxOutputTokens: number;
    signal: AbortSignal;
  }): AsyncIterable<GenerationEvent>;
}
