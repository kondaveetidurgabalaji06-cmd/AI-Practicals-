
import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


training_sentences = [
    "hello",
    "hi",
    "hey",
    "good morning",
    "good evening",

    "what is your name",
    "who are you",
    "tell me about yourself",

    "how are you",
    "how are you doing",
    "are you fine",

    "what can you do",
    "help me",
    "i need help",
    "your features",

    "thank you",
    "thanks",
    "thank you so much",

    "bye",
    "goodbye",
    "see you later"
]

training_labels = [
    "greeting",
    "greeting",
    "greeting",
    "greeting",
    "greeting",

    "identity",
    "identity",
    "identity",

    "wellbeing",
    "wellbeing",
    "wellbeing",

    "help",
    "help",
    "help",
    "help",

    "thanks",
    "thanks",
    "thanks",

    "goodbye",
    "goodbye",
    "goodbye"
]


vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(training_sentences)

model = MultinomialNB()

model.fit(X, training_labels)


responses = {
    "greeting": "Hello! Welcome. How can I help you?",
    "identity": "I am a Mini AI Chatbot developed using Python and Machine Learning.",
    "wellbeing": "I am functioning well! Thank you for asking.",
    "help": "I can respond to greetings, questions about myself, help requests and more.",
    "thanks": "You're welcome! Happy to help.",
    "goodbye": "Goodbye! Have a great day."
}



def send_message():

    user_text = entry.get().strip()

    if not user_text:
        return

    chat_area.config(state="normal")

    chat_area.insert(
        tk.END,
        "You: " + user_text + "\n\n"
    )

    input_vector = vectorizer.transform([user_text])

    probabilities = model.predict_proba(input_vector)[0]

    best_index = probabilities.argmax()

    intent = model.classes_[best_index]

    confidence = probabilities[best_index]

    if confidence >= 0.40:

        reply = responses[intent]

        explanation = (
            f"Intent: {intent}\n"
            f"Confidence: {confidence * 100:.2f}%"
        )

    else:

        reply = (
            "Sorry, I don't understand that message. "
            "Please try asking something else."
        )

        explanation = (
            f"Intent prediction was uncertain.\n"
            f"Highest confidence: {confidence * 100:.2f}%"
        )

    chat_area.insert(
        tk.END,
        "Bot: " + reply + "\n"
    )

    chat_area.insert(
        tk.END,
        "[AI Explanation: " + explanation + "]\n\n"
    )

    chat_area.config(state="disabled")

    entry.delete(0, tk.END)

    chat_area.see(tk.END)


def clear_chat():

    chat_area.config(state="normal")

    chat_area.delete("1.0", tk.END)

    chat_area.config(state="disabled")


root = tk.Tk()

root.title("Mini AI Chatbot")

root.geometry("600x650")

root.configure(bg="#EAF2F8")

root.resizable(False, False)

title = tk.Label(
    root,
    text="MINI AI CHATBOT",
    font=("Arial", 22, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)

title.pack(pady=15)


subtitle = tk.Label(
    root,
    text="Python + NLP + Machine Learning",
    font=("Arial", 11),
    bg="#EAF2F8"
)

subtitle.pack()

chat_area = scrolledtext.ScrolledText(
    root,
    width=65,
    height=23,
    font=("Arial", 11),
    wrap=tk.WORD,
    bg="white"
)

chat_area.pack(padx=15, pady=15)

chat_area.config(state="disabled")

input_frame = tk.Frame(
    root,
    bg="#EAF2F8"
)

input_frame.pack(pady=10)


entry = tk.Entry(
    input_frame,
    width=40,
    font=("Arial", 12)
)

entry.pack(side=tk.LEFT, padx=5)

send_button = tk.Button(
    input_frame,
    text="SEND",
    command=send_message,
    bg="#2471A3",
    fg="white",
    font=("Arial", 10, "bold"),
    width=10
)

send_button.pack(side=tk.LEFT, padx=5)

clear_button = tk.Button(
    root,
    text="CLEAR CHAT",
    command=clear_chat,
    bg="#85929E",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
)

clear_button.pack(pady=8)

entry.bind("<Return>", lambda event: send_message())

chat_area.config(state="normal")

chat_area.insert(
    tk.END,
    "Bot: Hello! I am your Mini AI Chatbot.\n"
    "Type a message to start chatting.\n\n"
)

chat_area.config(state="disabled")


root.mainloop()
