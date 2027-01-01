from api import Api, LimitCheck, LoginCheck, Request

menu = Api([LimitCheck()])
orders = Api([LoginCheck(), LimitCheck()])

print("GET /menu, no login:", menu.handle(Request("", 1)))
print("GET /orders, no login:", orders.handle(Request("", 1)))
print("GET /orders, Ana:", orders.handle(Request("Ana", 2)))
print("GET /orders, Ana, call number 500:", orders.handle(Request("Ana", 500)))
