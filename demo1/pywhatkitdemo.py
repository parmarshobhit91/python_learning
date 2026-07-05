import pyautogui
import time

# # Step 1: Open WhatsApp Web manually in your browser
# # Step 2: Select the chat where you want to send messages
print("You have 10 seconds to switch to WhatsApp Web chat...")
time.sleep(10)

# # Step 3: Start sending messages
# for i in "hello cuteiieee pieee":
#     # print(i)
#     pyautogui.typewrite(i)
#     pyautogui.press("enter")
#     time.sleep(1)  # wait 2 sec before next message
# print("Messages sent!")

text = "."

for i in range(1,51):
    pyautogui.typewrite(text)
    pyautogui.press("enter")
    time.sleep(1)
print("Messages sent!")