# Para quem mantém um sistema com a API

*Campos conferidos na documentação oficial em 23/12/2026 ([lista](../FONTES.md)). O exemplo da chamada não foi executado, porque gasta crédito; a função `ler_resposta` foi testada com respostas no formato da documentação.*

**O seu sistema percebe quando a IA recusa com resposta 200?** Na API, a troca de modelo não vem ligada. Quando o filtro marca o pedido, a chamada volta **200, sem erro**, com `stop_reason: "refusal"` e sem resposta, ou com um pedaço dela. Quem só olha o código HTTP registra como sucesso.

## 1. Olhe o `stop_reason` antes do conteúdo

```python
# ler_resposta: recebe a resposta como dicionário (no SDK: response.model_dump()) e o modelo que você pediu
COBRADAS_ANTES_DE_RESPONDER = {"bio", "frontier_llm", "reasoning_extraction"}


def ler_resposta(resposta, modelo_pedido):
    detalhes = resposta.get("stop_details") or {}
    passos = (resposta.get("usage") or {}).get("iterations") or []
    recusou = resposta.get("stop_reason") == "refusal"
    categoria = detalhes.get("category") if recusou else None
    for bloco in resposta.get("content") or []:
        if bloco.get("type") == "fallback":
            categoria = categoria or (bloco.get("trigger") or {}).get("category")
    trocou = any(p.get("type") == "fallback_message" for p in passos)
    return {
        "recusou": recusou,                      # descarte o que veio pela metade
        "categoria": categoria,                  # pode ser None: aceite valores novos
        "pedido_para": modelo_pedido,
        "respondeu": resposta.get("model"),      # registre sempre
        "trocou": trocou,
        "cobrada_sem_saida": recusou and categoria in COBRADAS_ANTES_DE_RESPONDER,
    }
```

Não execute chamada de ferramenta que veio numa resposta recusada: ela pode estar completa e mesmo assim não valer.

## 2. Se quiser, ligue a troca

Está em **beta** na Claude API e na versão do Google Cloud administrada pela Anthropic. Em outras plataformas, use a troca feita pelo SDK (também beta).

```python
import anthropic

cliente = anthropic.Anthropic()
resposta = cliente.beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",          # a Anthropic escolhe o modelo conforme a categoria
    messages=[{"role": "user", "content": "Como evitar estouro de memória em C?"}],
)
registro = ler_resposta(resposta.model_dump(), "claude-opus-5-6")
```

- Para escolher você mesmo: `fallbacks=[{"model": "claude-opus-5-5"}]`. O Opus 5.6 aceita `claude-opus-5-5`, `claude-opus-5` e `claude-opus-4-8`, até três.
- `reasoning_extraction` não tem troca: mude o pedido (peça um resumo, não o raciocínio palavra por palavra).
- A troca não funciona em lotes (Batches). Num lote, a recusa aparece como `succeeded` com `stop_reason: "refusal"`.
- Por cerca de uma hora, os próximos pedidos da conversa podem ir direto ao modelo que respondeu.

## 3. Registre e crie um alerta

Guarde `pedido_para`, `respondeu`, `recusou` e `categoria` de cada chamada. Conte recusas **separadas dos erros**: a taxa de erro não as inclui. Cubra também tarefas em segundo plano, repetições e agentes auxiliares.

## 4. Quanto custa uma recusa

| Quando recusou | Categoria | Cobra? |
|---|---|---|
| Antes de escrever | `bio`, `frontier_llm`, `reasoning_extraction` | sim, a entrada |
| Antes de escrever | `cyber`, `cryptanalysis`, `general_harms` ou sem categoria | não |
| No meio da resposta | qualquer uma | sim: a entrada e o que já saiu |

A resposta do outro modelo é cobrada à parte, no preço dele. Toda recusa conta no limite de uso. A lista de categorias cobradas pode mudar.

## 5. Dados: 30 dias de retenção

O Opus 5.6 exige, por padrão, que os dados fiquem guardados por 30 dias. Empresas elegíveis podem usá-lo sem retenção (ZDR) com autorização da Anthropic. Confira o seu contrato antes de mudar de modelo.

## Lista de conferência

- [ ] O código olha `stop_reason` antes de `content`
- [ ] Recusa tem contagem e alerta próprios
- [ ] O modelo que respondeu fica registrado
- [ ] Troca ligada, ou mensagem clara para o usuário quando recusar
- [ ] Saída com formato fixo (JSON) só é lida depois de conferir a recusa
- [ ] Retenção de 30 dias compatível com o contrato
