
# Process
# Thread
# Single Core , Multi Core?

import time
import datetime
import asyncio

def show():
    print('I am show function')

print(show)
print(type(show))
print(show())
print(type(show()))



print('*'*20)


async def Ashow(): # typing barash chejurie?
    print('I am Ashow function')
    await asyncio.sleep(2) # khodesh mifahme key bayad biar soraghesh ? os tasmim migire ? 
    # poshte che mavaredi mishe await gozasht?
    #time.sleep(2)
    print('I am Ashow function 2')
    return 12



# print(Ashow)
# print(type(Ashow))
# print(Ashow())
# print(type(Ashow()))
# print(datetime.datetime.now())
# asyncio.run(Ashow())
# asyncio.run(Ashow())
# print(datetime.datetime.now())
# Ashow()

async def main():
    a = asyncio.create_task(Ashow())
    b = asyncio.create_task(Ashow())

    await a
    await b


print(datetime.datetime.now())
asyncio.run(main())
print(datetime.datetime.now())


from sympy import isprime

numbers = [2] + [num for num in range(3, 101, 2) if isprime(num)]
print(numbers)


