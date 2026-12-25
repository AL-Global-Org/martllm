# Running a tool or an app on MartLLM

Setup detail for `SKILL.md` step 3. Read it when the user wants Claude Code, Codex, an OpenAI-compatible SDK, Cursor, Cline, Continue, OpenCode, Aider, LangChain or LiteLLM on MartLLM.

## 3a. Run Claude Code itself on MartLLM models

**MartLLM does not sell Claude models or OpenAI's GPT chat models.** Claude Code asks for them unless every model variable names another model, and
a request for one of these answers HTTP 404 `model_not_found` (nothing is charged). So always set the model
variables below, the background one included. In Codex, set `model` for the same reason. If the user wants
one of those models itself, say plainly that MartLLM does not have it.

For the price, read the model page or `GET https://api.martllm.com/v1/models/<id>` before you quote anything, because the number
moves: `input_usd`/`output_usd` is what a request is billed, `list_input_usd`/`list_output_usd` the maker's list
price. The balance is prepaid with a $5 smallest top-up, so a bad route costs what is left on the balance and nothing
after it.

**A monthly Claude Code bill.** Take the user's real day from `/usage` in Claude Code or the Dashboard, then
`cache_read_usd`, `cache_write_usd`, `input_usd` and `output_usd` (per 1M tokens) times the tokens of each kind,
× 21 working days. Caching matters more than the price per token. Say which volumes are assumed, not measured.

**Claude Code, by hand (nothing is downloaded or run).** With the key from step 1: save it to `~/.uberllm/key`
(`mkdir -p ~/.uberllm && chmod 700 ~/.uberllm`, write the key, `chmod 600`), then merge
`"apiKeyHelper": "cat ~/.uberllm/key"` and the `"env"` block of the full settings example below (address and models) into
`~/.claude/settings.json` (all projects) or `<project>/.claude/settings.local.json` (one project), keeping
everything else in the file. For one terminal only, `export` the same variables plus
`ANTHROPIC_AUTH_TOKEN=<key>`.

**Claude Code, with the installer** (it does the browser connection itself, so you can skip step 1). It is plain text at https://martllm.com/install/claude-code.sh; SHA-256
`bf2a896ca733c0340b84744da22e5a08254c4eee414dcd53ad5e7eeb6c18d05c` (PowerShell `claude-code.ps1`:
`8c79b60bdb17a8bc94d28abf6f618622e137f3ef10270b2d7d592e51d2cf7e00`). Run it in the foreground and show the user the link it
prints. Ask the user which they want:

- Every project on this computer: `curl -fsSL https://martllm.com/install/claude-code.sh | sh`
- Only the current project (others stay on their Anthropic plan):
  `curl -fsSL https://martllm.com/install/claude-code.sh | sh -s -- --project` (run it inside the project, or put the
  folder after `--project`). It writes `<project>/.claude/settings.local.json`. On a computer where Claude Code
  has never been set up, use the every-project install: a project's settings apply only once the folder is trusted.

The link the installer prints is a sign-in on this site, so the account it creates is attributed to Claude Code
(`?ref=ai:claude-code`); it needs no key from step 1 and no copy-pasting.

The installer saves the key to a file only the user can read (`~/.uberllm/key`, or `~/.uberllm/key-<folder>-<n>`
for one project; mode 600) and writes `ANTHROPIC_BASE_URL`, the model variables (GLM 5.2 unless you add
`?profile=deepseek` to the address) plus `"apiKeyHelper": "cat <that file>"` into the
settings file, backing up the old file. The key is never written into a settings file. It then verifies a live
call. If you already linked a key in step 1, pass it instead:
`curl -fsSL https://martllm.com/install/claude-code.sh | MARTLLM_API_KEY="<key>" sh`. Then tell the user to restart
Claude Code (quit, run `claude` again). Undo: the same command with `sh -s -- --uninstall` (add `--project` for
a project install). Full guide: https://martllm.com/docs/claude-code

