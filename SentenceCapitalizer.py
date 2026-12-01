# Amira Batekh
# ISCI 1117
# Programming Exercise 8.8

def capitalize_sentences(text):
    result = ""
    capitalize = True

    for character in text:
        if capitalize and character.isalpha():
            result += character.upper()
            capitalize = False
        else:
            result += character

        if character in ".!?":
            capitalize = True

    return result


sentence = input("Enter a string: ")

modified = capitalize_sentences(sentence)

print("Modified string:", modified)
