import os
import discord
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

load_dotenv()
TOKEN = os.getenv("DISCORD_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Set up Gemini via LangChain
agent = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
)

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    user_prompt = message.content.strip()
    if not user_prompt:
        return

    async with message.channel.typing():
        response = agent.invoke([HumanMessage(content=user_prompt)])
        agent_message = response.content
        await message.channel.send(agent_message)

client.run(TOKEN)
