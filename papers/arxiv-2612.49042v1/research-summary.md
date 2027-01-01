# Research brief — unreviewed

Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions
Authors: Zihan Chen, Di Zhu, Zixuan Li, Lei Nico Zheng
Submitted: 2026-12-30T18:24:34Z
Source: https://arxiv.org/abs/2612.49042v1

AI-assisted draft based on the abstract only. Read the full paper, verify claims, and approve before posting. No publication occurred.

## Gist
The paper investigates whether AI agents primarily ask clarifying questions or confirm predefined options, analyzing user interactions with LLM agents. Results show developers often select the agent's first option, while general users and simulators behave differently, with simulators exhibiting a bias towards selecting the first option.

## Architecture interpretation
LLM agents used in interactive scenarios should be designed to better understand user intent beyond simply presenting pre-defined options. The choice of how to present and handle user responses to clarifying questions significantly impacts interaction dynamics and task completion.

## Conceptual flow — verify against full paper
User provides underspecified request
    ↓
AI agent generates clarifying question with options
    ↓
User responds to clarifying question
    ↓
AI agent processes response and continues task

## Enterprise trade-off — hypothesis
AI agents offering many predefined choices might increase efficiency for some users but risk alienating others who prefer open-ended interaction. Balancing pre-scripted responses with genuine inquiry is key to user satisfaction and task success.

## Proposed experiment — not executed
A potential POC could involve using a public dataset of human-AI chat logs to train a model predicting user selection of the first option vs. a custom response. The baseline would be a simple first-option selection rate. A falsifiable question: Can a model predicting user response preference improve upon the first-option baseline by at least 5%?

## Questions to verify
How does the presentation order of options influence user choice across different user demographics and task complexities? Do user simulators accurately reflect human behavior in complex multi-turn clarification dialogues?
