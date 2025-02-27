import config
import AI_first_step as AI1

data = config.readJson("config.json", "IFTM")

gen = AI1.Gen(data, 100, 1000)

gen.calcula_fit()