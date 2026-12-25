# Margin — Library intent chatbot

A standalone conversational demo using a trained, single-hidden-layer neural network for English library-service intents. The model uses binary bag-of-words features, tanh activation and softmax output. Replies are predefined for a fictional library.

## Run

Open `demo.html` in a browser. No server, API key or dependency is required.

## Reproduce

```bash
python train.py
python build.py
```

Training uses the Python standard library and a fixed random seed. `data.json` contains 36 authored training examples and `test.json` contains 12 held-out examples. `evaluation.json` records predictions and accuracy. This small test set is illustrative and cannot establish real-world performance. Scores are uncalibrated and the fallback threshold is heuristic.

For browser interaction checks, run `node test_demo.cjs`. Open `demo.html` for the working chat. Opening `template.html` locally redirects to the generated demo.

## Files

- `train.py` trains and evaluates the network.
- `model.json` stores learned weights and vocabulary.
- `template.html` defines the interface and browser inference.
- `build.py` embeds the model into `demo.html`.

## Limitations

Unknown words are ignored. The classifier can misroute unfamiliar or multi-intent questions. Expand the dataset and evaluate on independently collected questions before deploying.
