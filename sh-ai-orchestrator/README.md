# sh.ai: Autonomous Cloud Ops Orchestrator
**Built for Hack2Skill GenAI Hackathon - Google Cloud Cohort 1**

## Overview
sh.ai is a multi-agent system designed for Senior Engineers to manage high-stakes workflows. 
It utilizes **Vertex AI ADK** for orchestration, **MCP** for tool connectivity, 
and **AlloyDB AI** for persistent semantic memory.

## Core Requirements Met:
- **Primary Agent:** Orchestrator built using Gemini 1.5 Pro via ADK.
- **Sub-Agents:** Calendar Agent and Task Agent via MCP Servers.
- **Structured Data:** Integration with AlloyDB for vector-based retrieval.
- **Deployment:** Containerized for Google Cloud Run (API-based).

## Setup
1. `pip install -r requirements.txt`
2. `uvicorn app.main:app --reload`