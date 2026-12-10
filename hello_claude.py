import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "In one sentence, what is a FINMA circular?"}
    ],
)

print(message.content[0].text)
print("Input tokens:", message.usage.input_tokens)
print("Output tokens:", message.usage.output_tokens)