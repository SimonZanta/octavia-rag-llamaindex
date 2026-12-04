<h1 align="center">Octavia RAG</h1>

<p align="center">
  <b>Ask questions about the Škoda Octavia III facelift (2.0 TDI) and get answers from its owner's manual, with page numbers.</b><br>
  A learning project for <a href="https://www.llamaindex.ai">LlamaIndex</a>.
</p>

## Manual

The manual is not in the repo. Download the [Škoda Octavia III facelift owner's manual (EN, 07-2019)](https://ownersmanuals.blob.core.windows.net/ownersmanuals/en/Octavia_5E/07-2019/OwnersManual.pdf) into `doc/`.

Other editions: replace `07-2019` in the link with `11-2016`, `02-2017`, `05-2017`, `11-2017`, `07-2018` or `11-2018`. Czech: replace `/en/` with `/cs/`.

## Run

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Built with

Python, [LlamaIndex](https://www.llamaindex.ai), [Gemini](https://ai.google.dev) or [Ollama](https://ollama.com).
