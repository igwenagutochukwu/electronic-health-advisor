# Electronic Health Advisor for Underserved Communities in Nigeria

A transparent, rule-based health chatbot that triages symptoms and gives primary care guidance to users with limited access to clinicians.

## Problem
Many underserved communities in Nigeria cannot easily reach a doctor for first advice. Algorithmic advice can help, but only if it is explainable, safe, and tells users when to escalate to human care.

## How it works
User enters symptoms separated by commas, for example:
`fever, headache, chills`

The system matches symptoms against transparent medical rules for malaria, typhoid, flu, diarrhoea, and hypertension warning signs, then gives plain-language advice and a warning for urgent care.

## Background
Built from my MSc research at Chukwuemeka Odumegwu Ojukwu University and published in 2025 in the International Journal of Computer Applications Technology and Research. The full system was evaluated on 100 simulated patient profiles, with 88% diagnostic agreement with licensed practitioners and 90% triage accuracy, and usability tested with 15 non-technical rural users.

## Run it
```bash
python health_advisor.py
