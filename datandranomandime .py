import random
import time

def getRandom_dateTime(startdate, enddate):
    print("printing random date and time between", startdate, "and", enddate)
    randomGenerator = random.random()
    dateFormat = '%m/%d/%Y'

    startTime = time.mktime(time.strptime(startdate, dateFormat))
    endTime = time.mktime(time.strptime(enddate, dateFormat))

    randomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = time.strftime(dateFormat, time.localtime(randomTime))
    return randomDate

print("Random Date =", getRandom_dateTime("1/1/2026", "12/31/2026"))