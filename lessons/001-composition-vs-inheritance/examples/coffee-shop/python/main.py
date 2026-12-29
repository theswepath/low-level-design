from drinks import Drink, Extra

oat_milk, extra_shot, honey = Extra("oat milk", 70), Extra("extra shot", 80), Extra("honey", 30)

print(Drink("Latte", 400).label())
print(Drink("Latte", 400, (oat_milk, extra_shot)).label())
print(Drink("Tea", 300, (honey,)).label())
