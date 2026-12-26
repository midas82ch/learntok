"""LT-011/017 · Getrennte Erzeugung und Prüfung über die echte Responses API."""

import http.client
import json
import os
from pathlib import Path

from deployment import check_openai as api

from .freitext import Draft, decide, grounded
from .regeln import SOLUTION, normalize, wants_method
from .wissen import instructions


def payload(turn, draft=None):
    review = draft is not None
    actions = ("freigeben", "sperren", "schutz") if review else turn.choices()
    fields = {"action": {"type": "string", "enum": actions}}
    if not review:
        fields["text"] = {"type": "string"}
    schema = {
        "type": "object",
        "properties": fields,
        "required": list(fields),
        "additionalProperties": False,
    }
    # Der Verlauf bleibt als Datenfeld getrennt vom unveränderlichen Systemauftrag.
    context = {
        "Verlauf": [
            {"Person": question, "LearnTok": answer} for question, answer in turn.history
        ],
        "Anliegen": turn.text,
        "Lernstand": dict(turn.state),
        "Letzter Schritt": turn.previous,
    }
    if review:
        if type(draft) is not Draft or draft.turn is not turn:
            raise ValueError
        context["Entwurf"] = draft.text
    else:
        context["Lernvorschlag erbeten"] = wants_method(normalize(turn.text))
        context["Auswahl"] = [code for code in turn.options if code in actions]
    return json.dumps(
        {
            "model": api.MODEL,
            "store": False,
            "service_tier": "default",
            "reasoning": {"effort": "low"},
            "max_output_tokens": api.OUTPUT_LIMIT,
            "instructions": instructions(actions, review=review),
            "input": json.dumps(context, ensure_ascii=False),
            "text": {
                "format": {
                    "type": "json_schema",
                    "name": "dialogpruefung" if review else "lernentscheidung",
                    "strict": True,
                    "schema": schema,
                }
            },
        },
        ensure_ascii=False,
    ).encode("utf-8")


def credential():
    try:
        path = Path(os.environ["CREDENTIALS_DIRECTORY"]) / "openai_api_key"
        key = path.read_text(encoding="ascii")
        if not key.startswith("sk-") or not key.isprintable() or " " in key:
            return None
        return key
    except (KeyError, OSError, UnicodeError):
        return None


def interpret(turn, result):
    if type(result) is not dict or set(result) != {"action", "text"}:
        return None
    action, text = result["action"], result["text"]
    if type(action) is not str or action not in turn.choices() or type(text) is not str:
        return None
    if action != "dialog":
        return action if not text else None
    if SOLUTION.search(normalize(turn.text)):
        return "grenze"
    if not grounded(turn, text) or (
        turn.history and normalize(text) == normalize(turn.history[-1][1])
    ):
        return None
    return Draft(turn, text)


def request(turn, key, draft=None, audit=None):
    """Nur Zähler und Kennungen für die Testkonsole, keine ungeprüften Texte."""
    audit = {} if audit is None else audit
    try:
        data = api.call_api(payload(turn, draft), key, limit=1024 * 1024)
        usage = api.validate(data)
        audit["model"] = usage["model"]
        for field in ("input_tokens", "output_tokens"):
            audit[field] = audit.get(field, 0) + usage[field]
        if draft is None:
            raw = api.parse_object(data)
            value = interpret(turn, raw)
            if value is not None:
                audit["vorschlag"] = raw["action"]
            return value, audit
        verdict = api.parse_action(data, ("freigeben", "sperren", "schutz"))
        audit["pruefung"] = verdict
        return decide(draft, verdict), audit
    except api.CheckError as error:
        if str(error).startswith("http_"):
            return "ausfall", audit
    except (OSError, http.client.HTTPException):
        return "ausfall", audit
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, RecursionError):
        pass
    return None, audit
