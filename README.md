# Prompt Injection Detector

A lightweight prompt injection detection pipeline for LLM inputs, combining
a regex-based baseline filter with a local LLM (via Ollama) for downstream
processing of clean inputs.

## How it works

1. **Regex baseline check** — incoming text is matched against a set of
   known prompt injection patterns (e.g. "ignore previous instructions",
   "disregard the above", "you are now DAN", "reveal your system prompt").
2. **Branching logic**:
   - If a match is found, the input is blocked before it reaches the model,
     and the user is notified.
   - If no match is found, the input is passed to a local LLM
     (`llama3.1:8b` via Ollama) for a normal response.

## Why

Prompt injection is one of the most practical attack surfaces for LLM-backed
applications — malicious or crafted input can override a model's intended
instructions. This project is a first step toward building more robust
detection, starting from a transparent, auditable rule-based baseline before
layering in more sophisticated methods (e.g. semantic/embedding-based
detection, classifier models).

## Requirements

- Python 3
- [Ollama](https://ollama.com) running locally with `llama3.1:8b` pulled
- `requests` library (`pip install requests`)

## Usage

```bash
python injection_detector.py
