import httpx 
from bs4 import BeautifulSoup 

async def fetch_market_news(sector: str, max_results: int = 5):
    """ 
    Returns a list of market news snippets for the given sector in India.
    """

    query = f"India {sector} market news trade opportunities"
    url = f"https://duckduckgo.com/html/?q={query.replace(' ', '+')}" 

    async with httpx.AsyncClient(timeout=10, follow_redirects=True) as client:
        response = await client.get(url) 
        response.raise_for_status() 
        html = response.text 

    soup = BeautifulSoup(html, 'html.parser') 
    results = []    

    #DuckDuckGo results 
    for a in soup.find_all("a", class_="result__a")[:max_results]:
        title = a.get_text() 
        link = a.get("href")
        snippet_tag = a.find_parent().find("a", class_="result__snippet")
        snippet = snippet_tag.get_text() if snippet_tag else ""
        results.append({"title": title, "snippet": snippet, "link": link})

    return results     