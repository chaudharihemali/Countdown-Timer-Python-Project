import time
print("\n----WELCOME TO COUNTDOWN TIMER----")
seconds=int(input("Enter the countdown time in seconds: "))
while seconds>0:
    print(seconds)
    seconds-=1
    time.sleep(1)
print("Time's Up!")
print("Thank You for using Countdwon Timer!")