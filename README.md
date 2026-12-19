# TheRouter API examples

Start with an OpenAI-compatible request to [TheRouter.ai](https://therouter.ai/), a gateway for using models from multiple providers through one API. Run a model request or export recent public gateway measurements. See the [documentation](https://therouter.ai/docs/quickstart/?utm_source=github&utm_medium=referral&utm_campaign=therouter_integration_examples_20261210) for current model IDs and setup.

## Send your first request

1. [Create an account and API key](https://dashboard.therouter.ai/register?utm_source=github&utm_medium=referral&utm_campaign=therouter_integration_examples_20261210).
2. Set the key in your shell. Keep it out of source control and shared logs.

   ```sh
   export THEROUTER_API_KEY="your-api-key"
   ```

3. Run a request with a model available to your account. Requests may incur charges; check the [model catalog and pricing](https://therouter.ai/models/) first.

   ```sh
   curl https://api.therouter.ai/v1/chat/completions \
     -H "Authorization: Bearer $THEROUTER_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "anthropic/claude-sonnet-4.5",
       "messages": [{"role": "user", "content": "Explain what this API does in one sentence."}]
     }'
   ```

A successful response contains an assistant message in `choices`. If a model is unavailable or returns an error, check your key, balance and the [current model catalog](https://therouter.ai/models/) before trying another model.

### Check browser CORS

The Chat Completions endpoint supports cross-origin preflight for `POST` requests with `Authorization` and `Content-Type`. Check the current policy without an API key.

```sh
curl -i -X OPTIONS https://api.therouter.ai/v1/chat/completions \
  -H 'Origin: https://example.org' \
  -H 'Access-Control-Request-Method: POST' \
  -H 'Access-Control-Request-Headers: authorization,content-type'
```

Expect HTTP 204, an allowed origin matching the request origin, and both requested headers in `Access-Control-Allow-Headers`. Keep the workspace key on your backend when building a browser app.

## Export public LLM benchmarks

The public snapshot contains model success rates, average time to first token, average latency, output tokens per second, and sample-size ranges measured on TheRouter production traffic. The snapshot's UTC timestamp and `window_days` define the observation period.

With Python 3, export the current snapshot. This runs a read-only request and requires no key.

```sh
python3 public_benchmarks.py > therouter-benchmarks.csv
```

To share a reproducible example, save the JSON and export that same snapshot later.

```sh
curl --fail --silent --show-error https://api.therouter.ai/v1/public/benchmarks \
  --output therouter-benchmarks.json
python3 public_benchmarks.py therouter-benchmarks.json > therouter-benchmarks.csv
```

Sample ranges are broad for privacy. Blank timing cells mean the snapshot has no eligible timing measurement for that field. Production workloads differ by model and over time, so use these measurements as a starting point for your own workload test.

- [Browse the live table and methodology](https://therouter.ai/benchmarks/)
- [Connect your own provider key](https://therouter.ai/docs/guides/overview/auth/byok/?utm_source=github&utm_medium=referral&utm_campaign=therouter_benchmark_examples_20261206#verify-your-first-byok-request)

## Send a chat request with AIPlug

[AIPlug 0.2.4](https://github.com/mgks/aiplug/releases/tag/v0.2.4) includes the `therouter` transport. With Node.js 20 or newer and `THEROUTER_API_KEY` set, run:

```sh
npm install --no-save aiplug@0.2.4
node aiplug_quickstart.mjs
```

The example sends one request to `openai/gpt-4o-mini` and prints the reply. To use another chat model, pass its exact [TheRouter model ID](https://therouter.ai/models/) as the first argument. Model usage is billed according to your account and route.

## Send Python chat requests with any-llm

Install the tested SDK and set `THEROUTER_API_KEY` as above.

```sh
python -m pip install any-llm-sdk==1.58.0
python any_llm_quickstart.py
```

The example uses any-llm's custom OpenAI-compatible client. It checks the authenticated model catalog, then sends one standard request and one streaming request using `openai/gpt-4o-mini`. To select another model, pass its exact catalog ID as the first argument. Chat requests use your account balance.

## Load a gateway from a Pydantic AI AgentSpec

Set `THEROUTER_API_KEY` to a workspace API key. See the
[TheRouter quickstart](https://therouter.ai/docs/quickstart/?utm_source=github&utm_medium=referral&utm_campaign=therouter_pydantic_agentspec_20261217)
to get a key and check available models. Run these commands from the examples checkout.

```sh
python -m pip install 'pydantic-ai-slim[openai,spec]==2.82.0'
python pydantic_agent_spec.py
```

The runner loads [pydantic_agent.yaml](pydantic_agent.yaml) with `Agent.from_file()`
and sends a short Chat Completions prompt to `openai/gpt-4o-mini`. Expect a short
confirmation such as `OK`. The spec stores the environment variable name and
Pydantic AI reads the key when it builds the provider. Usage follows your
account's billing. See the [Pydantic AI AgentSpec reference](https://pydantic.dev/docs/ai/core-concepts/agent-spec/).

## Add a LibreChat custom endpoint

Set `THEROUTER_API_KEY` in your LibreChat environment and add the `endpoints.custom` entry in [librechat-therouter.yaml](librechat-therouter.yaml) to your current configuration. Restart LibreChat and choose **TheRouter**. The starter model IDs are `openai/gpt-4o-mini` and `anthropic/claude-haiku-4.5`. Title and summary generation are disabled in the example.

Use `apiKey: "user_provided"` if each LibreChat user should enter their own **TheRouter API key**. To route through your own upstream provider account, [add and verify a provider key in TheRouter](https://therouter.ai/docs/guides/overview/auth/byok/?utm_source=github&utm_medium=referral&utm_campaign=therouter_integration_examples_20261210#verify-your-first-byok-request). See the [LibreChat custom endpoint guide](https://www.librechat.ai/docs/quick_start/custom_endpoints) for LibreChat settings.

## Check a custom provider with GitHub Copilot CLI

With [Copilot CLI 1.0.127](https://github.com/github/copilot-cli/releases/tag/v1.0.127)
installed, set `THEROUTER_API_KEY` to a
[TheRouter workspace API key](https://dashboard.therouter.ai/register?utm_source=github&utm_medium=referral&utm_campaign=therouter_copilot_cli_20261216).
Run this from the examples checkout.

```sh
sh copilot_first_request.sh
```

Expect `OK`. The script uses a temporary working directory and CLI configuration,
sends a short prompt to the live provider and skips GitHub sign-in. Model usage follows
your account's billing. Supply an exact model ID as the first argument to test another
compatible chat model. See the [manual setup](https://therouter.ai/docs/guides/guides/coding-tools/?utm_source=github&utm_medium=referral&utm_campaign=therouter_copilot_cli_20261216#github-copilot-cli).

## Run a first request in goose

This custom provider was tested with [goose CLI 1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0).
Set `THEROUTER_API_KEY` to a
[TheRouter workspace API key](https://dashboard.therouter.ai/register?utm_source=github&utm_medium=referral&utm_campaign=therouter_goose_20261219).
The [provider JSON](goose-therouter.json) contains the variable name and a starter model, with no credentials.

On macOS or Linux, from the examples checkout:

```sh
mkdir -p ~/.config/goose/custom_providers
cp -i goose-therouter.json ~/.config/goose/custom_providers/custom_therouter.json
goose run --provider custom_therouter --model openai/gpt-4o-mini \
  --no-profile --no-session --max-turns 1 --quiet --text 'Reply with exactly OK.'
```

Expect a short confirmation such as `OK`. The command makes one streaming chat
request without loading your configured extensions or resuming a session.
goose's custom OpenAI-compatible JSON takes the full Chat Completions URL
(`https://api.therouter.ai/v1/chat/completions`). Add another chat model to the
JSON using its exact [catalog ID](https://therouter.ai/models/) and its context
limit. Requests follow your workspace's billing. For Windows and other setup
methods, see [goose's custom provider instructions](https://github.com/aaif-goose/goose/blob/v1.64.0/documentation/docs/getting-started/providers.md#configure-custom-provider).

## Check a custom gateway in n8n

Import [the workflow JSON](n8n-custom-endpoint-check.json) into n8n. The example
uses the built-in [Custom Model Endpoint](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-langchain.custommodelendpoint)
node in Chat Completions mode, verified in n8n 3.6.8.

1. Open **Check Chat Completions** and create a **Custom Model Endpoint** credential.
2. Set the base URL to `https://api.therouter.ai/v1`, select **Bearer Token**,
   and enter your [TheRouter workspace API key](https://dashboard.therouter.ai/register?utm_source=github&utm_medium=referral&utm_campaign=therouter_n8n_20261219).
3. Run the workflow manually. Look for `OK` in `text`, and inspect
   `response.usage` for usage reported on that request.

The workflow starts inactive, contains no credential, and sends one metered
request per manual run to `openai/gpt-4o-mini`. It uses a short output cap and
leaves n8n context headers off. To check a different route, change the model ID
in the node. Use the base URL ending in `/v1` because n8n appends
`/chat/completions`.

## AI coding tools

- [Claude Code integration](https://therouter.ai/docs/guides/guides/claude-code-integration/)
- [Cursor and other coding tools](https://therouter.ai/docs/quickstart/)
- [API reference and quickstart](https://therouter.ai/docs/quickstart/)

The example uses the OpenAI-compatible Chat Completions endpoint. Coding clients may use different API protocols and configuration options; follow the guide for your specific client.
