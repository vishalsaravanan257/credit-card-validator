# credit card validation 
# exercise : enter a credit card no and remove the "-", " " inbetween them
#            then add the odd placed digits and add them into a total
#            double the every second  digits
#            add the odd and even digits togeth to see if they divisible by 10
#            if you get double digit value as total then split them and add them



sum_even = 0
sum_odd = 0
total = 0

card_no = input("enter the credit card no: ")

card_no  = card_no.replace(" ", "")
card_no  = card_no.replace("-", "")

card_no = card_no[::-1]

print(card_no)

print()

for x in card_no[::2]:
    sum_odd += int(x)
    print(sum_odd, end =" ")

print()
print()

for x in card_no[1::2]:

    x = int(x)*2
    if x  >=10:
        sum_even +=(1+(x%10))
        print(x, end =" ")

    else:
        sum_even+= x
        print(sum_even, end =" ")


total = sum_even + sum_odd
print()
print()
print(total)

print()


if total % 10 == 0:
    print("valid card")
else:
    print("invalid card")