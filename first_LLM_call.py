# import ollama
# response = ollama.chat(
#     model="tinyllama",
#     messages=[
#         {"role": "user", "content": "Say hello in 10 different languages."}
#     ])
# print(response['message']['content'])

import ollama
response = ollama.chat(
    model="tinyllama",
    messages=[
        {"role": "user", "content": "Compose a leave mail to my manager, "
        "informing them about my absence for the next week due to personal reasons. "}
    ])
print(response['message']['content'])