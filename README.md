LeadGen and SEO Content Engine Logic
This repository contains a Python-based automation suite designed for high-scale B2B lead generation and data-driven SEO content production. The system is engineered to outmaneuver organic competitors by bridging the gap between raw inventory data and strategic storytelling.

Core Modules
1. Lead Generation Engine (lead_gen.py)
Automates the capture and management of B2B lead data directly into Google Sheets.

Features: Automated spreadsheet updates, data cleaning, and integration with OpenAI for lead prioritization.

Tech: Google Sheets API, OpenAI API.

2. SEO Content Workflow (main.py)
A proprietary "Content Factory" logic designed for the 2026 Dubai corporate market.

SERP Analysis: Live scraping of Page 1 organic leaders via RapidAPI to identify structural gaps.

Intent Discovery: Integration with AlsoAsked API to capture real-time user search intent.

Agentic Synthesis: GPT-4o-driven drafting with a strict 50+ word brand-voice blacklist to ensure human-centric output.

Automated Delivery: Direct-to-Google Docs formatting and internal linking injection.

Project Architecture
The engine follows a multi-stage logic gate system:

Input: Primary keyword (e.g., "Corporate Gifting Dubai").

Research: Live competitor scraping and PAA (People Also Asked) intent mapping.

Refinement: SME-led question generation and E-E-A-T alignment.

Execution: Automated document creation via Google Workspace APIs.

Tech Stack
Language: Python 3.11+

APIs: OpenAI (GPT-4o), RapidAPI (Google SERP), AlsoAsked (Search Intent), Google Sheets/Docs.

Security: Environment variable management via python-dotenv for API key protection.
