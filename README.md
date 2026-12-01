# DBT-Based Emotion Regulation Coach Agent

![LangGraph](https://img.shields.io/badge/LangGraph-0.2-green)
![HuggingFace](https://img.shields.io/badge/Emotion-distilRoBERTa-yellow)
[![AGXmart](https://agxmart.com/badge/agents/emotion-regulation-coach-agent.svg)](https://agxmart.com/agents/emotion-regulation-coach-agent)

LangGraph agent that detects emotional intensity and selects **DBT emotion regulation strategies** based on intensity level. Tracks before/after intensity to measure strategy effectiveness.

## Strategy Matrix

| Intensity | Strategy | DBT Module |
|---|---|---|
| 7-10 (high) | TIPP Skills | Distress Tolerance |
| 4-6 (medium) | ACCEPTS | Distress Tolerance |
| 1-3 (low) | Mindful Observation | Mindfulness |

Based on Linehan's DBT Skills Training Manual (2015). Grounded in the principle that high-intensity emotions require physiological regulation before cognitive coping is possible.
