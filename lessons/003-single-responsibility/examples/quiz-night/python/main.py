from quiznight import QuizHost, Score, ScoreSheet

owls = Score("Owls", [8, 6, 7])
print(QuizHost().announce(owls))
print(ScoreSheet().row(owls))
