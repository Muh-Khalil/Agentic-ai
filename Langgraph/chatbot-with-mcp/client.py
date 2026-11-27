import asyncio
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

load_dotenv()

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            },
        }
    )

    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3.8-27b")  # or "qwen/qwen3-32b"
    agent = create_agent(model, tools)

    # Use ainvoke() instead of invoke() for async MCP tools
    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What comes (10-6) + 10?"}]}
    )

    print("math response:", math_response["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())
