# count even no's from 1 to N

# def count_even(n):
#     count = 0
#     for i in range(1, n+1):
#         if n%2==0:
#             count += 1
#     return count
# def main():
#      n = int(input("enter number:"))
#      print("even count: ",count_even(n))
# main()

def count_digits(num):
    count = 0
    while num > 0:
        num = num//10
        count += 1
    return count
def main():
    num = int(input("Enter number: "))
    print('digits count: ',count_digits(num))
main()