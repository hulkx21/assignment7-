# Requirement 1: Create one list with all exported employee data
employee_data = [
    1121, "Jackie Grainger", 22.22,
    1122, "Jignesh Thrakkar", 25.25,
    1127, "Dion Green", 28.75, False,
    24.32, 1132, "Jacob Gerber",
    "Sarah Sanderson", 23.45, 1137, True,
    "Brandon Heck", 1138, 25.84, True,
    1152, "David Toma", 22.65,
    23.75, 1157, "Charles King", False,
    "Jackie Grainger", 1121, 22.22, False,
    22.65, 1152, "David Toma"
]

# Requirement 2: Sort information into three lists with no duplicates
employee_numbers = []
employee_names = []
employee_salaries = []

for item in employee_data:
    if type(item) == int and item not in employee_numbers:
        employee_numbers.append(item)
    elif type(item) == str and item not in employee_names:
        employee_names.append(item)
    elif type(item) == float and item not in employee_salaries:
        employee_salaries.append(item)

print("Employee numbers:", employee_numbers)
print("Employee names:", employee_names)
print("Employee hourly wages:", employee_salaries)

# Requirement 3: Multiply hourly wages by 1.3 and store in total_hourly_rate
total_hourly_rate = []

for salary in employee_salaries:
    total_hourly_rate.append(round(salary * 1.3, 2))

print("Total hourly rates:", total_hourly_rate)

# Requirement 4: Determine maximum value and warn if over 37.30
maximum_rate = max(total_hourly_rate)

if maximum_rate > 37.30:
    print("Warning: Someone's salary may be a budget concern.")

# Requirement 5: Find total hourly rates between 28.15 and 30.65
underpaid_salaries = []

for rate in total_hourly_rate:
    if 28.15 <= rate <= 30.65:
        underpaid_salaries.append(rate)

print("Underpaid salaries:", underpaid_salaries)

# Requirement 6: Calculate raises based on original salary information
company_raises = []

for salary in employee_salaries:
    if 22 <= salary < 24:
        company_raises.append(round(salary * 1.05, 2))
    elif 24 <= salary < 26:
        company_raises.append(round(salary * 1.04, 2))
    elif 26 <= salary < 28:
        company_raises.append(round(salary * 1.03, 2))
    else:
        company_raises.append(round(salary * 1.02, 2))

print("Company raises:", company_raises)

# Requirement 7: Complex condition with at least four truth tests
if len(employee_numbers) > 0 and len(employee_names) > 0 and len(employee_salaries) > 0 and maximum_rate > 37.30:
    print("Employee data was sorted successfully, but one salary may need review.")
else:
    print("Employee data was sorted successfully.")