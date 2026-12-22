# TAMIM SECURITY BOT

BOT_NAME = "TAMIM SECURITY BOT"

GROUP_RULES = {
    "anti_bad_words": True,
    "anti_spam": True,
    "welcome_message": True,
    "first_violation": "remove"
}

BAD_WORDS = [
    "গালি১",
    "গালি২",
    "গালি৩"
]

def check_message(message):
    message = message.lower()

    for word in BAD_WORDS:
        if word in message:
            return "REMOVE"

    return "ALLOW"


def welcome(member):
    return f"স্বাগতম {member}! ❤️\nগ্রুপে নিয়ম মেনে চলুন।"


def main():
    print("==========================")
    print(BOT_NAME)
    print("Security System Ready")
    print("==========================")


if __name__ == "__main__":
    main()
