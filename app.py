def calculate_net_salary(basic, hra, tax_percent):
    if basic < 0 or hra < 0:
        raise ValueError("Salary values cannot be negative")
    if not 0 <= tax_percent <= 100:
        raise ValueError("Tax percent must be between 0 and 100")

    gross = basic + hra
    tax = gross * tax_percent / 100
    return gross - tax


if __name__ == "__main__":
    try:
        basic = float(input("Enter basic pay: "))
        hra = float(input("Enter HRA amount: "))
        tax_percent = float(input("Enter tax percent: "))

        net = calculate_net_salary(basic, hra, tax_percent)
        print("Net salary:", net)
    except ValueError:
        print("Please enter valid numbers. No negative values. Tax must be 0 to 100.")