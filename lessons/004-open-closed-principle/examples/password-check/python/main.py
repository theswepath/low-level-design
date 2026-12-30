from passwords import HasNumber, LongEnough, NoSpaces, SignUpForm

form = SignUpForm([LongEnough(), HasNumber(), NoSpaces()])
for password in ("sunflower", "rose 7", "sunflower42"):
    print(f"{password}: {form.check(password)}")
