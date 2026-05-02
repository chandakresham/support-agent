# Multi-Domain Support Triage AI Agent

## Overview
This project implements a terminal-based AI agent that:
- Classifies support tickets
- Determines risk level
- Decides response vs escalation
- Uses RAG for grounded responses

## Tech Stack
- Python
- AWS Bedrock
- FAISS (vector search)

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Set AWS credentials

3. Run:
   python main.py

## Output
Generates output.csv with:
- Issue
- Subject
- Company
- Response
- Product Area
- Status
- Request Type
