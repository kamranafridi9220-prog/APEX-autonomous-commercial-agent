
# APEX AI — Autonomous Commercial Agent

An AI-powered commercial intelligence platform designed
to support business development, corporate account
management and strategic commercial decision-making.

## Overview

APEX AI combines autonomous AI tool execution,
deterministic financial calculations, persistent
commercial memory and live UK procurement intelligence
within an interactive decision-support platform.

## Core Capabilities

- Autonomous AI tool calling and orchestration
- Commercial lead qualification and scoring
- Financial and profitability intelligence
- Commercial risk assessment
- Persistent SQLite memory
- Historical commercial scenario comparison
- Memory-augmented strategic reasoning
- Live UK public procurement discovery
- Interactive Streamlit executive dashboard
- FastAPI REST backend
- Automated regression testing

## System Architecture

    Commercial Opportunity / Procurement Data
                     |
                     v
           Commercial Intelligence Engines
          /          |           \
     Lead Scoring  Finance       Risk
          \          |           /
                     v
           Autonomous AI Agent
                     |
                     v
           Persistent SQLite Memory
                     |
                     v
         Memory-Augmented AI Reasoning
                     |
                     v
           Strategic Recommendations

## Technology Stack

- Python
- OpenAI Responses API
- Streamlit
- FastAPI
- SQLite
- Pandas
- Requests
- Pytest
- GitHub Codespaces

## Installation

    git clone https://github.com/kamranafridi9220-prog/APEX-autonomous-commercial-agent.git

    cd APEX-autonomous-commercial-agent

    python -m pip install -r requirements.txt

## API Configuration

Configure OPENAI_API_KEY as an environment variable
or GitHub Codespaces secret.

Never commit API credentials to the repository.

## Launch Dashboard

    python -m streamlit run app.py

## Launch REST API

    python -m uvicorn api:app --port 8000

Interactive API documentation:

    http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Function |
|--------|----------|----------|
| GET | / | System information |
| GET | /health | Health check |
| POST | /assess | Commercial assessment |
| GET | /memory | Historical intelligence |
| GET | /tenders | Live procurement discovery |

## Automated Testing

    python -m pytest test_apex.py -v

Initial regression test results: 9/9 passed.

## Live Procurement Intelligence

APEX retrieves published procurement notices from
the UK Government Find a Tender service.

Contains public sector information licensed under
the Open Government Licence v3.0.

## Responsible AI and Limitations

APEX is a commercial decision-support prototype,
not a substitute for professional due diligence.

Financial projections depend on supplied assumptions.
Risk and lead scores use prototype business rules.

Procurement discovery is limited by keyword matching
and API search coverage.

The application does not currently implement
production-grade authentication or access controls.
Run it in a private environment.

## Author

Kamran Khan

MSc Business Intelligence & Digital Marketing
Brunel University London

Commercial Intelligence | Applied AI Engineering |
Business Development | Autonomous Agent Systems

## Version

v1.0.0 — Initial Portfolio Release
