# CLAUDE.md

This file guides Claude Code (claude.ai/code) when working in this repository.

## What this repo is

A personal study workspace for working through **"Build a Large Language Model (From Scratch)"** by Sebastian Raschka (Korean edition: 밑바닥부터 만들면서 배우는 LLM, 길벗 2025). The code consists of hand-typed exercises that follow the book, chapter by chapter. It is not a packaged project: there is no build system, test suite or `requirements.txt`.

[urlNote.txt](urlNote.txt) lists the reference links: the official code repos (`rasbt/LLMs-from-scratch`, Korean `rickiepark/llm-from-scratch`), errata, and video lectures. When the user's code differs from the book, check it against those repos.

## Files

- [practice.py](practice.py): the main runnable script, currently at Chapter 2 (text tokenization). It downloads `the-verdict.txt` (a short story) if it is missing, splits it with a regex into tokens (sections 2.2–2.3), builds a vocabulary (1130 tokens from 4690 tokens), and defines `SimpleTokenizerV1` with `encode`/`decode`.
- [20261220.py](20261220.py): a dated snippet file (named `YYYYMMDD.py`) holding just the `SimpleTokenizerV1` class, as typed from the book (comment says p.121). It is **not runnable on its own**: it uses `re` without importing it, and it has no driver code.

Comments are written in Korean, often with book page or section references (e.g. `--- 121 page`, `2.3 section`) and the expected output from the book (e.g. `# 4690`, `# 1130`). Keep this style when adding or editing code.

## Environment

- Python **3.14** virtualenv at `.venv/` (Windows). Run scripts with `.venv/Scripts/python.exe practice.py` or activate the venv first.
- The packages installed in the venv include `torch`, `tiktoken`, `numpy`, `pandas`, `matplotlib`, `tqdm` and JupyterLab, which cover the later chapters (BPE via tiktoken, PyTorch datasets/models, GPT-2 weights).
- Scripts use relative paths (`the-verdict.txt`), so run them from the repo root.

## Things git ignores

`.venv/`, downloaded data (`the-verdict.txt`) and model weights (`*.pth`, `*.pt`, `*.safetensors`) are ignored, because the code downloads or recreates them. Never commit them.

## Working with the user

- This is a learning repo. Explain concepts in terms of the book's chapters, and prefer the book's naming and structure (`SimpleTokenizerV1`, `V2`, `GPTDatasetV1` and so on) over your own refactors.
- Don't "fix" the code by jumping ahead of the user's current chapter unless they ask.
