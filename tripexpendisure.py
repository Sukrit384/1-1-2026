def hotelcost(nights):
    return 140*nights

def planecruisecost(city):
    if "Charlotte" == city:
        return 183
    elif "Tampa" == city:
        return 220
    elif "Pittsburgh" == city:
        return 222
    elif "Los Angeles" == city:
        return 475
    

def rentalcarcost(days):
    if days>=7:
        return 40*days - 50
    elif days>=3:
        return 40*days - 20
    else:
        return 40*days
    
def tripcost(city, days, spendingmoney):
    return rentalcarcost(days) + hotelcost(days) + planecruisecost(city) + spendingmoney

print("Cost of car rental:", rentalcarcost(5))

print("Cost of plane ride:", planecruisecost("Los Angeles"))

print("Cost of hotel room:", hotelcost(7))

print("Total trip cost:", tripcost("Los Angeles", 7, 500))

print(tripcost("Tampa",6,500))