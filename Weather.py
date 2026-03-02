import requests
import os

Weather_API=os.getenv("Weather_Api")
address=f"https://api.openweathermap.org/assistant/session"
header={"Content-Type": "application/json",
        "X-Api-Key":Weather_API}
question=input("Hi! 🌤️  I am your all-in-one weather planner. I do not just tell you the temperature — I help you plan smarter\n")
message=[{"prompt":question}]

response=requests.post(url=address,headers=header,json=message[0])

response.raise_for_status()
result=response.json()
bot=result["answer"]
print(bot)
