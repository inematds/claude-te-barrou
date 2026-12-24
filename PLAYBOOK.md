# Playbook: do aviso na tela ao trabalho andando

## 1. O que você vai montar

Um jeito de entender o bloqueio, escolher a saída e saber quando acontecer de novo.

```mermaid
flowchart LR
  A[Aviso ou outro modelo] --> B[Achar o assunto]
  B --> C[Ver o que mais foi lido]
  C --> D{É da área filtrada?}
  D -->|imagem ou cópia do raciocínio| H[Editar ou recomeçar sem isso]
  H --> G
  D -->|não| E[Explicar melhor e reenviar]
  D -->|sim| F[Modelo mais antigo ou verificação]
  E --> G[Contar e registrar]
  F --> G
```

## 2. Antes de começar

- Uma conta do Claude. Para o passo 3, o Claude Code já usado neste computador, Python 3.9+ e git.
- Custo do kit: zero. Testado em Linux, Python 3.12, em 23/12/2026.

## 3. A árvore final

```
claude-te-barrou/
├── kit/
│   ├── por-que-barrou.md          assunto, motivo e destino
│   ├── o-que-fazer.md             as saídas oficiais
│   ├── leia-o-pedido-inteiro.md   cinco casos e o trecho que pesou
│   ├── regras-para-o-agente.md    três regras para colar
│   ├── para-quem-usa-api.md       sistemas com a API
│   └── conta_bloqueios.py         o contador
├── testes/                        três arquivos e o rodar.sh
├── FONTES.md                      páginas oficiais
└── guia/                          a página do projeto
```

## 4. Passos

### Passo 1 · Decidir a chave da troca — 🧠 você
No Claude: Settings > Capabilities > Switch models when a message is flagged. No Claude Code: `/config`.
Conferência: você sabe dizer se a conversa troca sozinha ou para e pergunta.

### Passo 2 · Baixar e testar — 🧠 você
```bash
git clone https://github.com/inematds/claude-te-barrou && cd claude-te-barrou
bash testes/rodar.sh
```
Conferência: aparece `OK` três vezes.

### Passo 3 · Contar — ⚙️ programa
```bash
python3 kit/conta_bloqueios.py --dias 7
```
Conferência: `Respostas por modelo` mostra os modelos que você usa. Se vier vazio, a pasta ou o período está errado, e o zero dos avisos não vale.

### Passo 4 · Pôr as regras no projeto — 🧠 você
Copie o bloco de [regras-para-o-agente.md](kit/regras-para-o-agente.md) para o `CLAUDE.md` ou o `AGENTS.md`.
Conferência: numa sessão nova, pergunte "o que você faz se um filtro parar um passo?".

### Passo 5 · Cuidar do sistema com a API (se você tem um) — 🧠 você
Siga a lista de conferência de [para-quem-usa-api.md](kit/para-quem-usa-api.md).
Conferência: uma resposta de teste com `stop_reason: "refusal"` aparece no seu registro como recusa, não como sucesso.

### Construir o contador com a sua IA (opcional) — 🤖 Claude Code ou Codex
```
Crie conta_bloqueios.py: um arquivo, Python 3.9+, só biblioteca padrão, só leitura, sem internet.
Ele lê os .jsonl de ~/.claude/projects e conta sessões, respostas por modelo (message.id único em linhas
type=assistant) e avisos do filtro (só em linha de erro ou com stop_reason "refusal", nunca frase citada
numa conversa). Conte à parte as trocas para modelo mais antigo sem /model no meio e diga que a causa não é
certa. Ignore agentes auxiliares na comparação. Nunca imprima o conteúdo das conversas.
Escreva testes com casos plantados: acha, não acha, troca automática, troca à mão e frase citada.
```

## 5. Acompanhar

Toda segunda às 9 h, no `crontab -e` (sugestão, não exercitada nos testes):
```
0 9 * * 1 cd <PASTA_DO_KIT> && python3 kit/conta_bloqueios.py --dias 7 >> <PASTA_DO_KIT>/semana.log 2>&1
```
Para parar, apague a linha.

## 6. Quando der errado

| O que aparece | O que fazer |
|---|---|
| `Não achei a pasta de registros` | use `--pasta`, ou confira se você usa o Claude Code neste computador |
| `nenhuma` em respostas por modelo | aumente `--dias` |
| muitas "possíveis trocas" | veja se você reabre conversas em outro modelo: o programa não sabe a causa |
| zero avisos, mas você viu um | o formato do registro pode ter mudado: abra uma issue, sem colar a conversa |

## 7. Próximos passos

- Reler a [página oficial](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-models) de tempos em tempos: a empresa diz que vai afrouxar os filtros.
