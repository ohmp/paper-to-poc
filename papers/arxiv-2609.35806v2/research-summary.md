# Research brief — unreviewed

From Lexical Baselines to Agentic Retrieval-Augmented Generation: Structured Skill and Responsibility-Level Extraction with the SFIA Framework
Authors: Ranuga Disansa, U. S. Samarasinghe, Lasith Gunawardena
Submitted: 2026-09-19T07:58:51Z
Source: https://arxiv.org/abs/2609.35806v2

AI-assisted draft based on the abstract only. Read the full paper, verify claims, and approve before posting. No publication occurred.

## Gist
The authors tackle automated skill extraction, aiming to map unstructured text to the SFIA framework's defined skills and responsibility levels. They explore retrieval and agentic LLM strategies, comparing accuracy and identifying that explicit level prediction is crucial for reliability.

## Architecture interpretation
Agentic RAG architectures can be decomposed into specialized roles (retriever, matcher, verifier). Explicitly predicting the responsibility level alongside the skill, rather than relying on similarity, improves accuracy for structured SFIA mapping. Retrieval-first approaches are better for recall, while generative methods offer higher precision.

## Conceptual flow — verify against full paper
Text Input
    ↓
Skill and Level Prediction
    ↓
SFIA Mapping
    ↓
Output

## Enterprise trade-off — hypothesis
Balancing precision and recall in skill extraction is key. Highly specialized agentic systems might increase latency without proportional accuracy gains, suggesting simpler, explicit decision-making models could be more efficient for large-scale SFIA mapping.

## Proposed experiment — not executed
Compare a zero-shot LLM with schema constraints against a simple TF-IDF retrieval baseline on a public job description dataset. Measure F1 score for correctly identifying (skill, level) pairs using SFIA v9. Question: Can a zero-shot LLM outperform TF-IDF on structured SFIA skill extraction?

## Questions to verify
How does the agentic pipeline's skill extraction perform on diverse, real-world job profiles beyond the tested European ICT roles? What is the impact of SFIA version updates on the accuracy of these extraction strategies?