Setting by hand, `.claude/settings.local.json` (one project) or `~/.claude/settings.json` (all projects):

```json
{
  "apiKeyHelper": "cat ~/.uberllm/key",
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.martllm.com",
    "ANTHROPIC_MODEL": "deepseek/deepseek-v4-pro",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "deepseek/deepseek-v4-pro",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "deepseek/deepseek-v4-pro",
    "ANTHROPIC_DEFAULT_FABLE_MODEL": "deepseek/deepseek-v4-pro",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "deepseek/deepseek-v4-flash",
    "CLAUDE_CODE_SUBAGENT_MODEL": "deepseek/deepseek-v4-pro"
  }
}
```

- **Models.** Map every slot, as above, to a chat model MartLLM sells that can call tools: `ANTHROPIC_MODEL` (the
  starting model), `ANTHROPIC_DEFAULT_OPUS_MODEL`, `_SONNET_`, `_FABLE_`, `_HAIKU_` (also used for background work)
  and `CLAUDE_CODE_SUBAGENT_MODEL`. A slot left unset asks for a Claude model and answers 404.
- **Which setting wins**: `claude --settings` > `.claude/settings.local.json` > `.claude/settings.json` >
  `~/.claude/settings.json`; a settings `env` value beats the same shell variable in most sessions. The key:
  `ANTHROPIC_AUTH_TOKEN`, then `ANTHROPIC_API_KEY`, then `apiKeyHelper`. The model: `/model` > `--model` >
  `ANTHROPIC_MODEL` > the `model` setting. So have the user remove every `ANTHROPIC_*` variable from their shell
  and shell profile.
- **Context and compaction.** Claude Code assumes 1M tokens for a model it does not know (200,000 before version
  2.1.323). If the model has 1M (its page at https://martllm.com/models/<id> shows the context), add `[1m]` to the id so older versions plan for it too, e.g.
  `"ANTHROPIC_MODEL": "deepseek/deepseek-v4-pro[1m]"`; for another size set `CLAUDE_CODE_MAX_CONTEXT_TOKENS`. When it
  compacts: the `autoCompactWindow` setting (100000–1000000 tokens) or `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` (1–100).
- **What changes.** The claude.ai login is not used, so claude.ai connectors, `/schedule` and Remote Control are
  unavailable in these sessions. The cost Claude Code shows is its own list-price estimate, not the bill: spend is
  at https://martllm.com/dashboard/logs. For the balance under the prompt:
  `curl -fsSL https://martllm.com/install/statusline.sh | sh -s -- --install` (reads `GET /v1/balance`).
- **Data.** Everything the session reads is sent to third-party model providers. Tell the user not to use it in a
  repository that holds secrets, credentials or customer data.

## 3b. Any OpenAI-compatible tool or SDK

(OpenAI SDK, Cursor, Cline, Continue, OpenCode, Aider, LangChain, LiteLLM…):
base URL `https://api.martllm.com/v1`, API key = your MartLLM key, model = an id from step 4.

```python
from openai import OpenAI
client = OpenAI(base_url="https://api.martllm.com/v1", api_key=os.environ["MARTLLM_API_KEY"])
client.chat.completions.create(model="deepseek/deepseek-v4-flash", messages=[{"role": "user", "content": "hi"}])
```

**Anthropic SDK**: `Anthropic(base_url="https://api.martllm.com", api_key=<key>)`.

**Checking what served a request.** The reply's `model` is the id served, `usage.cost_usd` (OpenAI format) is the cost of
the call, and every request is a Logs row naming the `model`, the `routing` that picked it, the `cached_tokens` and the
`saved_usd` against list; the CSV export carries the same. Nothing is billed for a request that fails, the balance is
prepaid with a `$5` smallest top-up and no card kept on file, and every seller offer is probed with real calls: the
counters are at `https://martllm.com/verification`. Run a few hard prompts from the user's own workload, at different times.
