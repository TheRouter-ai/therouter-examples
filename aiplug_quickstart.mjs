import { loadTransport } from "aiplug";

const apiKey = process.env.THEROUTER_API_KEY;
if (!apiKey) {
  console.error("Set THEROUTER_API_KEY before running this example.");
  process.exit(1);
}

const model = process.argv[2] ?? "openai/gpt-4o-mini";
const { transport } = await loadTransport("therouter", {
  transport: "therouter",
  apiKey,
  model,
});

const response = await transport.chat(
  {
    model,
    messages: [{ role: "user", content: "Reply with the word pong." }],
    maxTokens: 16,
  },
  AbortSignal.timeout(20_000),
);

console.log(response.message.content);
