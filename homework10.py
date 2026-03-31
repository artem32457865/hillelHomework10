
text=input("Enter something: ")

def print_count_vowels(text):
    vowels=["a","o","u","i","e"]
    count=0
    for char in text:
        if char.lower() in vowels:
            count+=1
    print(f"В тексті {count} голосних літер")

print_count_vowels(text)