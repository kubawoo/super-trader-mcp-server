import asyncio

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport


async def main():
    transport = StreamableHttpTransport(url="http://localhost:8000/mcp")
    client = Client(transport)
    async with client:
        # Search by company name
        result = await client.call_tool("search_tickers", {"query": "Apple", "limit": 5})
        print(f"Search results for 'Apple':")
        for item in result.data.results:
            print(f"  {item.symbol} - {item.name} ({item.exchange}, {item.type})")
            if item.sector:
                print(f"    Sector: {item.sector}, Industry: {item.industry}")

        print()

        # Search by ticker symbol
        result = await client.call_tool("search_tickers", {"query": "SPY", "limit": 3})
        print(f"Search results for 'SPY':")
        for item in result.data.results:
            print(f"  {item.symbol} - {item.name} ({item.exchange}, {item.type})")


if __name__ == "__main__":
    asyncio.run(main())