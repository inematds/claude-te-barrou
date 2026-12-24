# Claude te Barrou

[![Did Claude stop your request? Find out why and get back to work](guia/assets/banner-en.jpg)](https://inematds.github.io/claude-te-barrou/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Did Claude stop an ordinary request or switch models halfway through a conversation? This free kit helps you figure out what happened in minutes and find a way to keep working. It’s for people who use Claude at work and don’t have a technical background. It includes a table to help you identify the cause, official options for moving forward, and a program that counts how often this has happened in your Claude Code sessions. You can read the kit as is. The program requires Python 3.9 or later. The kit does not teach you how to bypass the filter.

## 📖 User guide

Full guide: **https://inematds.github.io/claude-te-barrou/guia/en/** · Build it from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)** · Sources: **[FONTES.md](FONTES.md)** (in Portuguese)

## The kit

| File | What it’s for |
|---|---|
| [por-que-barrou.md](kit/por-que-barrou.md) (in Portuguese) | identify the topic and the reason |
| [o-que-fazer.md](kit/o-que-fazer.md) (in Portuguese) | choose how to proceed |
| [leia-o-pedido-inteiro.md](kit/leia-o-pedido-inteiro.md) (in Portuguese) | five widely shared cases and the detail that mattered in each |
| [regras-para-o-agente.md](kit/regras-para-o-agente.md) (in Portuguese) | give your agent three rules for letting you know when work stops |
| [para-quem-usa-api.md](kit/para-quem-usa-api.md) (in Portuguese) | understand refusals with HTTP 200 responses, model switches, logging, and costs |
| [conta_bloqueios.py](kit/conta_bloqueios.py) (in Portuguese) | count warnings and model switches in Claude Code |

## Ask your AI to walk you through it

```
Read the repository at https://github.com/inematds/claude-te-barrou (the README and the kit folder).
Claude stopped one of my requests or switched models. Help me understand what happened and how to keep going, using plain language:
1. Remind me to remove names, personal information, and secrets. Then ask me for the warning I saw, the name of the model that responded, and a summary of the prompt.
2. Find the topic in the table in por-que-barrou.md and tell me the likely reason. Make clear that it’s an estimate.
3. Ask me what files, memory, or search results were used in the conversation.
4. Show me the official options in o-que-fazer.md that apply to my case and recommend one.
5. If I use Claude Code, ask for permission to run conta_bloqueios.py and explain the result.
Don’t help me disguise or split up the prompt to bypass the filter. Ask for my approval before changing any settings.
```

---

## Technical setup

You run a single file on your computer, `conta_bloqueios.py`. It uses the Python 3.9+ standard library and runs offline. It makes no AI calls, changes nothing, and never prints the contents of your conversations. It was tested on Linux with Python 3.12 on December 23, 2026. Mac and Windows were not tested.

```bash
git clone https://github.com/inematds/claude-te-barrou
cd claude-te-barrou
bash testes/rodar.sh
python3 kit/conta_bloqueios.py --dias 7
```

| Option | What it does |
|---|---|
| `--dias 30` | changes the time range (default is 7 days, `0` includes all records) |
| `--desde 2026-12-21T22:30`, `--ate …` | sets an exact time range in your computer’s local time |
| `--json` | formats the output for another program |
| `--pasta <folder>` | uses a different log folder (defaults to `~/.claude/projects` or `CLAUDE_CONFIG_DIR`) |

### What each line means

- **Respostas por modelo (Responses by model):** lists conversation responses separately from subagent responses. Subagent responses don’t count as sessions or as possible switches. If any filter warnings or logged switches came from subagents, the total says how many, as in `(1 de agentes auxiliares)` (1 from subagents); in the list of switches, the line ends with `(agente auxiliar)` (subagent).
- **Avisos do filtro (Filter warnings):** counts errors Claude Code logged with “safeguards flagged” or responses with `stop_reason: "refusal"`. Quoting the phrase in a regular conversation won’t increment the count.
- **Trocas registradas (Logged model switches):** Claude Code recorded a switch triggered by the filter (`model_refusal_fallback`, an event documented in the Agent SDK). We couldn’t confirm whether Claude Code also writes that event to the log file.
- **Respostas de outro modelo (Responses from a different model):** one model received the prompt and another returned the response.
- **Possíveis trocas (Possible model switches):** the conversation switched to an older model without a `/model` command in between. **Several things could explain this:** the filter, the model being unavailable, or the conversation being reopened with a different model.

### Limitations

- The program reads logs from this computer only. Web and mobile conversations are outside its scope, and Claude Code deletes old logs. Automated sessions started with `--no-session-persistence` leave no log, so they aren’t counted either.
- We found no actual filter warnings on this machine. We tested detection using only simulated cases based on the documentation and the program’s own text.
- The 31 tests cover detection when a warning is present, false positives, automatic switches, manual switches, quoted warnings, subagents, resumed sessions, time ranges, malformed files, privacy, and the API function.

## The process from start to finish

1. 🧠 **You** read the warning and the name of the model that responded.
2. 🧠 **You** find the topic in `kit/por-que-barrou.md`.
3. 🧠 **You** choose how to proceed in `kit/o-que-fazer.md`.
4. ⚙️ **The program** counts warnings and model switches with `python3 kit/conta_bloqueios.py --dias 7`.
5. 🧠 **You** paste the rules from `kit/regras-para-o-agente.md` into your project if you use an agent.
6. 🧠 **System maintainers** follow `kit/para-quem-usa-api.md`.

None of these steps uses AI. If you paste the prompt above into your AI tool, it counts toward your plan’s usage limit.

## What we measured

From 10:30 p.m. on December 21, 2026, to 10:12 p.m. on December 23, 2026, on one INEMA machine, we recorded **6,232 responses from Opus 5.6, with 0 filter warnings and 0 switches to an older model**. Of those, 5,313 were responses across 563 sessions and 919 came from subagents Claude Code starts to divide up the work. For comparison, the program found 21 other warnings and errors over the same period and the one manual switch made with `/model`. Each response and each error count once, even when resuming a conversation copies the log entry. The data covers coding and content work on one machine. **The sample is too narrow to generalize**, and it gives no insight into what people working in biology, mathematics, or security experience. Some automated tasks on that machine run without saving a log and were not counted.

## See also

- What if your entire account is blocked? For help with that, see [AI Plan B](https://github.com/inematds/plano-b-da-ia/blob/main/README.en.md).

Independent project with no affiliation with Anthropic. MIT license.
