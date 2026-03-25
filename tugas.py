import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Definisi Variabel Input (Antecedent) dan Output (Consequent)
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# 2. Membership Function (Himpunan Fuzzy)
# Variabel Suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['sejuk'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Variabel Kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['lembab'] = fuzz.trimf(kelembapan.universe, [30, 60, 90])
kelembapan['basah'] = fuzz.trimf(kelembapan.universe, [70, 100, 100])

# Variabel Kecepatan Kipas
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat'] = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# 3. Aturan Fuzzy (Rule Base)
rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['basah'], kecepatan['lambat'])
rule2 = ctrl.Rule(suhu['sejuk'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['panas'] | kelembapan['kering'], kecepatan['cepat'])

# 4. Mesin Inferensi
kipas_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
simulasi_kipas = ctrl.ControlSystemSimulation(kipas_ctrl)

# 5. Contoh Pengujian
# Masukkan input suhu 32°C dan kelembapan 40%
simulasi_kipas.input['suhu'] = 32
simulasi_kipas.input['kelembapan'] = 40

# Hitung defuzzifikasi
simulasi_kipas.compute()

print(f"Hasil Kecepatan Kipas: {simulasi_kipas.output['kecepatan']:.2f}%")

# Visualisasi
suhu.view()
kelembapan.view()
kecepatan.view(sim=simulasi_kipas)
plt.show()