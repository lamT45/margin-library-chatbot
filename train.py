"""Train a small bag-of-words neural intent classifier using only Python."""
import json
import math
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tokens(text):
    return re.findall(r"[a-z]+", text.lower())


def features(text, vocab):
    words = set(tokens(text))
    return [i for i, word in enumerate(vocab) if word in words]


def forward(model, indices):
    hidden = [math.tanh(b + sum(row[i] for i in indices))
              for row, b in zip(model["w1"], model["b1"])]
    logits = [b + sum(w * h for w, h in zip(row, hidden))
              for row, b in zip(model["w2"], model["b2"])]
    exps = [math.exp(x - max(logits)) for x in logits]
    return hidden, [x / sum(exps) for x in exps]


def main():
    data = json.loads((ROOT / "data.json").read_text())
    labels = sorted(data)
    vocab = sorted({w for examples in data.values() for s in examples for w in tokens(s)})
    rng = random.Random(42)
    def matrix(rows, cols):
        return [[rng.uniform(-0.1, 0.1) for _ in range(cols)] for _ in range(rows)]
    size = 16
    model = dict(labels=labels, vocab=vocab, w1=matrix(size, len(vocab)),
                 b1=[0.0]*size, w2=matrix(len(labels), size), b2=[0.0]*len(labels))
    examples = [(features(s, vocab), labels.index(label))
                for label, rows in data.items() for s in rows]
    rate = 0.035
    for _ in range(180):
        rng.shuffle(examples)
        for indices, target in examples:
            hidden, probs = forward(model, indices)
            delta = [p - (i == target) for i, p in enumerate(probs)]
            dh = [sum(model["w2"][j][k]*delta[j] for j in range(len(labels))) * (1-hidden[k]**2)
                  for k in range(size)]
            for j, error in enumerate(delta):
                model["b2"][j] -= rate*error
                for k, h in enumerate(hidden):
                    model["w2"][j][k] -= rate*error*h
            for k, error in enumerate(dh):
                model["b1"][k] -= rate*error
                for i in indices:
                    model["w1"][k][i] -= rate*error
    test = json.loads((ROOT / "test.json").read_text())
    results = []
    for label, rows in test.items():
        for text in rows:
            _, probs = forward(model, features(text, vocab))
            predicted = labels[max(range(len(labels)), key=probs.__getitem__)]
            results.append(dict(text=text, actual=label, predicted=predicted))
    report = dict(test_count=len(results), accuracy=sum(r["actual"] == r["predicted"] for r in results)/len(results), results=results)
    (ROOT / "model.json").write_text(json.dumps(model, separators=(",", ":")))
    (ROOT / "evaluation.json").write_text(json.dumps(report, indent=2))
    print("Holdout accuracy:", report["accuracy"], "on", len(results), "examples")


if __name__ == "__main__":
    main()
