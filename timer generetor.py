import time

my_time = input("Enter the time in seconds: ")

for i in range(int(my_time),0,-1):
    seconds = i % 60
    minutes = i // 60
    hours = i / 3600

    print(f"{round(hours):02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("time is up")