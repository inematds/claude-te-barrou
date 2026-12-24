#!/usr/bin/env python3
"""Conta, nos registros do Claude Code do seu computador, avisos do filtro e trocas de modelo.

Só leitura, sem internet, só a biblioteca padrão (Python 3.9+). Nunca imprime o conteúdo das conversas.

  python3 conta_bloqueios.py                            últimos 7 dias
  python3 conta_bloqueios.py --dias 30
  python3 conta_bloqueios.py --desde 2026-12-21T22:30   hora do seu computador
  python3 conta_bloqueios.py --json                     para outro programa ler

O que ele conta:
  aviso do filtro   erro gravado pelo Claude Code com "safeguards flagged", ou resposta com stop_reason "refusal"
  troca registrada  o Claude Code gravou que trocou por causa do filtro (model_refusal_fallback)
  outro modelo      o pedido foi para um modelo e a resposta veio de outro (requestedModel diferente de model)
  possível troca    duas respostas seguidas, a segunda num modelo mais antigo, sem /model no meio. A causa não é certa.
"""
import argparse
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Para onde cada modelo pode cair, segundo a documentação oficial (23/12/2026).
ANTERIORES = {
    "claude-fable-5-2": ("claude-fable-5-1", "claude-opus-5", "claude-opus-4-8"),
    "claude-fable-5-1": ("claude-opus-5", "claude-opus-4-8"),
    "claude-fable-5": ("claude-opus-5", "claude-opus-4-8"),
    "claude-opus-5-6": ("claude-opus-5-5", "claude-opus-5", "claude-opus-4-8"),
    "claude-opus-5-5": ("claude-opus-5", "claude-opus-4-8"),
    "claude-opus-5": ("claude-opus-4-8",),
    "claude-sonnet-5-6": ("claude-sonnet-5-5", "claude-sonnet-5"),
    "claude-sonnet-5-5": ("claude-sonnet-5",),
}
FRASE = "safeguards flagged"
# Só vale a pena abrir a linha se ela tiver uma destas marcas (o resto é conversa, e fica sem ser lido).
MARCAS = (b'"assistant"', b"model_refusal_", b"<command-name>/model", b"Set model to")


def nome(modelo):
    """'claude-opus-4-8-20260101[1m]' -> 'claude-opus-4-8'"""
    return re.sub(r"(-\d{8})?(\[.*\])?$", "", modelo or "")


def quando(linha):
    try:
        return datetime.fromisoformat(linha["timestamp"].replace("Z", "+00:00"))
    except (KeyError, ValueError, AttributeError, TypeError):
        return None


def texto(conteudo):
    if isinstance(conteudo, str):
        return conteudo
    if not isinstance(conteudo, list):
        return ""
    return " ".join(b["text"] for b in conteudo if isinstance(b, dict) and isinstance(b.get("text"), str))


def troca_a_mao(d):
    """A pessoa usou /model? Só vale a linha que o próprio Claude Code grava, não a frase citada numa conversa."""
    if d.get("type") == "user":
        c = (d.get("message") or {}).get("content")
    elif d.get("type") == "system" and d.get("subtype") == "local_command":
        c = d.get("content")
    else:
        return False
    return isinstance(c, str) and c.lstrip().startswith(
        ("<command-name>/model<", "<local-command-stdout>Set model to"))


def arquivos(pasta, desde):
    limite = desde.timestamp() if desde else 0
    vistos = set()
    for raiz, _, nomes in os.walk(os.path.realpath(pasta)):
        for n in nomes:
            if n.endswith(".jsonl"):
                a = os.path.realpath(os.path.join(raiz, n))
                if a not in vistos and os.path.getmtime(a) >= limite:
                    vistos.add(a)
                    yield a


