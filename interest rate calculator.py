
p = int(input("initial amount : "))
r = int(input("interest rate %: ")) /100/12
t = int(input("how many years : "))* 12
monthly_amount = float(input("monthly investment : "))
total_accumulative = 0

def initial_mount_calculator():
    result_initial = p* pow((1+r),t)
    return result_initial

def future_accumulative_calculator():
    result_future = monthly_amount * ((pow((1+r),t)-1)/r)
    return result_future

total_accumulative = initial_mount_calculator() + future_accumulative_calculator()
print(f'Your total accumulative investment is {total_accumulative:.2f}PLN after {t/12} years')