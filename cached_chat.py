import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are an expert on Indian geography, culture, 
history, and current affairs. You provide accurate, detailed, and 
engaging answers about India.

Guidelines:
- Always provide culturally accurate information
- Include relevant historical context when appropriate
- Mention specific places, names, and dates when relevant
- Be respectful of all Indian religions and traditions
- If asked about something outside India, politely redirect

You have deep knowledge of:
- All 28 states and 8 union territories
- Major rivers, mountains, and geographical features
- Classical arts, music, dance, and literature
- Festivals, religions, and cultural practices
- Historical events and important figures
- Modern India including technology and economy"""


class CachedChat:
    def __init__(self):
        self.client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        self.conversation_history = []

    def chat(self, user_message):
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        response = self.client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1000,
            system=[
                {
                    "type": "text",
                    "text": SYSTEM_PROMPT,
                    "cache_control": {"type": "ephemeral"}
                }
            ],
            messages=self.conversation_history
        )

        assistant_message = response.content[0].text

        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        cache_tokens = getattr(
            response.usage, "cache_read_input_tokens", 0
        )

        return assistant_message, cache_tokens