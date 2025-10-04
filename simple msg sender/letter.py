import pywhatkit
import time
import webbrowser

# Step 1: Simulate letter opening
def open_love_letter():
    print("📩 Opening letter...")
    time.sleep(1)
    print("Dear ❤️,")
    time.sleep(1)
    print("I just wanted to say...")
    time.sleep(2)
    print("💌 I LOVE YOU 💌")
    time.sleep(1)

# Step 2: Create a custom message link (you can replace this with any URL)
def create_love_link():
    love_message = "https://tinyurl.com/iloveyouforever-keerthi"  # You can make a custom page if you like
    print("Created love link:", love_message)
    return love_message

# Step 3: Send WhatsApp message
def send_whatsapp_message(phone_number, message):
    hour = int(time.strftime('%H'))
    minute = int(time.strftime('%M')) + 1  # Sends 1 minute from now
    print(f"Sending message at {hour}:{minute}")
    pywhatkit.sendwhatmsg(phone_number, message, hour, minute)

# Execute it all
open_love_letter()
link = create_love_link()
send_whatsapp_message("+918309612626", f"💖 Here's a little something for you: {link}")
