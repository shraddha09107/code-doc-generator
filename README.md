<div align="center">

# 🧠 Code Documentation Generator using LLMs

### Turn undocumented, legacy code into clear, human-readable documentation — automatically.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Transformers](https://img.shields.io/badge/🤗-Transformers-yellow?style=flat-square)
![Model](https://img.shields.io/badge/Model-CodeT5--base-blue?style=flat-square)
![Dataset](https://img.shields.io/badge/Dataset-CodeSearchNet-orange?style=flat-square)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)
![Status](https://img.shields.io/badge/Status-In%20Progress-brightgreen?style=flat-square)

</div>

---

## ✨ What it does

Feed it a raw, undocumented function. Get back a clean, plain-English explanation of what it does.

<table>
<tr>
<th>🔴 Input (undocumented code)</th>
<th>🟢 Output (auto-generated)</th>
</tr>
<tr>
<td>

```python
def calculate_area(radius):
    return 3.14159 * radius * radius
```

</td>
<td>

> 📝 *"Calculates the area of a circle given its radius."*

</td>
</tr>
</table>

No more legacy codebases full of mystery functions and zero comments.

---

## 🗺️ How it works

```mermaid
flowchart LR
    A[📦 CodeSearchNet Dataset] --> B[🧹 Preprocess & Tokenize]
    B --> C[🤖 Fine-tune CodeT5]
    C --> D[📊 Evaluate — BLEU / ROUGE]
    D --> E[⚡ FastAPI Endpoint]
    E --> F[💻 Paste code → Get docs]
```

---

## 🧰 Tech Stack

| Layer | Tool |
|---|---|
| 🧠 Base model | [`Salesforce/codet5-base`](https://huggingface.co/Salesforce/codet5-base) |
| 📚 Dataset | [`code_search_net`](https://huggingface.co/datasets/code_search_net) |
| 🏋️ Training | Hugging Face `Transformers` + `Trainer` |
| 📏 Evaluation | BLEU, ROUGE |
| 🌐 Serving | FastAPI |
| 🎨 Frontend *(optional)* | React |

---

## 📁 Project Structure

```
code-doc-generator/
│
├── 📂 data/
│   ├── raw/                     # original dataset (auto-generated)
│   ├── processed/               # tokenized data (auto-generated)
│   └── legacy_samples/          # real legacy code for demo/testing
│
├── 📂 src/
│   ├── data_loader.py           # downloads CodeSearchNet
│   ├── preprocess.py            # cleans + tokenizes
│   ├── extract_legacy_code.py   # AST extractor for real repos
│   ├── train.py                 # fine-tunes CodeT5
│   ├── evaluate.py              # BLEU / ROUGE scoring
│   └── generate.py              # inference on new code
│
├── 📂 models/
│   └── codet5-doc-model/        # saved fine-tuned model
│
├── 📂 api/
│   └── main.py                  # FastAPI server
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Quick Start

<details>
<summary><b>1️⃣ Clone & Install</b></summary>

```bash
git clone https://github.com/<your-username>/code-doc-generator.git
cd code-doc-generator
pip install -r requirements.txt
```
</details>

<details>
<summary><b>2️⃣ Download the dataset</b></summary>

```bash
python src/data_loader.py
```
Pulls CodeSearchNet (Python) from Hugging Face → caches it in `data/raw/`.
</details>

<details>
<summary><b>3️⃣ Fine-tune the model</b></summary>

```bash
python src/train.py
```
Trains `codet5-base` on code → docstring pairs. Saves to `models/codet5-doc-model/`.
</details>

<details>
<summary><b>4️⃣ Evaluate performance</b></summary>

```bash
python src/evaluate.py
```
Outputs BLEU / ROUGE scores against ground-truth docstrings.
</details>

<details>
<summary><b>5️⃣ Generate docs for new code</b></summary>

```bash
python src/generate.py
```
</details>

<details>
<summary><b>6️⃣ Serve it as a live API</b></summary>

```bash
uvicorn api.main:app --reload
```
Visit **`http://localhost:8000/docs`** for the interactive Swagger UI.

**Try it:**
```bash
curl -X POST http://localhost:8000/generate-doc \
  -H "Content-Type: application/json" \
  -d '{"code": "def add(a, b): return a + b"}'
```
```json
{ "documentation": "Adds two numbers and returns the result." }
```
</details>

---

## 📊 Evaluation Metrics

| Metric | What it measures |
|---|---|
| **BLEU** | Word-level overlap between generated & reference docstrings |
| **ROUGE-L** | Overlap tolerant of word order — standard for summarization |

---

## 🔮 Roadmap

- [ ] Inline (line-level) comment generation, not just function-level docstrings
- [ ] Multi-language support (Java, JavaScript, Go)
- [ ] Upgrade to CodeLlama-7B + LoRA for richer generations
- [ ] React frontend — paste code, see docs live
- [ ] Benchmark on real legacy repositories (not just CodeSearchNet)

---

## 🔗 Resources

| Resource | Link |
|---|---|
| 🤗 Model | https://huggingface.co/Salesforce/codet5-base |
| 🤗 Dataset | https://huggingface.co/datasets/code_search_net |
| 📖 CodeXGLUE Benchmark | https://github.com/microsoft/CodeXGLUE |

---

<div align="center">

### 👩‍💻 Author
**Shraddha** — B.Tech (AI & ML), GLA University
*Building AI tools that make legacy code human-readable again.*

</div>
