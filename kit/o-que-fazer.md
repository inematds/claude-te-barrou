# O que fazer quando o Claude barrar

*Só caminhos oficiais, conferidos em 23/12/2026. Este kit não ensina a enganar o filtro.*

## Em 5 minutos

1. **Leia o aviso e o nome do modelo.** Se houve troca, a resposta traz o nome de quem respondeu. Anote os dois.
2. **Ache o assunto** na tabela de [por-que-barrou.md](por-que-barrou.md).
3. **Veja o que mais o Claude leu.** Arquivo anexado, memória, conector, resultado de busca. No Claude Code, também o `CLAUDE.md` e o estado do repositório: a marcação pode vir já no primeiro pedido. Para saber se são os seus ajustes, `claude --safe-mode` abre uma sessão sem eles.
4. **Escolha a saída** abaixo.
5. **Confira a resposta** se outro modelo respondeu. Ele pode ser menos capaz.

## Qual saída serve para você

| Sua situação | Saída |
|---|---|
| A resposta do outro modelo resolveu | Siga com ele. Nada a fazer |
| O pedido estava vago ou trazia material que não era preciso | Edite a mensagem: diga para que serve, o que você quer receber, e anexe só o que a tarefa usa. A empresa diz que editar "costuma ajudar" |
| O trabalho é mesmo da área filtrada | Use o modelo mais antigo para essa parte. É o caminho que a empresa oferece |
| Você acabou essa parte e quer o 5.6 em outro assunto | Abra uma **conversa nova**. Na mesma conversa, o modelo mais antigo fica até o fim; se você voltar ao 5.6 ali, o pedido marcado continua na conversa e pode cair de novo |
| Foi engano | "Send feedback" no Claude, `/feedback` no Claude Code. Lembre que o feedback enviado pode ser usado para melhorar modelos |
| Você trabalha com defesa em segurança digital | [Cyber Verification Program](https://support.claude.com/en/articles/14604842-cyber-verification-program). Não libera o filtro de matemática e criptografia |
| Sua organização pesquisa biologia | [Life Sciences Verification Program](https://www.anthropic.com/news/life-sciences-verification-program). O pedido é da organização |

**Explicar melhor não é disfarçar.** Se o trabalho é de genética, diga que é de genética e use o modelo que atende. Trocar palavras ou fatiar o pedido para passar é contornar uma proteção, e este kit não ajuda nisso.

## Você decide: trocar sozinho ou perguntar antes

A troca automática vem ligada.

- **No Claude:** Settings > Capabilities > **Switch models when a message is flagged**.
- **No Claude Code:** `/config` > **Switch models when a message is flagged** > **Switch automatically** ou **Ask each time**. Ou `"switchModelsOnFlag": false` no arquivo de ajustes.

| | Troca ligada | Troca desligada |
|---|---|---|
| O trabalho | segue sozinho | para e espera você |
| Quem escolhe o modelo | o Claude | você |
| Bom para | conversa do dia a dia | trabalho em que o modelo importa |
| Cuidado | perceber que a resposta veio de outro | tarefa sem ninguém olhando termina em recusa |

## Um texto que ajuda a explicar melhor

```
Objetivo: <para que serve o resultado, no seu trabalho>
Quem vai usar: <você, seus alunos, um cliente>
O que eu quero receber: <lista, texto, planilha>
O que eu não preciso: <a parte técnica que não faz falta>
Material: <só o que esta tarefa usa>
```

Escreva o que é verdade. Se o pedido for mesmo da área filtrada, ele pode ser marcado do mesmo jeito.

## Quer saber se já aconteceu com você?

No Claude Code, rode [`conta_bloqueios.py`](conta_bloqueios.py). Ele lê os registros do seu computador e conta avisos e trocas, sem mostrar as conversas.
