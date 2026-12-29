from picnic import GrandpasKnee, PhoneApp, PicnicPlanner

print(PicnicPlanner(PhoneApp()).plan("Saturday"))
print(PicnicPlanner(GrandpasKnee(aches=True)).plan("Saturday"))
