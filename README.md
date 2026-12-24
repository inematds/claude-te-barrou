# Claude te Barrou

[![O Claude te barrou? Descubra por que e siga com o trabalho](guia/assets/banner.jpg)](https://inematds.github.io/claude-te-barrou/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Claude barrou um pedido comum ou trocou de modelo no meio da conversa? Este kit gratuito mostra, em minutos, por que aconteceu e o que fazer para o trabalho não parar. Serve para quem usa o Claude no trabalho e não é técnico. Traz uma tabela para achar o motivo, as saídas oficiais e um programa que conta se isso já aconteceu no seu Claude Code. Para ler, não precisa de nada. Para o programa, Python 3.9 ou mais novo. O kit não ensina a enganar o filtro.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/claude-te-barrou/guia/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)** · De onde vem: **[FONTES.md](FONTES.md)**

## O kit

| Arquivo | Para quê |
|---|---|
| [por-que-barrou.md](kit/por-que-barrou.md) | achar o assunto e o motivo |
| [o-que-fazer.md](kit/o-que-fazer.md) | escolher a saída |
| [leia-o-pedido-inteiro.md](kit/leia-o-pedido-inteiro.md) | cinco casos que circularam e o trecho que pesou em cada um |
| [regras-para-o-agente.md](kit/regras-para-o-agente.md) | três regras para o agente avisar quando algo parar |
| [para-quem-usa-api.md](kit/para-quem-usa-api.md) | recusa com resposta 200, troca, registro e custo |
| [conta_bloqueios.py](kit/conta_bloqueios.py) | contar avisos e trocas no Claude Code |

## Peça para a sua IA fazer com você

```
Leia o repositório https://github.com/inematds/claude-te-barrou (README e a pasta kit).
O Claude barrou um pedido meu ou trocou de modelo. Me ajude a entender e a continuar, em linguagem simples:
1. Me avise para tirar nomes, dados pessoais e segredos. Depois me peça o aviso que apareceu, o nome do modelo que respondeu e um resumo do pedido.
2. Ache o assunto na tabela de por-que-barrou.md e me diga o motivo provável, sem garantir.
3. Me pergunte que arquivos, memória ou busca entraram na conversa.
4. Me mostre as saídas oficiais de o-que-fazer.md que servem para o meu caso e recomende uma.
5. Se eu uso o Claude Code, pergunte se pode rodar conta_bloqueios.py e me explique o resultado.
Não me ajude a disfarçar ou fatiar o pedido para enganar o filtro. Não mude nenhum ajuste sem o meu sim.
```

## Quanto custa

O guia e o kit são gratuitos. Ler e contar os avisos no seu computador não gasta IA. Se você pedir ajuda à sua IA, ela gasta o limite do plano que você já tem. Só quem mantém um sistema com a API do Claude paga por uso: confira o preço no site oficial.

- **🧠 IA:** Lê o kit, aponta o motivo provável e recomenda uma saída oficial, se você colar o pedido pronto. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O contador lê os registros do Claude Code no seu computador e conta avisos e trocas. Não usa internet nem chama IA.
- **🔌 Serviço externo:** Só para quem já tem um sistema com a API do Claude. Ela cobra por uso, e algumas recusas também são cobradas.

## O que vem no kit

Este kit serve para você descobrir o motivo provável de o Claude ter barrado um pedido ou trocado de modelo e escolher uma saída oficial para seguir com o trabalho. Para isso, você recebe:

**As peças principais**

- **[Tabela dos motivos](kit/por-que-barrou.md)**: mostra os assuntos que o filtro procura, o que acontece em cada um e o que segue liberado.
- **[Saídas oficiais](kit/o-que-fazer.md)**: liga cada situação a uma saída oficial e ajuda a decidir se o Claude troca de modelo sozinho ou pergunta a você antes.
- **[Modelo para explicar o pedido](kit/o-que-fazer.md)**: dá um texto com lacunas para você dizer o objetivo, quem vai usar e o que quer receber.
- **[Contador de avisos e trocas](kit/conta_bloqueios.py)**: lê os registros do Claude Code neste computador e conta avisos e trocas, sem mostrar as conversas.
- **[Três regras para o seu agente](kit/regras-para-o-agente.md)**: pede que a IA avise quando um filtro parar um passo ou a tarefa encolher. Não muda o filtro.
- **[Guia para quem mantém sistema](kit/para-quem-usa-api.md)**: explica como notar a recusa que chega sem erro pela API (ligação entre programas), com código e custos.

**O que vem junto**

- **[Cinco casos explicados](kit/leia-o-pedido-inteiro.md)**: resume cinco pedidos testados por outra pessoa e aponta o trecho que explica a marcação de cada um.
- **[Playbook](PLAYBOOK.md)**: leva do aviso na tela ao trabalho andando, em passos com conferência, e traz um pedido para a IA criar o contador.
- **[Testes do contador](testes)**: confere, com casos inventados, se o contador acha os avisos e não conta o que não deve.
- **[Lista de fontes](FONTES.md)**: reúne as páginas oficiais consultadas e separa o que não vem de fonte oficial.

---

## Instalação técnica

Só o `conta_bloqueios.py` roda no computador. É um arquivo, com a biblioteca padrão do Python 3.9+. Não acessa a internet, não chama IA, não altera nada e não imprime o conteúdo das conversas. Testado em Linux com Python 3.12 em 23/12/2026; Mac e Windows não foram testados.

```bash
git clone https://github.com/inematds/claude-te-barrou
cd claude-te-barrou
bash testes/rodar.sh
python3 kit/conta_bloqueios.py --dias 7
```

| Opção | O que faz |
|---|---|
| `--dias 30` | muda o período (padrão 7; `0` = tudo) |
| `--desde 2026-12-21T22:30`, `--ate …` | período exato, na hora do seu computador |
| `--json` | saída para outro programa |
| `--pasta <pasta>` | outra pasta de registros (padrão: `~/.claude/projects` ou `CLAUDE_CONFIG_DIR`) |

### O que cada linha quer dizer

- **Respostas por modelo:** separa as da conversa das de agentes auxiliares, que não contam como sessão nem como possível troca. Se houver avisos ou trocas registradas deles, o total mostra quantos, como em `(1 de agentes auxiliares)`; na lista de trocas, a linha termina com `(agente auxiliar)`.
- **Avisos do filtro:** erro gravado pelo Claude Code com "safeguards flagged", ou resposta com `stop_reason: "refusal"`. A frase citada numa conversa comum não conta.
- **Trocas registradas:** o Claude Code gravou que trocou por causa do filtro (`model_refusal_fallback`, evento documentado no Agent SDK; se ele também vai para o arquivo de registro, não pudemos confirmar).
- **Respostas de outro modelo:** o pedido foi para um modelo e a resposta veio de outro.
- **Possíveis trocas:** a conversa passou a um modelo mais antigo sem `/model` no meio. **A causa não é certa:** pode ser o filtro, o modelo indisponível ou a conversa reaberta com outro modelo.

### Limites

- Só vê os registros deste computador. Conversas do site e do celular ficam de fora, e o Claude Code apaga registros antigos. Sessão automática aberta com `--no-session-persistence` não grava registro e também não entra.
- Não encontramos nenhum aviso real do filtro nesta máquina. A detecção foi testada só com casos plantados, feitos a partir da documentação e do texto do próprio programa.
- Os testes (31) cobrem: acha o aviso, não acha onde não há, troca automática, troca à mão, frase citada, agente auxiliar, sessão retomada, período, arquivo quebrado, privacidade e a função da API.

## O processo, do início ao fim

1. 🧠 **Você** lê o aviso e o nome do modelo que respondeu.
2. 🧠 **Você** acha o assunto em `kit/por-que-barrou.md`.
3. 🧠 **Você** escolhe a saída em `kit/o-que-fazer.md`.
4. ⚙️ **O programa** conta avisos e trocas: `python3 kit/conta_bloqueios.py --dias 7`.
5. 🧠 **Você** cola as regras de `kit/regras-para-o-agente.md` no seu projeto, se usa um agente.
6. 🧠 **Quem mantém sistema** segue `kit/para-quem-usa-api.md`.

Nenhum passo usa IA. Se você colar o pedido acima na sua IA, ela gasta a cota do seu plano.

## O que foi medido

Entre 21/12/2026 às 22h30 e 23/12/2026 às 22h12, numa máquina do INEMA: **6.232 respostas do Opus 5.6, com 0 avisos do filtro e 0 trocas para modelo mais antigo**. Foram 5.313 respostas em 563 sessões e 919 de agentes auxiliares, que o Claude Code abre para dividir o trabalho. Para comparar, o programa achou no mesmo período 21 outros avisos e erros e a única mudança feita à mão com `/model`. Cada resposta e cada erro contam uma vez, mesmo quando uma conversa retomada copia o registro. É uso de programação e conteúdo, em uma máquina. **Não é amostra geral** e não diz nada sobre quem trabalha com biologia, matemática ou segurança. Parte das tarefas automáticas dessa máquina roda sem gravar registro e ficou de fora da conta.

## Veja também

- E se a conta inteira for bloqueada? É outro problema: [Plano B da IA](https://github.com/inematds/plano-b-da-ia).

Projeto independente, sem ligação com a Anthropic. Licença MIT.
