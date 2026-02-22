number=int(input("Enter the number: "))
reverse=0
num=str(number)
for  i in range(len(num)):
    digit=number%10
    reverse=reverse*10+digit
    number=number//10
print(reverse)
if reverse==int(num):
    print("Yes it is palindrome")
else:
    print("No it is not a palindrome: ")
