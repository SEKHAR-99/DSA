# for i in range(1,6):
#     print(i)

# i = 1
# while i < 5:
#     print(i)
#     i += 1

## calculate sum
# def calculate_sum(n):
#     total = 0
#     for i in range(1,n+1):
#         total += i 
#     return total
# def main ():
#     n = int(input("Enter number: "))
#     print("sum: ",calculate_sum(n))
# main()

## find even
# def even(n):
#     count = 0
#     for i in range(0,n+1):
#         if i%2==0:
#             print(i)
#             count += 1
#     return count
# def main():
#     n = int(input("Enter number: "))
#     print("Even numbers: ",even(n))
# main()

str1 = input("Enter your name: ")
str2 = input("Enter your batch no: ")
str3 = input("Enter course name: ")
print(f"your name is: {str1}")
print(f"your batch: {str2}")
print(f"your course: {str3}")