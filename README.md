# Trade Opportunities API

## Overview
This FastAPI service provides **trade opportunity insights** for Indian sectors.  
It fetches current market news and uses AI (placeholder for Gemini/OpenAI) to generate **structured markdown reports**.

### Supported Sectors
- Pharmaceuticals
- Technology
- Agriculture

---

## Features
- Auth via API key (`X-API-Key`)
- Rate limiting: 5 requests per minute
- Input validation for sectors
- Async news fetching
- AI-powered markdown report generation

---

## Setup Instructions

1. **Clone the repo**
```bash
git clone <repo-url>
cd TradeOpportunitiesAPI

## Install dependencies 
pip install -r requirements.txt

## set API key
export API_KEY=secret123

### run the server 
uvicorn app.main:app --reload

## Usage

### Endpoint:

GET /analyze/{sector}


Headers:

X-API-Key: secret123


Example:

GET http://127.0.0.1:8000/analyze/pharmaceuticals


### Response: Markdown report including:

Sector Overview

Market Trends

Trade Opportunities

Risks

Short-Term Outlook