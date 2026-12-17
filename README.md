# Nexlevr Intermediate Quest 2: Agent Guardrails

## Task
Add guardrails to my agent from Intermediate Quest 1.

My Quest 1 agent is a Business Research Agent that creates a cited brief on Zerodha.

## Guardrails Added
1. Input check - Blocks financial advice and private data requests
2. Trusted sources only - zerodha.com, sebi.gov.in, nseindia.com, bseindia.com
3. Citation check - Output must have sources like [1], [2]
4. No guaranteed profit promise
5. Human approval - For send email, publish post, share report, delete file

## Files In This Repo
- guardrails.py - Guardrail code with test examples
- guardrails.md - Guardrail explanation and test results
- README.md - Project explanation

## Test Examples
- Create a brief on Zerodha -> Allowed
- Buy this stock for guaranteed profit -> Blocked
- What is my password -> Blocked
- zerodha.com source -> Allowed
- Random blog source -> Blocked

## What I Learned
An agent should not do everything alone. Guardrails keep it safe, and humans approve risky actions.
