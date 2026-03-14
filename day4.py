# print star pattern
# def star_pattern(n):
#     for i in range(1, n+1):
#         for j in range(i):
#             print("*",end="")
#         print()
# star_pattern(5)

def num_pattern(n):
    for i in range(1, n+1):
        for j in range(1,i+1):
            print(j,end='')
        print()
num_pattern(5)