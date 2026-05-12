import time
import random

sentences = [
    "the", "quick", "brown", "fox", "jumped", "over", "lazy", "dog",
    "time", "people", "year", "day", "man", "woman", "life", "world",
    "hand", "part", "child", "eye", "place", "work", "week", "case",
    "point", "government", "company", "number", "group", "problem",
    "fact", "be", "have", "do", "say", "get", "make", "go", "know",
    "take", "see", "come", "think", "look", "want", "give", "use",
    "find", "tell", "ask", "seem", "feel", "try", "leave", "call",
    "good", "new", "first", "last", "long", "great", "little",
    "own", "other", "old", "right", "big", "high", "different",
    "small", "large", "next", "early", "young", "important",
    "public", "bad", "same", "able", "happy", "strong", "light",
    "hard", "simple", "real", "clear", "open", "close", "fast",
    "slow", "start", "finish", "learn", "build", "create", "type"
]

# Generate random paragraph
paragraph = " ".join(random.choices(sentences, k=4))

print("=== Typing Speed Tester ===")
print("\nType the following paragraph:\n")
print(paragraph)

input("\nPress Enter when ready...")

# Start timer
start_time = time.time()

typed_text = input("\nStart typing:\n")

# End timer
end_time = time.time()

# Time taken
time_taken = end_time - start_time

# WPM Calculation
word_count = len(typed_text.split())
wpm = (word_count / time_taken) * 60

# Accuracy Calculation
correct_chars = 0

for i in range(min(len(paragraph), len(typed_text))):
    if paragraph[i] == typed_text[i]:
        correct_chars += 1

accuracy = (correct_chars / len(paragraph)) * 100

# Results
print("\n=== Results ===")
print(f"Time Taken: {time_taken:.2f} sec")
print(f"Typing Speed: {wpm:.2f} WPM")
print(f"Accuracy: {accuracy:.2f}%")