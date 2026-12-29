# Research brief — unreviewed

Chronicle: A Unified Data, Post-Training, and Evaluation Framework for Real-Time Dual-Brain Voice Agents
Authors: Yangzhuo Li, Yifu Chen, Shengpeng Ji, Shangyue Jia, Hongchen Pan, Changhao Pan, Jingyu Lu, Tianle Liang, Haorong Ying, Wenrui Liu, Fei Liu, Sitong Cheng, Liumeng Xue, Lin Li, Qingyang Hong
Submitted: 2026-12-25T07:40:15Z
Source: https://arxiv.org/abs/2612.41890v1

AI-assisted draft based on the abstract only. Read the full paper, verify claims, and approve before posting. No publication occurred.

## Gist
The authors present Chronicle, a unified framework for data, post-training, and evaluation of real-time dual-brain voice agents. It includes WavAgentBench, a benchmark with 1,007 sandbox instances, and a data construction pipeline using agentic simulators. The framework uses multi-stage post-training with SFT and RL, incorporating novel techniques for credit assignment and error attribution. Post-trained models show significant improvements.

## Architecture interpretation
The architecture employs a dual-brain system: a real-time front-brain and an asynchronous back-brain. Data synthesis uses a closed-loop pipeline with agentic simulators. Post-training involves mixed SFT and RL, using Predicate Graph rewards and Sibling Branching for credit assignment.

## Conceptual flow — verify against full paper
Data Synthesis Pipeline
    ↓
Agentic User Simulator
    ↓
Live Sandbox Execution
    ↓
Multi-Stage Post-Training
    ↓
Evaluation on WavAgentBench

## Enterprise trade-off — hypothesis
Adopting a dual-brain architecture might increase system complexity and latency for real-time interactions, while asynchronous processing for the back-brain could introduce delays in complex task completion. Balancing these trade-offs is key for user experience.

## Proposed experiment — not executed
Compare a Chronicle-trained dual-brain agent against a single-brain agent on a set of 100 novel, multi-turn tool-use tasks. Metric: task success rate (defined by task completion within 5 minutes, accurate tool usage, and correct output). Hypothesis: The dual-brain agent will achieve a 15% higher success rate.

## Questions to verify
How does the proposed Sibling Branching counterfactual replay scale for error attribution in extremely complex, long-horizon tasks with numerous interacting tools?
