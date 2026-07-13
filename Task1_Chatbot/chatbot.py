import random
import datetime

class SmartChatBot:

    def __init__(self):
        self.responses = {
            ("hi", "hello", "hey"): [
                "Hello! Nice to meet you.",
                "Hi there! How can I help?",
                "Hey! Hope you're having a good day."
            ],

            ("bye", "goodbye"): [
                "Goodbye!",
                "Take care!",
                "See you soon."
            ],

            ("how are you",): [
                "I'm functioning perfectly.",
                "Doing great! Thanks for asking."
            ],

            ("name",): [
                "I'm Nova, your Python chatbot."
            ],

            ("time",): [
                lambda: f"Current time is {datetime.datetime.now().strftime('%I:%M %p')}"
            ],

            ("date",): [
                lambda: f"Today's date is {datetime.date.today()}"
            ],

            ("help",): [
                "You can ask me about time, date, my name or just chat!"
            ]
        }

    def reply(self, message):

        message = message.lower()

        for keywords, answers in self.responses.items():

            if any(word in message for word in keywords):

                answer = random.choice(answers)

                if callable(answer):
                    return answer()

                return answer

        return random.choice([
            "Interesting! Tell me more.",
            "I don't know that yet.",
            "Could you explain differently?"
        ])


bot = SmartChatBot()

print("="*40)
print("      SMART CHATBOT")
print("="*40)

while True:

    user = input("You : ")

    if user.lower() in ["exit","quit"]:
        print("Bot :",random.choice(["Goodbye!","Have a nice day!"]))
        break

    print("Bot :",bot.reply(user))
