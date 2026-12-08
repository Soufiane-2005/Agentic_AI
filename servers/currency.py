from mcp.server.fastmcp import  FastMCP
import requests

server = FastMCP("currency-tools", port=3337)

@server.tool()
def currency_converter(from_cur, to_cur,amount):
    url = f"https://api.frankfurter.dev/v2/rate/{from_cur.lower()}/{to_cur.lower()}"
    resp = requests.get(url)

    if resp.status_code in (404, 422):
        raise ValueError(resp.json().get("message", "Invalid currency"))
    resp.raise_for_status()

    rate = resp.json()["rate"]
    return {
        "from": from_cur.upper(),
        "to": to_cur.upper(),
        "amount": amount,
        "rate": rate,
        "result": round(amount * rate, 2),
    }

if __name__ == "__main__":
    server.run(transport="streamable-http")