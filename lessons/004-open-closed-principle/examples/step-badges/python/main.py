from badges import BadgeBoard, EarlyBird, TenThousand, Walk

board = BadgeBoard([TenThousand(), EarlyBird()])
for day, walk in (("Mon", Walk(4000, 9)), ("Tue", Walk(12000, 6))):
    print(f"{day}: {walk.steps} steps at {walk.start_hour}:00, {board.earned_by(walk)}")
