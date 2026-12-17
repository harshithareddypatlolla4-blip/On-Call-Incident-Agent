# 🤖 On-Call Incident Agent

**AI-powered incident analysis with persistent memory using Hindsight.**

## Overview

On-Call Incident Agent is an AI-powered tool designed to help engineering and DevOps teams analyze IT incidents, identify possible root causes, and recommend safe troubleshooting steps.

Unlike a basic AI assistant, it uses Hindsight to retain and recall historical incident knowledge, helping the agent learn from previous incident records.

## Features

- AI-powered incident severity classification.
- Possible root cause identification.
- Recommended troubleshooting steps.
- Incident prevention recommendations.
- Persistent memory using Hindsight.
- Historical incident recall.
- Engineer feedback and knowledge retention.
- Teach the Agent with confirmed incident details.

## Technology Stack

- Python
- Streamlit
- Groq AI
- Hindsight Memory
- GitHub

## How It Works

1. The engineer enters an incident description.
2. The agent searches Hindsight for relevant historical knowledge.
3. Groq AI analyzes the incident using the retrieved memories.
4. The application displays severity, possible causes, and recommendations.
5. New incident knowledge can be stored for future recall.

## Project Structure

```text
On-Call-Incident-Agent/
├── app.py
├── groq_brain.py
├── hindsight_memory.py
├── incident_agent.py
├── requirements.txt
├── test_groq.py
├── test_memory.py
└── .gitignore
```

## Setup

Clone the repository:

```bash
git clone https://github.com/harshithareddypatlolla4-blip/On-Call-Incident-Agent.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required API credentials in a local `.env` file:

```text
GROQ_API_KEY=your_groq_api_key
HINDSIGHT_BASE_URL=your_hindsight_base_url
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BANK_ID=your_hindsight_bank_id
```

Run the application:

```bash
streamlit run app.py
```

## Hindsight Integration

Hindsight is the persistent memory layer of this application.

The agent uses memory retention to store incident knowledge and memory recall to retrieve relevant historical incidents during future analysis.

This allows the agent to use past incident resolutions as context instead of treating every incident as completely new.

## Demo Data

The demonstration uses simulated incident descriptions and resolution records. These are for demonstration purposes and are not claims of real production incident resolution.

## Future Improvements

- Integration with monitoring and alerting platforms.
- Automated incident history dashboards.
- Support for additional database systems.
- Improved incident similarity matching.

## Author

Developed as an AI-powered Engineering and DevOps incident response project.
