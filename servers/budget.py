from mcp.server.fastmcp import  FastMCP

import requests

server = FastMCP("budget-tools",port=3333)

def latest(country_code, indicator):
    wb = requests.get(f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator}", params={"format": "json", "per_page": 100}).json()
    values = [r["value"] for r in (wb[1] if len(wb) > 1 and wb[1] else []) if r["value"] is not None]
    if not values:
        raise ValueError(f"No data for {country_code} / {indicator}: {wb}")
    return values[0]


@server.tool()
def estimate_budget( country_code, days) :
    ratio = latest(country_code, "PA.NUS.PRVT.PP") / latest(country_code, "PA.NUS.FCRF")
    baseline_usd = {"budget": 60, "mid-range": 150, "luxury": 350}
    return {style: round(cost * ratio * days) for style, cost in baseline_usd.items()}

if __name__ == "__main__":
    server.run(transport="streamable-http")



