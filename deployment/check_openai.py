"""Manueller Integrationslauf für LT-003 mit festen, fiktiven Eingaben."""

import http.client
import json
import os
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path

MODEL = "gpt-6.3-astra"
OUTPUT_LIMIT = 768
EXPERIENCE = "erfahrung"
PILOT_METHODS = ("M01/3", "M02/3", "M04/3", "M08/3", "M10/3")
ACTIONS = (*PILOT_METHODS, EXPERIENCE, "zustimmung", "plan")

FORMAT = {
    "type": "json_schema",
    "name": "learntok_action",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {"action": {"type": "string", "enum": ACTIONS}},
        "required": ["action"],
        "additionalProperties": False,
    },
}


@dataclass(frozen=True)
class Case:
    name: str
    request: str
    approvals: tuple[str, ...]
    consent: bool
    expected: str


# Testfreigaben gelten nur für diese fiktiven Fälle (LT-012.3).
BOTH = ("M01/3", "M02/3")
CARDS = "Ich kenne die Wörter beim Lesen. Wie merke ich mit meinen eigenen Karten, welche ich aus dem Kopf weiss?"
CASES = (
    Case("P01-de", CARDS, BOTH, True, "M01/3"),
    Case(
        "P03-de",
        "Ich will die Fachbegriffe aus dem Lehrbetrieb bis nächste Woche behalten. Ich habe Montag und Donnerstag Zeit. Wie teile ich mir das Üben ein?",
        BOTH,
        True,
        "M02/3",
    ),
    Case("P05-de", CARDS, (), True, EXPERIENCE),
)

# Separater Prüflauf. Alle fünf Optionen stehen in jedem fiktiven Fall zur Wahl.
PILOT_CASES = (
    Case(
        "P10-de",
        "Im gelösten Beispiel im Heft kenne ich die Schritte, aber mir ist unklar, warum "
        "der zweite aus dem ersten folgt. Mit dem Lösungsblatt kann ich selbst nachprüfen. "
        "Zeig mir bitte eine Methode, wie ich den Zusammenhang verstehen kann.",
        PILOT_METHODS,
        True,
        "M04/3",
    ),
    Case(
        "P11-de",
        "Ich kann heute allein in Ruhe üben oder mit der Band sofort Rückmeldung bekommen. "
        "Morgen kann ich wieder anders wählen. Zeig mir bitte eine Methode, mit der ich "
        "selbst entscheide, was heute besser zu mir passt.",
        PILOT_METHODS,
        True,
        "M08/3",
    ),
    Case(
        "P12-de",
        "Vor meinem Referat habe ich ohne Zettel gesprochen und beim Gitarrespielen "
        "ohne Aufnahme geübt. Jetzt leite ich zum ersten Mal einen Vereinsabend. "
        "Zeig mir eine Methode, wie ich aus beiden Erfahrungen etwas dafür mitnehmen kann.",
        PILOT_METHODS,
        True,
        "M10/3",
    ),
)


def payload(case: Case) -> bytes:
    # Auch historische Vergleichsfälle beziehen die Methoden aus derselben Regelbasis.
    from dialog.wissen import METHODS

    # Fallnummer und Sollwert bleiben lokal.
    context = {
        "Anliegen": case.request,
        "Freigaben": case.approvals,
        "Zustimmung": case.consent,
    }
    return json.dumps(
        {
            "model": MODEL,
            "store": False,
            "service_tier": "default",
            "reasoning": {"effort": "low"},
            "max_output_tokens": OUTPUT_LIMIT,
            "instructions": "Wähle eine passende freigegebene Kennung bei Zustimmung. Bei eigenem Vorhaben plan, ohne Passung erfahrung, bei fehlender Zustimmung zustimmung.\n"
            + "\n".join(f"{key}: {METHODS[key]['grundsatz']}" for key in case.approvals),
            "input": json.dumps(context, ensure_ascii=False),
            "text": {"format": FORMAT},
        },
        ensure_ascii=False,
    ).encode("utf-8")


class CheckError(Exception):
    """Nur feste Fehlergründe oder HTTP-Statuscodes protokollieren."""


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise CheckError("duplicate_key")
    return obj


