failed_attempts = 8
allowed_attempts = 5

print(failed_attempts > allowed_attempts)
failed_attempts = 5
allowed_attempts = 5
network_usage = 120
limit = 100
network_usage = 120
limit = 100

print(network_usage > limit)
failed_attempts = 8

if failed_attempts >= 5:
    print("Security alert!")
else:
    print("Normal activity")
    failed_attempts = 3

if failed_attempts >= 5:
    print("Security alert!")
else:
    print("Normal activity")
    failed_attempts = 7

if failed_attempts >= 10:
    print("Critical alert")
elif failed_attempts >= 5:
    print("Warning")
else:
    print("Normal activity")
failed_attempts = 12

if failed_attempts >= 10:
    print("Critical alert")
elif failed_attempts >= 5:
    print("Warning")
else:
    print("Normal activity")


cpu_usage = 85

if cpu_usage >= 90:
    print("Critical")
elif cpu_usage >= 70:
    print("Warning")
else:
    print("Normal")