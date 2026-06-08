import pandas

data = pandas.read_csv("data/french_words.csv")
to_learn = data.to_dict(orient="records")