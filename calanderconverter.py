
# PYTHON PROGRAMMING
# GREGORIAN AND ETHIOPIAN CALENDAR CONVERSION


# 1. GREGORIAN LEAP YEAR

def gregorian_leap_year(year):

    if year % 400 == 0:
        return True

    elif year % 100 == 0:
        return False

    elif year % 4 == 0:
        return True

    else:
        return False


# 2. ETHIOPIAN LEAP YEAR

def ethiopian_leap_year(year):

    if year % 4 == 3:
        return True

    else:
        return False


# 3. GREGORIAN MONTH VALIDATION

def gregorian_days(month, year):

    if month == 1:
        return 31

    elif month == 2:

        if gregorian_leap_year(year):
            return 29
        else:
            return 28

    elif month == 3:
        return 31

    elif month == 4:
        return 30

    elif month == 5:
        return 31

    elif month == 6:
        return 30

    elif month == 7:
        return 31

    elif month == 8:
        return 31

    elif month == 9:
        return 30

    elif month == 10:
        return 31

    elif month == 11:
        return 30

    elif month == 12:
        return 31

    else:
        return 0


# 4. ETHIOPIAN DATE VALIDATION

def valid_ethiopian_date(year, month, day):

    if year < 1:
        return False

    if month >= 1 and month <= 12:

        if day >= 1 and day <= 30:
            return True
        else:
            return False

    elif month == 13:

        if ethiopian_leap_year(year):

            if day >= 1 and day <= 6:
                return True
            else:
                return False

        else:

            if day >= 1 and day <= 5:
                return True
            else:
                return False

    else:
        return False


# 5. GREGORIAN DATE VALIDATION

def valid_gregorian_date(year, month, day):

    if year < 1:
        return False

    if month < 1 or month > 12:
        return False

    maximum_day = gregorian_days(month, year)

    if day >= 1 and day <= maximum_day:
        return True

    else:
        return False


# 6. GREGORIAN DATE TO JULIAN DAY NUMBER

def gregorian_to_jdn(year, month, day):

    a = (14 - month) // 12

    y = year + 4800 - a

    m = month + 12 * a - 3

    jdn = (day + (153 * m + 2) // 5
           + 365 * y + y // 4
           - y // 100 + y // 400 - 32045)

    return jdn


# 7. JULIAN DAY NUMBER TO ETHIOPIAN DATE

def jdn_to_ethiopian(jdn):

    offset = 1723856

    r = (jdn - offset) % 1461

    n = r % 365 + 365 * (r // 1460)

    year = (4 * ((jdn - offset) // 1461)
            + r // 365 - r // 1460)

    month = n // 30 + 1

    day = n % 30 + 1

    return year, month, day


# 8. ETHIOPIAN MONTH NAMES

def ethiopian_month_name(month):

    if month == 1:
        return "Meskerem"

    elif month == 2:
        return "Tikimt"

    elif month == 3:
        return "Hidar"

    elif month == 4:
        return "Tahsas"

    elif month == 5:
        return "Tir"

    elif month == 6:
        return "Yekatit"

    elif month == 7:
        return "Megabit"

    elif month == 8:
        return "Miyazya"

    elif month == 9:
        return "Ginbot"

    elif month == 10:
        return "Sene"

    elif month == 11:
        return "Hamle"

    elif month == 12:
        return "Nehase"

    elif month == 13:
        return "Pagume"

    else:
        return "Invalid Month"


# 9. ETHIOPIAN DATE TO JULIAN DAY NUMBER

def ethiopian_to_jdn(year, month, day):

    jdn = (1723856 + 365
           + 365 * (year - 1)
           + year // 4
           + 30 * month + day - 31)

    return jdn


# 10. JULIAN DAY NUMBER TO GREGORIAN DATE

def jdn_to_gregorian(jdn):

    a = jdn + 32044

    b = (4 * a + 3) // 146097

    c = a - (b * 146097) // 4

    d = (4 * c + 3) // 1461

    e = c - (1461 * d) // 4

    m = (5 * e + 2) // 153

    day = e - (153 * m + 2) // 5 + 1

    month = m + 3 - 12 * (m // 10)

    year = 100 * b + d - 4800 + m // 10

    return year, month, day


# 11. ETHIOPIAN YEAR DISPLAY

def display_ethiopian_year(year):

    if year >= 1:
        return str(year)

    else:
        return str(abs(year)) + "(B.C)"


# 12. MAIN PROGRAM

print("===================================")
print("GREGORIAN AND ETHIOPIAN CALENDAR")
print("===================================")

print("1. Ethiopian to Gregorian")

print("2. Gregorian to Ethiopian")

try:

    choice = int(input("Enter your choice: "))


    # 13. ETHIOPIAN TO GREGORIAN CONVERSION

    if choice == 1:

        print("\nEthiopian to Gregorian")

        date = input("Enter date (DD/MM/YYYY): ")

        day, month, year = date.split("/")

        day = int(day)
        month = int(month)
        year = int(year)

        if valid_ethiopian_date(year, month, day):

            if ethiopian_leap_year(year):
                print("Ethiopian Leap Year")

            else:
                print("Ethiopian Normal Year")

            jdn = ethiopian_to_jdn(year, month, day)

            g_year, g_month, g_day = jdn_to_gregorian(jdn)

            print("\nGregorian date:")

            print(g_day, "/", g_month, "/", g_year)

        else:

            print("Invalid Ethiopian Date")


    # 14. GREGORIAN TO ETHIOPIAN CONVERSION

    elif choice == 2:

        print("\nGregorian to Ethiopian")

        date = input("Enter date (DD/MM/YYYY): ")

        day, month, year = date.split("/")

        day = int(day)
        month = int(month)
        year = int(year)

        if valid_gregorian_date(year, month, day):

            if gregorian_leap_year(year):
                print("Gregorian Leap Year")

            else:
                print("Gregorian Normal Year")

            jdn = gregorian_to_jdn(year, month, day)

            e_year, e_month, e_day = jdn_to_ethiopian(jdn)

            print("\nEthiopian date:")

            print(f"{e_day:02d}/{e_month:02d}/{display_ethiopian_year(e_year)}")

        else:

            print("Invalid Gregorian Date")


    # 15. INVALID CHOICE

    else:

        print("Invalid Choice")


except ValueError:

    print("Invalid Input. Please enter numbers in the correct format.")
