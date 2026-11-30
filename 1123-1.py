from google import genai
print("B11413043洪子翔")
key=open("key.txt","r").read()
client = genai.Client(api_key=key)
print("|---------------------------|")
print("|請提問問題，AI解答         |")
print("|      輸入「I」可跳出AI問答|")
print("|---------------------------|")
while True:
    a = input("問: ")
    if a == "I":
        break
    stream = client.models.generate_content_stream(model="gemini-3.5-flash",contents=a)
    for i in stream:
            print(i.text, end="", flush=True)
    print()