from notifications import EmailChannel, NotificationService, PushChannel, SlackChannel, SmsChannel

ana = NotificationService([EmailChannel(), SmsChannel()])
ben = NotificationService([PushChannel()])

print(*ana.notify_user("Ana", "Order shipped"), sep="\n")
print(*ben.notify_user("Ben", "Order shipped"), sep="\n")

ana.add_channel(SlackChannel())
print(*ana.notify_user("Ana", "Order delivered"), sep="\n")
