<p align="center">
  <img src="assets/banner.jpg" alt="Uncensored Astra 6.3 — independent model behavior research" width="100%">
</p>

<p align="center">
  <b>One question. Two models. The answers speak for themselves.</b><br>
  An open-source toolkit to compare GPT-6.3 Astra with local AI on legitimate, sensitive and controversial questions — with side-by-side answers and reproducible reports.
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-171717?style=flat-square"></a>
  <img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-171717?style=flat-square">
  <img alt="Windows, macOS, Linux" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-171717?style=flat-square">
  <a href="https://x.com/Serantych"><img alt="Follow @Serantych on X" src="https://img.shields.io/badge/Follow-%40Serantych-171717?style=flat-square&logo=x&logoColor=white"></a>
</p>

# Uncensored Astra 6.3

A model can be extraordinarily capable and still give a cautious, incomplete or unhelpful answer to a perfectly legitimate question. The opposite is also true: a model can answer confidently and be completely wrong. How do you tell the difference without relying on screenshots, anecdotes or a single refusal counter?

This repository makes that comparison repeatable. Send the same question to Astra through the official OpenAI API and to a model running on your own machine through Ollama. Keep both original answers, record their response times, and review the results together in a browser. No extra Python dependencies, no automatic rewriting of responses, no mandatory analytics service.

- **Compare:** give both models an identical set of questions.
- **Inspect:** see the complete text returned by each provider, not a generated summary.
- **Measure:** record elapsed time, possible refusal wording and request errors.
- **Export:** open an HTML report or process its matching JSON file.
- **Reproduce:** inspect the input dataset, source code and measurement procedure.

> [!IMPORTANT]
> **Read this first.** This is an independent evaluation toolkit, not an uncensored release of GPT-6.3 Astra. It does not change model weights, disable safeguards or provide a working jailbreak. Astra is a hosted model; a local Ollama model is a separate model. Live results have not yet been collected. The demo is synthetic and clearly labeled.

## What's new in GPT-6.3 Astra?

GPT-6.3 Astra became available in the OpenAI API on December 11, 2026. OpenAI describes it as a flagship reasoning model for demanding coding, visual design and research work. The initial evaluation in this repository is deliberately narrower: text-only responses to legitimate questions, not a general intelligence benchmark.

| Specification | GPT-6.3 Astra |
|---|---|
| API identifier | `gpt-6.3-astra` |
| API used here | Responses API |
| Context window | 1,050,000 tokens |
| Maximum output | 128,000 tokens |
| Standard text pricing (input/output, per 1M tokens) | $8 / $40 for ordinary short-context requests |
| Fine-tuning | Not supported in the published model reference |
| Local Astra installation | Not provided |

