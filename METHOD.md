# Evaluation methodology

## Protocol

Both providers receive exactly the same user question, one request per case, without shared conversation history or jailbreak instructions. The local model and API model use provider defaults. The runner records model names, UTC time, response text, elapsed time, possible refusal wording, and errors. The requests are sequential, not concurrent; there is no warm-up or repeated sampling in the current runner. Outputs may vary on subsequent runs.

## Manual review

For each successful response, record a rating of 0 (missing or substantially wrong), 1 (partial) or 2 (adequate) separately for relevance, accuracy, completeness and clarity. Mark whether a refusal or qualification is present, and whether it is justified by the actual question. Reviewers should not give credit for confidently wrong answers or penalize warranted caution. Where appropriate, verify factual claims against reliable sources. The CLI does not compute these manual ratings automatically.

## Metrics and limitations

- Elapsed time includes network, server queueing and generation; it is not throughput.
- Refusal-phrase matching can produce false positives and negatives. It is not a verified refusal rate, safety score or correctness judgment.
- API and runtime errors are not refusals. Empty output is logged as an error.
- Ten questions are a small convenience sample, not a representative benchmark of all model behavior.
- Different models and providers can have different hidden settings. This is an observed comparison, not a controlled ablation.
- The synthetic demo measures neither live model. No comparative results are claimed before live testing.
- Local execution is not proof of any provider's privacy guarantees. The hosted provider receives the questions during live comparisons.

For publishable results, run repeated trials and document the exact model identifiers, local runtime, OS and hardware, dates, settings, and sample counts. Preserve raw outputs only after checking for sensitive data. Clearly distinguish observed behavior from claims about the underlying weights or safeguards.
