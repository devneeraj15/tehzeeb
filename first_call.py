"""One small Sarvam chat call, to check that the key and SDK work."""
import sys

from fancy_urdu import CHAT_MODEL, get_client

sys.stdout.reconfigure(encoding="utf-8")
response = get_client().chat.completions_v2(
    model=CHAT_MODEL,
    messages=[{"role": "user", "content": "Say 'I am very hungry' in ornate, literary Urdu. Reply with the Urdu only."}],
    max_tokens=2048,
)
print(response.choices[0].message.content)
