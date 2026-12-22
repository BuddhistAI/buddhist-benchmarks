#!/usr/bin/env python3
"""Small first test of the draft sets in drafts/: one model, no skill, one run, then the judge.

python3 harness/draft_test.py --languages bo-zh bo-ne bo-mn --model claude-opus-5-6 \
    --max-cost 8 --out out/

This costs money and needs an API key: OPENROUTER_API_KEY (used first if both are set) or
ANTHROPIC_API_KEY. Every finished call is written at once.
Before each call the script adds the highest possible price of that call to the money already spent.
If the sum is above --max-cost, it stops, so the limit holds. --dry-run makes no call.
Results of drafts are for checking the drafts only. They never go on a leaderboard.
"""
import argparse, json, os, subprocess, sys
from pathlib import Path

TASK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TASK / "scorer"))
import judge  # noqa: E402

# USD per million tokens (input, output), list prices read on 2026-12-22. OpenRouter lists the same.
PRICES = {"claude-opus-5-6": (4.0, 20.0), "claude-opus-5-5": (4.0, 20.0)}
MAX_OUT = 16000
# Through OpenRouter: the same model from Anthropic only, so every call has the same provider.
OPENROUTER_IDS = {"claude-opus-5-6": "anthropic/claude-opus-5.6", "claude-opus-5-5": "anthropic/claude-opus-5.5"}
OPENROUTER_OPTIONS = {"extra_body": {"provider": {"only": ["anthropic"], "allow_fallbacks": False}}}


def connect():
    """Returns the client, a function from our model id to the service's id, and extra request options."""
    import anthropic
    key = os.environ.get("OPENROUTER_API_KEY")
    if key:
        client = anthropic.Anthropic(api_key=None, auth_token=key, base_url="https://openrouter.ai/api")
        return client, OPENROUTER_IDS.__getitem__, OPENROUTER_OPTIONS
    return anthropic.Anthropic(), str, {}


class Budget:
    def __init__(self, limit):
        self.limit, self.spent = limit, 0.0

    def check(self, model, chars, max_out):
        pin, pout = PRICES[model]
        # At most one token per UTF-8 byte is a safe upper limit for the input.
        worst = (chars * pin + max_out * pout) / 1e6
        if self.spent + worst > self.limit:
            sys.exit(f"Stopped: ${self.spent:.2f} spent, the next call could pass the limit of ${self.limit:.2f}")

    def add(self, model, usage):
        pin, pout = PRICES[model]
        cost = (usage.input_tokens * pin + usage.output_tokens * pout) / 1e6
        self.spent += cost
        return round(cost, 6)


def nbytes(*parts):
    return sum(len(p.encode("utf-8")) for p in parts) + 4000  # 4000 for the schema and message overhead


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--languages", nargs="+", required=True)
    ap.add_argument("--model", default="claude-opus-5-6", choices=sorted(PRICES))
    ap.add_argument("--max-cost", type=float, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    names = {f"bo-{l['code']}": l["target"] for l in json.loads((TASK / "shared/bo/languages.json").read_text(encoding="utf-8"))["languages"]}
    unknown = [l for l in a.languages if l not in names]
    if unknown:
        sys.exit(f"No draft set for: {', '.join(unknown)}")
    budget, client = Budget(a.max_cost), None
    if not a.dry_run:
        client, service_id, options = connect()
    out = Path(a.out)
    for lang in a.languages:
        folder = out / lang
        folder.mkdir(parents=True, exist_ok=True)
        data = TASK / "drafts" / lang / "test.jsonl"
        items = judge.load(data)
        system = (f"Translate this classical Tibetan text into {names[lang]}. "
                  "Answer with the translation only, with no notes and no Tibetan text.")
        with open(folder / "predictions.jsonl", "w", encoding="utf-8") as preds, \
                open(folder / "judgments.jsonl", "w", encoding="utf-8") as judged, \
                open(folder / "calls.jsonl", "w", encoding="utf-8") as calls:
            for item in items:
                source = item["input"]["source"]
                budget.check(a.model, nbytes(system, source), MAX_OUT)
                if a.dry_run:
                    print(lang, item["id"], nbytes(system, source))
                    continue
                r = client.messages.create(model=service_id(a.model), max_tokens=MAX_OUT, system=system,
                                           messages=[{"role": "user", "content": source}],
                                           output_config={"effort": "medium"}, **options)
                cost = budget.add(a.model, r.usage)
                calls.write(json.dumps({"id": item["id"], "step": "translate", "model": a.model, "stop_reason": r.stop_reason,
                                        "input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens, "usd": cost}) + "\n")
                calls.flush()
                if r.stop_reason != "end_turn":
                    sys.exit(f"{lang} {item['id']}: the model stopped with {r.stop_reason}; stop and report it")
                text = "".join(b.text for b in r.content if b.type == "text").strip()
                preds.write(json.dumps({"id": item["id"], "output": text}, ensure_ascii=False) + "\n")
                preds.flush()
                budget.check(judge.DEFAULT_MODEL, nbytes(judge.SYSTEM, judge.prompt(item, text)), MAX_OUT)
                r, labels = judge.judge_item(client, service_id(judge.DEFAULT_MODEL), item, text, **options)
                cost = budget.add(judge.DEFAULT_MODEL, r.usage)
                calls.write(json.dumps({"id": item["id"], "step": "judge", "model": judge.DEFAULT_MODEL, "stop_reason": r.stop_reason,
                                        "input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens, "usd": cost}) + "\n")
                calls.flush()
                judged.write(json.dumps({"id": item["id"], "judge_version": judge.JUDGE_VERSION, "model": judge.DEFAULT_MODEL, **labels},
                                        ensure_ascii=False) + "\n")
                judged.flush()
        if not a.dry_run:
            s = subprocess.run([sys.executable, str(TASK / "scorer/score.py"), "--language", lang, "--data", str(data),
                                "--predictions", str(folder / "predictions.jsonl"), "--judgments", str(folder / "judgments.jsonl")],
                               capture_output=True, text=True, check=True).stdout
            (folder / "scores.json").write_text(s, encoding="utf-8")
            print(lang, "unit_coverage", json.loads(s)["unit_coverage"], f"spent so far ${budget.spent:.2f}")


if __name__ == "__main__":
    main()
