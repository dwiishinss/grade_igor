import config
import AI_first_step as AI1

data = config.readJson("config.json", "IFTM")

individuo = AI1.Individuo(data)
