import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Tentukan universe (domain) untuk setiap variabel
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# 2. Definisikan himpunan fuzzy untuk setiap variabel
# Suhu (°C)
suhu['Dingin'] = fuzz.trapmf(suhu.universe, [0, 0, 15, 20])
suhu['Normal'] = fuzz.trimf(suhu.universe, [15, 20, 30])
suhu['Panas'] = fuzz.trapmf(suhu.universe, [25, 30, 40, 40])

# Kelembapan (%)
kelembapan['Kering'] = fuzz.trapmf(kelembapan.universe, [0, 0, 30, 40])
kelembapan['Lembab'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['Basah'] = fuzz.trapmf(kelembapan.universe, [60, 70, 100, 100])

# Kecepatan kipas (0-100)
kecepatan['Rendah'] = fuzz.trapmf(kecepatan.universe, [0, 0, 20, 30])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [20, 50, 80])
kecepatan['Tinggi'] = fuzz.trapmf(kecepatan.universe, [70, 80, 100, 100])

# 3. Tampilkan grafik fungsi keanggotaan
suhu.view()
plt.title('Fungsi Keanggotaan Suhu')
plt.show()

kelembapan.view()
plt.title('Fungsi Keanggotaan Kelembapan')
plt.show()

kecepatan.view()
plt.title('Fungsi Keanggotaan Kecepatan Kipas')
plt.show()

# 4. Definisikan aturan fuzzy (IF-THEN)
rule1 = ctrl.Rule(suhu['Panas'] | kelembapan['Basah'], kecepatan['Tinggi'])
rule2 = ctrl.Rule(suhu['Normal'] & kelembapan['Lembab'], kecepatan['Sedang'])
rule3 = ctrl.Rule(suhu['Dingin'] & kelembapan['Kering'], kecepatan['Rendah'])

# 5. Buat sistem kontrol dan simulasi
sistem_kontrol = ctrl.ControlSystem([rule1, rule2, rule3])
simulasi = ctrl.ControlSystemSimulation(sistem_kontrol)

# 6. Input dari pengguna
print("=== SISTEM FUZZY KECEPATAN KIPAS ===")
suhu_input = float(input("Masukkan suhu (0-40 °C): "))
kelembapan_input = float(input("Masukkan kelembapan (0-100 %): "))

# 7. Simulasi
simulasi.input['suhu'] = suhu_input
simulasi.input['kelembapan'] = kelembapan_input
simulasi.compute()

# 8. Hasil
output_kecepatan = simulasi.output['kecepatan']
print(f"\nKecepatan kipas yang direkomendasikan: {output_kecepatan:.2f}")

# 9. Tampilkan grafik hasil defuzzifikasi
kecepatan.view(simulasi)
plt.title('Hasil Defuzzifikasi Kecepatan Kipas')
plt.show()
