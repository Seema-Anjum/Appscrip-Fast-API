from fastapi import FastAPI, HTTPException, Depends, Header, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.responses import PlainTextResponse
from app.search import fetch_market_news
from app.ai import generate_trade_report
import os

# ---------------- APP SETUP ----------------
app = FastAPI(
    title="Trade Opportunities API",
    description="AI-powered market analysis for Indian sectors",
    version="1.0"
)

# ---------------- RATE LIMITING ----------------
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return PlainTextResponse("Rate limit exceeded", status_code=429)

# ---------------- AUTH ----------------
API_KEY = os.getenv("API_KEY", "secret123")

def authenticate(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

# ---------------- VALIDATION ----------------
ALLOWED_SECTORS = {"pharmaceuticals", "technology", "agriculture"}

# ---------------- ENDPOINT ----------------
@app.get("/analyze/{sector}", response_class=PlainTextResponse)
@limiter.limit("5/minute")
async def analyze_sector(
    request: Request,
    sector: str,
    _: None = Depends(authenticate)
):
    sector = sector.lower()
    if sector not in ALLOWED_SECTORS:
        raise HTTPException(status_code=400, detail="Unsupported sector")
    
    # Fetch news
    try:
        news = await fetch_market_news(sector)
    except Exception:
        # fallback in case scraping fails
        news = [{"title": "Market growing rapidly", "snippet": "Opportunity in sector"}]

    snippets_text = "\n".join([f"- {n['title']}" for n in news])

    # Generate markdown report using AI
    report = await generate_trade_report(sector, snippets_text)

    return report
