# 1) შექმენით პროგრამა რომელიც while ციკლის მეშვეობით დაბეჭდავს თქვენს სახელს 5 ჯერ.

i = 0
while i < 5:
    print('nika')
    i += 1

# 2) შექმენით პროგრამა რომლითაც დაითვლით 0_დან 10_ის ჩათვლით რიცხვთა ჯამს.

i = 0
total = 0

while i <= 10:
    total += i
    i += 1

print(total)

# 3) მომხმარებელს შემოატანინეთ რიცხვი თქვენი დავალებაა ნულიდან მაგ რიცხვის ჩათვლით გამოთვალოთ მხოლოდ ლუწების ჯამი (გამოიყტენეთ whle ციკლი არანაირი if-else არ გჭირდებათ).

limit = int(input("შეიყვანეთ რიცხვი: "))
i = 0
even_sum = 0

while i <= limit:
    even_sum += i
    i += 2

print(even_sum)

# 4) შექმენით ცვლადი სახელად saved_password სადაც შეინახავთ თქვენს სასურველ პაროლს მაგალითად "123", შემდეგ მომხმარებელს შემოატანინეთ პაროლი password_input ცვლადში, თქვენი დავალებაა მომხმარებელს იქამდე შემოატანინოთ პაროლი სანამ შემოტანილი პაროლი არ იქნება შენახული პაროლის ტოლი.

saved_password = "123"
password_input = input("შეიყვანეთ პაროლი: ")

if password_input == saved_password:
    print("Access granted")
else:
    print("Wrong password")

# 5) მომხმარებელს შემოაყვანინეთ თავისი ასაკი, შემდგომ იმ შემთხვევაში თუ მისი ასაკი მეტია 18-ზე დაეწერეთ "You are adult!", ყველა სხვა შემთხვევაში დაუწერეთ "You are not adult!".

age = int(input("შეიყვანეთ თქვენი ასაკი: "))

if age > 18:
    print("You are adult!")
else:
    print("You are not adult!")

# 6) მომხმარებელს შემოაყვანინეთ ერთი რიცხვი, შემდგომ შეამომწეთ, იმ შემთხვევაში თუ რიცხვი ლუწია გამოუტანეთ ტერმინალში "Your number is even!" ყველა სხვა შემთხვევაში "Your number is odd!"

num = int(input("შეიყვანეთ რიცხვი: "))

if num % 2 == 0:
    print("Your number is even!")
else:
    print("Your number is odd!")

# 7) მომხმარებელს შემოაყვანინეთ სამი რიცხვი, თქვენი დავალებაა გაარკვიოთ ამ სამიდან რომელი რიცხვი არის ყველაზე დიდი, გამოიყენეთ if, elif და else.

a = int(input("პირველი რიცხვი: "))
b = int(input("მეორე რიცხვი: "))
c = int(input("მესამე რიცხვი: "))

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)