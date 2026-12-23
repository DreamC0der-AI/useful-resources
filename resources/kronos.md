---
title: Kronos — open-source foundation model for financial candlesticks (K-lines)
url: https://github.com/shiyu-coder/Kronos
topic: ai-models
tags: [machine-learning, time-series, forecasting, finance, quant, foundation-model, transformer, pytorch, hugging-face, open-source]
summary: MIT-licensed family of decoder-only foundation models pre-trained on K-line (OHLCV) data from 45+ global exchanges, with open weights on Hugging Face, a simple Python predictor API and fine-tuning scripts (AAAI 2026).
date_added: 2026-12-17
type: model
author: shiyu-coder (NeoQuasar)
---

Two-stage design: a tokenizer quantizes continuous OHLCV candlesticks into hierarchical discrete tokens, then an autoregressive Transformer is pre-trained on those tokens, so one model serves many quantitative tasks (mainly price/volume forecasting).

Model zoo (on the Hugging Face Hub under `NeoQuasar/`):
- Kronos-mini: 4.1M params, 2048 context, uses Kronos-Tokenizer-2k.
- Kronos-small: 24.7M params, 512 context.
- Kronos-base: 102.3M params, 512 context.
- Kronos-large (499.2M) is described in the paper but its weights are not released.

How to use (Python 3.10+, `pip install -r requirements.txt`):
- Load `KronosTokenizer.from_pretrained("NeoQuasar/Kronos-Tokenizer-base")` and `Kronos.from_pretrained("NeoQuasar/Kronos-small")`, wrap them in `KronosPredictor(model, tokenizer, max_context=512)`.
- Call `predict(df, x_timestamp, y_timestamp, pred_len=...)` with a pandas DataFrame of `open/high/low/close` (volume and amount optional); `predict_batch` forecasts many series at once on GPU.
- Fine-tuning pipeline included, with a Qlib example on Chinese A-share data plus a simple backtest.

Links: paper on arXiv (2508.02739); live BTC/USDT 24h forecast demo at shiyu-coder.github.io/Kronos-demo.

Caveat: research model, not trading advice. The authors note the fine-tuning/backtest pipeline is a demo, not a production trading system.
