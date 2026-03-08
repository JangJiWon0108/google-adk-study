import os
from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

CLAUDE_MODEL_TYPE = "claude-3-haiku-20240307"

for message in client.messages.create(
    max_tokens=1024,
    messages=[{
        "content": "대한민국의 수도는?",
        "role": "user",
    }],
    model=CLAUDE_MODEL_TYPE,
):
  print(message)