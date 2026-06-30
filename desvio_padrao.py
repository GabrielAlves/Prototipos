import statistics

# script que calcula a média e desvio padrão dos tempos de deploy dos protótipos.
# Esses números estão nos arquivos resultado_tempo_deploy.txt de cada protótipo

# Tempos de deploy prototipo1 (github.com/GabrielAlves/Prototipo1)
dados = [28, 28, 25, 37, 21, 34, 19, 23]

media = statistics.mean(dados)
desvio_amostral = statistics.stdev(dados)
print(f"Media: {media}")
print(f"Desvio Padrao Amostral: {desvio_amostral:.2f}")

# Tempos de deploy prototipo2 (https://github.com/GabrielAlves/Prototipo2)
dados = [126, 116, 127, 126, 127, 133, 123, 115, 117, 124]

desvio_amostral = statistics.stdev(dados)
media = statistics.mean(dados)
print(f"Media: {media}")
print(f"Desvio Padrao Amostral: {desvio_amostral:.2f}")

# Tempos de deploy prototipo3 (https://github.com/GabrielAlves/Prototipo3)
dados = [313, 294, 275, 291, 259, 309, 292, 312, 310, 314]

desvio_amostral = statistics.stdev(dados)
media = statistics.mean(dados)
print(f"Media: {media}")
print(f"Desvio Padrao Amostral: {desvio_amostral:.2f}")