def contar(pasta, desde=None, ate=None):
    r = {"arquivos": 0, "sessoes": 0, "sessoes_por_modelo": Counter(), "respostas": Counter(), "respostas_auxiliares": Counter(),
         "avisos": [], "outros_erros": 0, "trocas_registradas": [], "outro_modelo": [],
         "possiveis_trocas": [], "trocas_a_mao": 0, "linhas_ilegiveis": 0}
    ids, uuids = set(), set()
    for arq in arquivos(pasta, desde):
        r["arquivos"] += 1
        sessao = Path(arq).stem[:8]
        modelos_da_sessao = set()
        ultimo, ultimo_id, a_mao, registrada = None, None, False, False
        try:
            f = open(arq, "rb")
        except OSError:
            r["linhas_ilegiveis"] += 1
            continue
        with f:
            for crua in f:
                if not any(m in crua for m in MARCAS):
                    continue
                try:
                    d = json.loads(crua)
                except ValueError:
                    r["linhas_ilegiveis"] += 1
                    continue
                if not isinstance(d, dict):
                    continue
                t = quando(d)
                dentro = t is not None and (not desde or t >= desde) and (not ate or t < ate)
                ajudante = "/subagents/" in Path(arq).as_posix() or bool(d.get("isSidechain"))
                uuid = d.get("uuid")
                repetida = uuid is not None and uuid in uuids      # conversa retomada copia linhas antigas
                if uuid:
                    uuids.add(uuid)
                marca = {"quando": t.isoformat() if t else None, "sessao": sessao, "auxiliar": ajudante}

                if troca_a_mao(d):
                    a_mao = True
                    continue
                if d.get("type") == "system" and str(d.get("subtype", "")).startswith("model_refusal_"):
                    registrada = d["subtype"] == "model_refusal_fallback"
                    if dentro and not repetida:
                        if registrada:
                            r["trocas_registradas"].append({**marca, "de": nome(d.get("original_model") or d.get("originalModel")),
                                                            "para": nome(d.get("fallback_model") or d.get("fallbackModel"))})
                        else:
                            r["avisos"].append({**marca, "tipo": "sem troca"})
                    continue
                m = d.get("message")
                if d.get("type") != "assistant" or not isinstance(m, dict):
                    continue

                if d.get("isApiErrorMessage") or m.get("model") == "<synthetic>":
                    if dentro and not repetida:
                        if FRASE in texto(m.get("content")).lower() or m.get("stop_reason") == "refusal":
                            r["avisos"].append({**marca, "tipo": "erro"})
                        elif d.get("isApiErrorMessage"):
                            r["outros_erros"] += 1
                    continue

                modelo, mid = nome(m.get("model")), m.get("id") or uuid
                if not modelo:
                    continue
                novo = mid not in ids
                ids.add(mid)
                if dentro:
                    if not ajudante:
                        modelos_da_sessao.add(modelo)
                    if novo:
                        r["respostas"][modelo] += 1
                        if ajudante:
                            r["respostas_auxiliares"][modelo] += 1
                        pedido = nome(d.get("requestedModel"))
                        if pedido and pedido != modelo:
                            r["outro_modelo"].append({**marca, "de": pedido, "para": modelo})
                    if m.get("stop_reason") == "refusal" and not repetida:
                        r["avisos"].append({**marca, "tipo": "recusa"})
                if ajudante:                      # ajudante usa o modelo dele: não é troca da conversa
                    continue
                if ultimo and modelo != ultimo and novo and dentro:
                    if a_mao:
                        r["trocas_a_mao"] += 1
                    elif not registrada and modelo in ANTERIORES.get(ultimo, ()):
                        r["possiveis_trocas"].append({**marca, "de": ultimo, "para": modelo})
                if mid != ultimo_id:
                    a_mao = registrada = False
                ultimo, ultimo_id = modelo, mid
        if modelos_da_sessao:
            r["sessoes"] += 1
            r["sessoes_por_modelo"].update(modelos_da_sessao)
    return r


