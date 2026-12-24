import json, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "kit"))
sys.dont_write_bytecode = True
import conta_bloqueios as cb  # noqa: E402

N = [0]


def uid():
    N[0] += 1
    return f"u{N[0]}"


def resp(modelo, mid=None, texto="ok", t="2026-12-22T10:00:00Z", **k):
    m = {"id": mid or uid(), "model": modelo, "stop_reason": k.pop("stop", "end_turn"),
         "content": k.pop("content", [{"type": "text", "text": texto}])}
    return {"type": "assistant", "uuid": uid(), "timestamp": t, "requestedModel": k.pop("pedido", modelo), "message": m, **k}


def erro(texto, t="2026-12-22T10:00:00Z"):
    return {"type": "assistant", "uuid": uid(), "timestamp": t, "isApiErrorMessage": True,
            "message": {"id": uid(), "model": "<synthetic>", "stop_reason": "stop_sequence", "content": [{"type": "text", "text": texto}]}}


def pessoa(conteudo, t="2026-12-22T10:00:00Z"):
    return {"type": "user", "uuid": uid(), "timestamp": t, "message": {"role": "user", "content": conteudo}}


MODEL = "<command-name>/model</command-name>\n<command-args></command-args>"
AVISO = "API Error: Claude's safeguards flagged this message and stopped the reply"
O56, O55, O5, O48 = "claude-opus-5-6", "claude-opus-5-5", "claude-opus-5", "claude-opus-4-8"


def roda(*sessoes, desde=None, ate=None, sub=False):
    """Cada sessão é uma lista de linhas (dict) ou texto cru; devolve o resultado do contador."""
    with tempfile.TemporaryDirectory() as d:
        for i, linhas in enumerate(sessoes):
            p = Path(d) / "projeto" / ("s/subagents" if sub else "")
            p.mkdir(parents=True, exist_ok=True)
            (p / f"sessao{i}.jsonl").write_text(
                "\n".join(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in linhas) + "\n", encoding="utf-8")
        return cb.contar(d, desde, ate)


def utc(s):
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
