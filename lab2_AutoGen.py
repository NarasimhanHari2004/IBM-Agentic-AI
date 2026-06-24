from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
 
import asyncio
 
 
#LLM Config
 
model_client=(
    model="qwen2.5:3b",
    "base_url": "http://localhost:11434/v1",
    api_key="ollama"
)
 
 
customer_agent=AssistantAgent(
    name="CustomerAgent",
    model_client=model_client,
 
    system_message="""
You are a college student in India.
 
Budget: Rs 20,000
 
Requirements:
- Good camera
- Long battery life
- Smooth performance
 
Ask questions before making a decision.
"""
)
 
retail_agent = AssistantAgent(
    name="RetailAdvisor",
    model_client=model_client,
    system_message="""
        You are a smartphone retail expert.
 
        Recommend smartphones under Rs 20,000.
 
        For every recommendation mention:
 
        1. Model Name
        2. Price
        3. Camera
        4. Battery
        5. Key Strength
 
        Keep answers concise.
        """
        )
async def main():
    print("\n=== RETAIL CHAT ===\n")
    result = await retail_agent.run(
        task="""
A customer wants a smartphone under Rs 20,000
with a good camera and battery life.
Recommend the best options.
"""
    )
 
    print(result.messages[-1].content)
 
    await model_client.close()
 
 
asyncio.run(main())
 