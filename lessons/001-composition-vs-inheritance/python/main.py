from notifications import EmailChannel, Notifier, SlackChannel, SmsChannel

ben = Notifier([EmailChannel()])
ana = Notifier([EmailChannel(), SmsChannel()])

print(*ben.send("Ben", "Order shipped"), sep="\n")
print(*ana.send("Ana", "Order shipped"), sep="\n")

print("Then we plug in Slack for Ana")
ana.add(SlackChannel())
print(*ana.send("Ana", "Order delivered"), sep="\n")
