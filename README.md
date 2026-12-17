# Ride-Hailing Trip Analyzer

## Problem and Dataset Source
Operations analysts need to see demand peaks, fare patterns and service issues from trip data. Data: synthetic, created by `generate_data.py`.

## AI Workflow and Prompts
pandas computes all figures, then small summary tables go to the model. See `prompts/prompts.md`.

## Model Used
openai/gpt-oss-20b via Groq API

## Test Results
See `test-log.md`. All 14 tests passed.

## Improvement and Re-test
The terminal showed a use_container_width deprecation warning. I replaced it with width="stretch", re-ran the app, and the charts loaded without the warning.

The AI brief wrote times like "19 p.m." and left out the busiest hours. I updated BRIEF_PROMPT, generated the brief again, and it showed 24-hour times and the busiest hours.

## Responsible AI Checks
All figures are computed in pandas. AI writes text only and may be wrong. Review all AI output before use. No individual rider or driver profiling. Use synthetic or public non-personal data only.

| # | Figure quoted in the brief | Value in brief | Value checked by hand | Match? |
|---|---|---|---|---|
| 1 | Overall cancellation rate | 7.6% | 46 / 602 = 7.6% | Yes |
| 2 | Overall low-rating share | 10.3% | 52 / 507 = 10.3% | Yes |
| 3 | Guindy 20:00 average daily requests | 1.71 | 12 / 7 = 1.71 | Yes |

## Live App Link
[_Add link._](https://ride-analyzer-7uwn39gq2z7gwedeqxzerj.streamlit.app/)