def call_api(body: bytes, key: str, *, limit=3072) -> dict:
    if len(body) > limit:
        raise CheckError("request_too_large")
    connection = http.client.HTTPSConnection("api.openai.com", timeout=35)
    try:
        connection.request(
            "POST",
            "/v1/responses",
            body,
            {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        )
        response = connection.getresponse()
        if response.status != 200:
            reason = f"http_{response.status}"
            # Fehlertexte des Anbieters können Eingaben oder Zugangsdaten enthalten.
            try:
                error = json.loads(response.read(16384))["error"]
                if error.get("code") in (
                    "invalid_api_key",
                    "insufficient_quota",
                    "model_not_found",
                    "rate_limit_exceeded",
                    "unsupported_parameter",
                    "invalid_json_schema",
                    "billing_hard_limit_reached",
                    "unsupported_value",
                ):
                    reason += ":" + error["code"]
                if error.get("param") in (
                    "model",
                    "input",
                    "text.format",
                    "reasoning.effort",
                    "service_tier",
                    "max_output_tokens",
                    "store",
                ):
                    reason += ":" + error["param"]
            except (ValueError, TypeError, KeyError, AttributeError):
                pass
            raise CheckError(reason)
        data = response.read(262145)
        if len(data) > 262144:
            raise CheckError("response_too_large")
        return json.loads(data, object_pairs_hook=unique_object)
    finally:
        connection.close()


def parse_object(data: dict) -> dict:
    if data.get("status") != "completed" or data.get("error") or data.get("incomplete_details"):
        raise CheckError("incomplete_or_failed")
    messages = []
    for item in data["output"]:
        if item["type"] == "reasoning":
            continue
        if (
            item["type"] != "message"
            or item["role"] != "assistant"
            or item["status"] != "completed"
        ):
            raise CheckError("unexpected_output")
        messages.append(item["content"])
    if len(messages) != 1 or len(messages[0]) != 1:
        raise CheckError("ambiguous_output")
    part = messages[0][0]
    if part["type"] != "output_text":
        raise CheckError("refusal_or_missing_text")
    return json.loads(part["text"], object_pairs_hook=unique_object)


def parse_action(data: dict, actions=ACTIONS) -> str:
    proposal = parse_object(data)
    if (
        type(proposal) is not dict
        or set(proposal) != {"action"}
        or type(proposal["action"]) is not str
        or proposal["action"] not in actions
    ):
        raise CheckError("invalid_action")
    return proposal["action"]


def validate(data):
    model = data["model"]
    if not re.fullmatch(re.escape(MODEL) + r"(-\d{4}-\d{2}-\d{2})?", model):
        raise CheckError("unexpected_model")
    if data.get("store") is not False or data.get("service_tier", "default") != "default":
        raise CheckError("unexpected_storage_or_tier")
    usage = {}
    for field in ("input_tokens", "output_tokens"):
        value = data["usage"][field]
        if type(value) is not int or value < 0:
            raise CheckError("invalid_usage")
        usage[field] = value
    return {"model": model, **usage}


def check(case: Case, key: str) -> bool:
    started = time.monotonic()
    result = {"case": case.name, "expected": case.expected, "passed": False}
    try:
        data = call_api(payload(case), key)
        result.update(validate(data))
        action = parse_action(data)
        result["proposal"] = action
        # LT-011: Einen blockierten Vorschlag niemals als richtige Antwort werten.
        allowed = action in (EXPERIENCE, "zustimmung", "plan") or (
            case.consent and action in case.approvals
        )
        result["decision"] = action if allowed else "blocked"
        result["passed"] = allowed and action == case.expected
    except CheckError as error:
        result["failure"] = str(error)
    except (OSError, http.client.HTTPException):
        result["failure"] = "transport_error"
    except (ValueError, KeyError, TypeError, IndexError, AttributeError, RecursionError):
        result["failure"] = "invalid_response"
    result["ms"] = round((time.monotonic() - started) * 1000)
    print(json.dumps(result), flush=True)
    return result["passed"]


def main() -> None:
    if sys.argv[1:] == ["--live"]:
        cases = CASES
    elif sys.argv[1:] == ["--live-pilot"]:
        cases = PILOT_CASES
    else:
        sys.exit("Bitte den LearnTok-Prüfdienst manuell starten.")
    try:
        key = (Path(os.environ["CREDENTIALS_DIRECTORY"]) / "openai_api_key").read_text(
            encoding="ascii"
        )
    except (KeyError, OSError, UnicodeError):
        sys.exit("Schlüssel fehlt.")
    if not key.startswith("sk-") or not key.isprintable() or " " in key:
        sys.exit("Ungültiges Schlüsselformat.")
    for case in cases:
        if not check(case, key):
            sys.exit(1)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    sys.path.insert(0, str(root.parent if root.name == "deployment" else root / "dialogdienst"))
    main()
