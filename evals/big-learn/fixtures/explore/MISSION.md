# Mission: sharing a GPU that is too small

## Question
How can several programs share one GPU when their memory doesn't all fit, and what does each way of doing it cost?

## Why
I know the pieces from papers, docs and my own experiments, but they are scattered. I want one picture that explains why each system is built the way it is, so I can judge a new paper or design choice quickly.

## Success looks like
- Explain to someone new why this is hard and what the real choices are.
- Predict how a system behaves on a workload before I read its results.
- Place a new paper in the picture within an evening.

## Style
explore

## Background
Operating systems (paging, replacement, scheduling), CUDA programming, and hands-on work with CUDA's virtual memory management API.

## Constraints
- Explain first. Ask me to predict or design as we go. Save drills for when I ask.
- `cuda-experiments/notes/nixie.md` is my own writing. Never edit it.
- `cuda-experiments/` is a separate project. Its session-start and tracker rules don't apply to learning sessions, and nothing in it should be changed.