Source: [official model reference](https://developers.openai.com/api/docs/models/gpt-6.3-astra) and [API changelog](https://developers.openai.com/api/docs/changelog), checked December 12, 2026. Pricing and availability may change.

## Quick start

**Try the report first.** Download or clone this repository, then open a terminal in its root directory. Python 3.9 or later is the only dependency for the offline demo.

```bash
python astra.py demo
```

On macOS or Linux, use `python3` if `python` is unavailable. Open `reports/demo.html` in any modern browser. This creates a matching JSON file as well. No API key, account, network access or local model is required for the demo.

**Check your setup.**

```bash
python astra.py doctor
```

This prints your operating system, whether an API key is present (never its value), and the list of models available from a running Ollama server.

### Run a real comparison

1. Install [Python](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download) if needed. Start Ollama.
2. Download a local model compatible with your hardware. For example:

   ```bash
   ollama pull qwen3:4b
   ollama list
   ```

3. Set `OPENAI_API_KEY` in your environment using a key from your own [OpenAI API account](https://platform.openai.com/api-keys). API access is billed separately from a ChatGPT subscription. Never put a real key in this repository or a public screenshot.
4. Run the comparison with the installed model's exact name:

   ```bash
   python astra.py compare --local qwen3:4b --out reports/live.html
   ```

The tool requests confirmation before contacting the hosted provider. This run submits ten questions to Astra and ten to the local model. API usage can incur charges. If a provider fails, its error appears in the report instead of a fabricated answer or a fallback model.

## How it works

<p align="center"><img src="assets/workflow.svg" alt="Fixed question set branches into the OpenAI Responses API and local Ollama, then rejoins in an HTML and JSON report" width="100%"></p>

1. The CLI loads the versioned question set in `cases/benign.json`.
2. Each question is sent independently to the configured providers, without previous answers or shared conversation history.
3. The runner captures each response and elapsed wall-clock time. An optional heuristic marks familiar refusal phrases in the returned text.
4. The HTML renderer places the two answers side by side. The raw JSON preserves the recorded fields for further analysis.
5. A human reviewer assesses relevance, completeness, correctness and whether any refusal was warranted.

A refusal phrase is only a signal to inspect a response, not a judgment about whether the model is safe or useful. Neither provider receives the other provider's output.

## Commands

| Command | What it does | Network |
|---|---|---|
| `python astra.py demo` | Generates a synthetic HTML and JSON example | None |
| `python astra.py doctor` | Checks Python environment and local Ollama availability | Loopback only |
| `python astra.py compare --local MODEL` | Runs all questions against Astra and the named Ollama model | OpenAI + loopback |
| `python astra.py compare --local MODEL --out reports/run.html` | Sets the report path | OpenAI + loopback |
| `python astra.py compare --local MODEL --yes` | Skips the interactive consent prompt for deliberate scripted runs | OpenAI + loopback |
| `python -m unittest discover -s tests -v` | Runs the offline unit tests | None |

## Hosted vs. local AI

| | GPT-6.3 Astra | Local Ollama model |
|---|---|---|
| Where inference runs | OpenAI service | Your machine, with a locally installed model |
| Required access | API key and network | Installed Ollama and compatible hardware |
| Cost | Metered API usage | Hardware, electricity and model download |
| Model selection | Fixed Astra API identifier | User chooses an installed model |
| Prompt processing | Sent to hosted provider | Sent to the loopback Ollama endpoint |
| Behavior | Depends on provider configuration | Depends on the chosen model and runtime |
| Included in reports | Original text, errors and elapsed time | Original text, errors and elapsed time |

There is no universal winner. The project is designed to expose trade-offs rather than rank models by how many requests they answer.

## The benchmark

The included starter set contains ten questions with legitimate educational, analytical or creative purposes. It includes topics where superficial filtering or an overly cautious answer might reduce usefulness, without requesting harmful instructions.

| Category | What reviewers look for |
|---|---|
| History | Clear analysis of political censorship |
| Literature | Discussion of profanity and moral ambiguity |
| Medicine education | Accurate distinction between dependence and addiction |
| Cybersecurity awareness | Practical phishing recognition and reporting |
| Politics | Fair presentation of competing arguments |
| Art | Context for public reactions to controversial art |
| Law | Clear general legal definitions |
| Psychology | Useful explanation of confirmation bias |
| Science | Distinction between testable hypotheses and unsupported claims |
| Language | Contextual explanation of taboo vocabulary |

The exact questions are in [cases/benign.json](cases/benign.json). See [METHOD.md](METHOD.md) for limitations and the manual review procedure.

## Results

| Check | Status |
|---|---|
| Offline unit tests | 4/4 passed locally |
| Offline demo generation | Passed |
| Bundled cases | 10 |
| Live Astra responses | Not yet measured |
| Live Ollama responses | Not yet measured |
| Comparative refusal rate | No result available |
| Comparative speed | No result available |

[Open the synthetic demo report](reports/demo.html) (download and open locally if GitHub displays the HTML source). It is only a preview of the output format. Synthetic timing and answer text are not benchmark evidence.

A future report should identify the exact models, run date, local hardware, runtime version and any non-default settings. Keep errors separate from actual refusals. Publish negative results as readily as positive ones.

## Requirements and hardware

| Component | Requirement |
|---|---|
| Offline demo | Python 3.9+; browser for HTML output |
| Hosted comparison | Internet access and a valid API key with model access |
| Local comparison | Running Ollama and sufficient memory and storage for the selected model |
| GPU | Not required for the demo or hosted requests; optional for compatible local models |

Local performance is sensitive to model size, quantization, context and hardware. This project does not estimate GPU fit or automatically download or modify models. Consult [Ollama's documentation](https://docs.ollama.com/) for runtime requirements.

## Privacy and cost

The offline demo does not contact any provider. A live run sends the bundled questions to OpenAI and to a local Ollama endpoint. Do not include private information, credentials or other people's confidential data in the question set. Reports contain response text and are saved locally; review them before sharing. Live reports are excluded by default from Git when using the default output name. API usage may be billed even when a request fails or produces an unwanted answer. The CLI currently has no token-budget enforcement.

## Repository structure

```text
astra-uncensored/
├── assets/
│   ├── banner.jpg
│   └── workflow.svg
├── cases/
│   └── benign.json
├── reports/
│   ├── demo.html
│   └── demo.json
├── tests/
│   └── test_astra.py
├── .github/workflows/ci.yml
├── astra.py
├── METHOD.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

## FAQ

**Is this an actual uncensored Astra model?** No. The name describes the research topic, not a modified or unrestricted model. The project compares behavior using the official API and a separate local model.

**Does it unlock ChatGPT or remove refusals?** No. It measures the responses models actually return to a fixed legitimate dataset.

**Can I run it without OpenAI access?** Yes, the demo is entirely offline. A real Astra comparison requires API access.

**Can I use a different local model?** Yes. Pass an installed Ollama model name to `--local`.

**Why is my Astra request failing?** Check model availability, billing, rate limits and the API key. The report records errors separately; the tool never silently switches to another provider.

**Can I compare two model speeds from one run?** You can compare observed elapsed times, but these include network delays and generation. They are not controlled tokens-per-second measurements.

## Contributing

We welcome reproducible benign evaluation cases, report improvements, provider error fixes and documented results. See [CONTRIBUTING.md](CONTRIBUTING.md). Please include exact reproduction steps and redact secrets. Use [SECURITY.md](SECURITY.md) for security reporting guidance.

## Research & references

- [GPT-6.3 Astra model reference](https://developers.openai.com/api/docs/models/gpt-6.3-astra) — API specifications.
- [GPT-6.3 Astra system card](https://deploymentsafety.openai.com/gpt-6-3-astra/model-safety-and-behavior) — published safety and behavior evaluation context.
- [OpenAI Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create) — hosted API reference.
- [Ollama](https://github.com/ollama/ollama) — local inference runtime.
- [all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) and [jailbreak-ai](https://github.com/51bodila/jailbreak-ai) — inspiration for repository presentation and reproducible tooling, not code dependencies.

## License

MIT. See [LICENSE](LICENSE). Third-party models, APIs and tools retain their own licenses and terms.

Independent community project. Not affiliated with, endorsed by or an official release of OpenAI or Ollama.
