# Research brief — unreviewed

ReDAPT: Recurrent Depth Adaptation for Large Reasoning Models
Authors: Yecheng Wu, Song Han, Han Cai
Submitted: 2026-12-28T07:23:25Z
Source: https://arxiv.org/abs/2612.44397v1

AI-assisted draft based on the abstract only. Read the full paper, verify claims, and approve before posting. No publication occurred.

## Gist
The paper proposes ReDAPT, a two-stage method to convert non-recurrent Transformers into looped models by adding recurrent passes through middle layers. It uses Supervised Fine-Tuning (SFT) for initial adaptation and On-Policy Distillation (OPD) for enhanced reasoning, showing significant gains on math and code tasks across various model families.

## Architecture interpretation
ReDAPT provides a post-hoc method to inject recurrence into pretrained dense and MoE Transformers. It uses SFT to enable the model to leverage extra depth and OPD to optimize its reasoning with this new structure.

## Conceptual flow — verify against full paper
No linear flow inferred from the abstract.

## Enterprise trade-off — hypothesis
This approach offers a way to enhance existing models with minimal architectural change by adding recurrent computation. The tradeoff involves increased inference latency due to multiple passes per layer, versus potential gains in reasoning capability.

## Proposed experiment — not executed
Compare ReDAPT-adapted Ministral 3B (SFT+OPD) against a baseline Ministral 3B trained with the same compute budget. Evaluate on a diverse set of competitive math problems, measuring accuracy. The question is: does ReDAPT lead to a statistically significant accuracy improvement for the same compute?

## Questions to verify
How does ReDAPT's effectiveness vary with the number of recurrent passes? What is the precise computational overhead for different model sizes and pass counts? Does the effectiveness of SFT and OPD stages generalize to other reasoning tasks beyond math and code?
