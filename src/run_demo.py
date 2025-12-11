import asyncio
import os
from dotenv import load_dotenv

# 1. LOAD SECRETS FIRST
load_dotenv() 

# 2. THEN IMPORT YOUR CODE
from src.team import build_news_team

async def main():
    print("--- Initializing Autonomous Newsroom ---")
    
    # 1. Build the team
    news_team = build_news_team()
    
    topic = "AI stock trends"
    print(f"User Request: 'Generate a brief update on {topic}'\n")

    # 2. Run the team (Async/Event-Driven)
    # PDF Page 2: "await signals Python to pause... and resume only when I/O is complete."
    async for message in news_team.run_stream(task=f"Get me the latest on {topic}"):
        
        # Log logic to visualize the flow
        if hasattr(message, "source"):
             print(f"\n[{message.source}]:")
        
        if hasattr(message, "content"):
            # If it's a tool call
            if isinstance(message.content, list) and hasattr(message.content[0], "tool_name"):
                 print(f"🛠️  Calling Tool: {message.content[0].tool_name}")
            # If it's a regular text message
            else:
                 print(f"{message.content}")

    print("\n--- Workflow Complete ---")

if __name__ == "__main__":
    asyncio.run(main())