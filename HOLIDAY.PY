def City_flight(city):
    x = 0
    if city == "Cape Town":
        x = 1000
    elif city == "Durban":
        x = 1500
    elif city == "Johannesburg":
        x = 2000
    elif city == "Pretoria":
        x= 2500
    y = x 
    return y
def Hotel_stay(nights):
    a = 0
    if nights == 1:
        a = 500
    elif nights == 2:
        a = 1000
    elif nights == 3:
        a = 1500
    elif nights == 4:
        a = 2000
    b = a
    return b
def Car_rental(days):
    m = 0
    if days == 1:
        m = 300
    elif days == 2:
        m = 600
    elif days == 3:
        m = 900
    elif days == 4:
        m = 1200
    n = m
    return n
def Total_cost(city, nights, days):
    total = City_flight(city) + Hotel_stay(nights) + Car_rental(days)
    return total

city = input("Enter the city you want to visit (Cape Town, Durban, Johannesburg, Pretoria): ")
nights = int(input("Enter the number of nights you will stay at the hotel (1-4): "))
days = int(input("Enter the number of days you will rent the car (1-4): "))
total_cost = Total_cost(city, nights, days)
print(f"The total cost of your holiday to {city} for {nights} nights and {days} days of car rental is: R{total_cost}")
