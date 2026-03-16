from datetime import datetime
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)


user_input = input("Введите вопрос: ")

today = datetime.now().strftime("%d.%m.%Y")
weekday = datetime.now().strftime("%A")

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "system",
            "content": f"Сегодня {today}, день недели: {weekday}. Отвечай используя эту дату."
        },
        {
            "role": "user",
            "content": user_input
        }
    ]
)

print("\nОтвет LLM:")
print(response.choices[0].message.content)