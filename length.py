lst = list(map(int, input().split()))
x = int(input())
print(sum(i < x for i in lst))