# counting characters in string

# def count_chars(text):
#     count = 0
#     for char in text:
#         count += 1
#     return count
# def main():
#     text = input("Enter name: ")
#     print("characters count: ",count_chars(text))
# main()



# def count_vowels(text):
#     count = 0
#     vowels = "aeiouAEIOU"
#     for char in text:
#         if char in vowels:
#             count += 1
#     return count

# def main():
#     text = input("Enter name: ")
#     print("vowels count: ",count_vowels(text))
# main()



def rev_text(text):
    reversed_text =""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text
text = input("Enter name: ")
print("reversed text: ",rev_text(text))