def relatorio(r, desde, ate):
    br = lambda n: f"{n:,}".replace(",", ".")
    local = lambda x: x.astimezone().strftime("%d/%m/%Y %H:%M")
    s = [f"Período: {local(desde) if desde else 'tudo'} até {local(ate) if ate else 'agora'}",
         f"Sessões com resposta: {br(r['sessoes'])}", "", "Respostas por modelo:"]
    for m, n in r["respostas"].most_common():
        aux = r["respostas_auxiliares"][m]
        s.append(f"  {m:<22} {br(n):>8}   {br(n - aux)} em {br(r['sessoes_por_modelo'][m])} sessões"
                 + (f" + {br(aux)} de agentes auxiliares" if aux else ""))
    if not r["respostas"]:
        s.append("  nenhuma")

    def conta(chave):
        n, aux = len(r[chave]), sum(x["auxiliar"] for x in r[chave])
        return br(n) + (f"   ({br(aux)} de agentes auxiliares)" if aux else "")
    s += ["", f"Avisos do filtro:            {conta('avisos')}",
          f"Trocas registradas:          {conta('trocas_registradas')}",
          f"Respostas de outro modelo:   {conta('outro_modelo')}",
          f"Possíveis trocas:            {br(len(r['possiveis_trocas']))}   (sem /model no meio; a causa não é certa)",
          "", "Para comparar:",
          f"  outros avisos e erros:     {br(r['outros_erros'])}   (limite de uso, conexão…)",
          f"  mudanças feitas com /model: {br(r['trocas_a_mao'])}"]
    for titulo, chave in (("Trocas registradas", "trocas_registradas"), ("Respostas de outro modelo", "outro_modelo"),
                          ("Possíveis trocas", "possiveis_trocas")):
        if r[chave]:
            s += ["", titulo + ":"]
            for x in r[chave][:20]:
                q = local(datetime.fromisoformat(x["quando"])) if x["quando"] else "sem data"
                s.append(f"  {q}  sessão {x['sessao']}  {x['de'] or '?'} → {x['para'] or '?'}{'  (agente auxiliar)' if x['auxiliar'] else ''}")
            if len(r[chave]) > 20:
                s.append(f"  … e mais {len(r[chave]) - 20} (use --json)")
    if r["linhas_ilegiveis"]:
        s += ["", f"Linhas que não deu para ler: {br(r['linhas_ilegiveis'])}"]
    s += ["", "Zero aqui quer dizer: nada encontrado nos registros deste computador. Conversas do site e do celular não entram."]
    return "\n".join(s)


def data(t):
    try:
        d = datetime.fromisoformat(t)
    except ValueError:
        raise argparse.ArgumentTypeError(f"data inválida: {t} (use 2026-12-21 ou 2026-12-21T22:30)")
    return (d if d.tzinfo else d.astimezone()).astimezone(timezone.utc)


def main(a=None):
    p = argparse.ArgumentParser(description="Conta avisos do filtro e trocas de modelo nos registros do Claude Code. Só leitura.")
    p.add_argument("--pasta", help="padrão: ~/.claude/projects (ou CLAUDE_CONFIG_DIR)")
    p.add_argument("--dias", type=int, default=7, help="quantos dias para trás (padrão 7; 0 = tudo)")
    p.add_argument("--desde", type=data)
    p.add_argument("--ate", type=data)
    p.add_argument("--json", action="store_true")
    o = p.parse_args(a)
    pasta = Path(o.pasta or Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects").expanduser()
    if not pasta.is_dir():
        print(f"Não achei a pasta de registros: {pasta}\nSe você usa só o site, não há o que contar aqui.", file=sys.stderr)
        return 2
    desde = o.desde or (datetime.now(timezone.utc) - timedelta(days=o.dias) if o.dias else None)
    r = contar(pasta, desde, o.ate)
    print(json.dumps(r, ensure_ascii=False, indent=1) if o.json else relatorio(r, desde, o.ate))
    return 0


if __name__ == "__main__":
    sys.exit(main())
