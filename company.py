hourly_wage = float(input("Enter hourly wage: Rs. "))
overtime_hours = float(input("Enter overtime hours: "))

overtime_rate = hourly_wage * 1.5
total_overtime = overtime_rate * overtime_hours

print("Hourly Wage: Rs.", hourly_wage)
print("Overtime Hours:", overtime_hours)
print("Overtime Rate: Rs.", overtime_rate)
print("Total Overtime Payment: Rs.", total_overtime)