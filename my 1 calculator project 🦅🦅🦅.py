print("calculator")
while True:
 num1=int(input())
 operator=input()
 num2=int(input())
 if operator == '+':
 	print("result:", num1+num2)
 if operator == '-':
 	print("result:", num1-num2)
 if operator == '*':
  print("result:", num1*num2)
 if operator == '/':
  if num2 != 0:
  	 print("result:", num1/num2)
  else:
   print("no possible")
 choice = input("bahar jane ke lie o dabae nhi to apne ichhanusar kuchh bhi dba de")
 if choice == 'o':
  print("bye")
  break #