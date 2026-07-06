#!/bin/python3
from Employees import Employees
e1=Employees("bob","sales","director of sales",100000,20)
e2=Employees("linda","executive","cid",15000,10)
print(e1.name)

print(e1.eligible_for_retirement())
print(e2.eligible_for_retirement())

