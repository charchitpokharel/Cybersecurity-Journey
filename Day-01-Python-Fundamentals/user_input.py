cpu_usage = int(input("Enter CPU usage: "))

if cpu_usage >= 80:
    print("Critical")
elif cpu_usage >= 50:
    print("Warning")
else:
    print("Normal")