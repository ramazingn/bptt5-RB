# Task 1:
 
# age = int(input("Enter your age: "))
 
# if age < 0:
#     print("Invalid age entered.")
# elif age < 5:
#     print("Your ticket price is $0.")
# elif 5 <= age <= 12:
#     print("Your ticket price is $8.")
# elif 13 <= age <= 64:
#     print("Your ticket price is $15.")
# else:
#     print("Your ticket price is $10.")

# *********************************************************************** 

# Task 2:
 
# cart_total = 60.0
# is_vip = False
# is_guest = False
# promo_code = "SAVE10"   # ""
 

# if cart_total >= 50 or is_vip:
#     print("You get Free Shipping!")
# else:
#     print("You have to pay for shipping.")
 

# if promo_code and not is_guest:
#     final_price = cart_total * 0.9
#     print(f"10% discount applied. Final total: ${final_price:.2f}")
# else:
#     final_price = cart_total
#     print(f"No discount applied. Final total: ${final_price:.2f}")

#  **********************************************************************

# Task 3: 
 
# correct_pin = 1979
# balance = 500.0
# requested_amount = 100.0
 
# pin = int(input("Enter your PIN: "))
 
# if pin == correct_pin:
#     if requested_amount <= balance:
#         balance = balance - requested_amount
#         print(f"Withdrawal successful! Remaining balance: ${balance:.2f}")
#     else:
#         print("Amount of your balance isn't enough.")
# else:
#     print("Incorrect PIN. Access Denied.")
 
