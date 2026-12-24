# Playbook: From an on-screen warning to getting back to work

## 1. What you'll set up

A way to understand why a request was stopped, decide what to do, and know when it happens again.

```mermaid
flowchart LR
  A[Warning or model switch] --> B[Identify the topic]
  B --> C[Check what else was read]
  C --> D{Does the topic fall under the filter?}
  D -->|image or copy of the reasoning| H[Edit or start over without it]
  H --> G
  D -->|no| E[Clarify the prompt and resend it]
  D -->|yes| F[Use an older model or complete verification]
  E --> G[Count and log]
  F --> G
```

## 2. Before you start

- A Claude account. For Step 3, you’ll need Claude Code already in use on this computer, Python 3.9+, and Git.
- The kit is free. Tested on Linux with Python 3.12 on December 23, 2026.

## 3. Final folder structure

```
claude-te-barrou/
├── kit/
│   ├── por-que-barrou.md          topic, reason, and where to go next
│   ├── o-que-fazer.md             official options
│   ├── leia-o-pedido-inteiro.md   five cases and the detail that mattered in each
│   ├── regras-para-o-agente.md    three rules to paste
│   ├── para-quem-usa-api.md       systems that use the API
│   └── conta_bloqueios.py         the counter
├── testes/                        three files and rodar.sh
├── FONTES.md                      official pages
└── guia/                          the project page
```

## 4. Steps

### Step 1 · Choose how model switching works — 🧠 you
In Claude: Settings > Capabilities > Switch models when a message is flagged. In Claude Code: `/config`.
Check that you know whether the conversation switches models automatically or pauses to ask you.

### Step 2 · Download and test — 🧠 you
```bash
git clone https://github.com/inematds/claude-te-barrou && cd claude-te-barrou
bash testes/rodar.sh
```
Check that `OK` appears three times.

### Step 3 · Run the counter — ⚙️ program
```bash
python3 kit/conta_bloqueios.py --dias 7
```
Check that `Respostas por modelo` (Responses by model) lists the models you use. If the list is empty, the folder or date range is wrong, so the zero warning count is unreliable.

### Step 4 · Add the rules to your project — 🧠 you
Copy the block from [regras-para-o-agente.md](kit/regras-para-o-agente.md) (in Portuguese) into `CLAUDE.md` or `AGENTS.md`.
To check, start a new session and ask, “What do you do if a filter stops a step?”

### Step 5 · Handle refusals in your API integration (if you have one) — 🧠 you
Follow the checklist in [para-quem-usa-api.md](kit/para-quem-usa-api.md) (in Portuguese).
Check that your log records a test response with `stop_reason: "refusal"` as a refusal instead of a success.

### Build the counter with your AI (optional) — 🤖 Claude Code or Codex
```
Create conta_bloqueios.py: a single file, Python 3.9+, standard library only, read-only, no internet access.
Read the .jsonl files in ~/.claude/projects and count sessions, responses by model (unique message.id values
on type=assistant lines), and filter warnings (only on error lines or lines with stop_reason "refusal",
never when the phrase is quoted in a conversation). Count switches to an older model separately when
there is no /model command in between, and note that the cause is uncertain. Ignore helper agents in the
comparison. Never print conversation contents.
Write tests with sample cases: a match, no match, an automatic switch, a manual switch, and a quoted phrase.
```

## 5. Monitor

To run it every Monday at 9 a.m., add this line in `crontab -e` (suggested schedule, untested):
```
0 9 * * 1 cd <KIT_FOLDER> && python3 kit/conta_bloqueios.py --dias 7 >> <KIT_FOLDER>/semana.log 2>&1
```
To stop it, delete the line.

## 6. Troubleshooting

| What you see | What to do |
|---|---|
| `Não achei a pasta de registros` (I couldn't find the log folder) | Use `--pasta` or check whether you use Claude Code on this computer. |
| `nenhuma` (none) under responses by model | Increase `--dias`. |
| Many “possible switches” | Check whether you reopen conversations in a different model. The program can’t tell what caused the switch. |
| Zero warnings even though you saw one | The log format may have changed. Open an issue and leave out the conversation. |

## 7. Next steps

- Check the [official page](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-models) from time to time. The company says it plans to relax the filters.
