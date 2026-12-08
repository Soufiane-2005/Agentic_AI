import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

SERVERS = {
    "budget_server": {"transport": "http", "url": "http://127.0.0.1:3333/mcp"},
    "destination_server": {"transport": "http", "url": "http://127.0.0.1:3334/mcp"},
    "calculator_server": {"transport": "http", "url": "http://127.0.0.1:3338/mcp"},
    "weather_server": {"transport": "http", "url": "http://127.0.0.1:3336/mcp"},
    "currency_server": {"transport": "http", "url": "http://127.0.0.1:3337/mcp"},
}

client = MultiServerMCPClient(SERVERS)

tools = asyncio.run(client.get_tools())

if __name__ == "__main__":
    for t in tools:
        print(t.name)