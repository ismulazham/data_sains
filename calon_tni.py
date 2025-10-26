import pandas as pd

# Baca data dari file CSV
df = pd.read_csv('calon_tni.csv')

print("=== Data Calon TNI ===")
print(df)

# === Statistik Dasar ===
print("\n=== Statistik Dasar Tinggi Badan ===")
print(df['tinggi'].describe())

mean_tinggi = df['tinggi'].mean()
max_tinggi = df['tinggi'].max()
min_tinggi = df['tinggi'].min()
median_tinggi = df['tinggi'].median()

print(f"\nRata-rata tinggi : {mean_tinggi:.2f} cm")
print(f"Tertinggi         : {max_tinggi} cm")
print(f"Terendah          : {min_tinggi} cm")
print(f"Median            : {median_tinggi:.2f} cm")

# === Calon di atas rata-rata tinggi ===
print("\n=== Calon di atas rata-rata tinggi ===")
di_atas_rata = df[df['tinggi'] > mean_tinggi]
print(di_atas_rata[['nama', 'alamat', 'tinggi']])

# === Urutan dari Tertinggi ke Terendah ===
print("\n=== Urutan dari Tertinggi ke Terendah ===")
urut_tinggi = df.sort_values(by='tinggi', ascending=False)
print(urut_tinggi[['nama', 'alamat', 'tinggi']])

# === Kategori tinggi ===
def kategori_tinggi(t):
    if t < 170:
        return 'Pendek'
    elif 170 <= t < 180:
        return 'Sedang'
    else:
        return 'Tinggi'

df['kategori'] = df['tinggi'].apply(kategori_tinggi)

print("\n=== Data dengan Kategori ===")
print(df)

# === Jumlah calon per kategori ===
print("\n=== Jumlah Calon per Kategori ===")
print(df['kategori'].value_counts())

# === Statistik lanjutan ===
std_tinggi = df['tinggi'].std()
var_tinggi = df['tinggi'].var()

print("\n=== Statistik Lanjutan ===")
print(f"Standar Deviasi : {std_tinggi:.2f}")
print(f"Variansi        : {var_tinggi:.2f}")

# === Calon dengan tinggi tertinggi ===
print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
tertinggi = df[df['tinggi'] == max_tinggi].iloc[0]
print(f"Nama    : {tertinggi['nama']}")
print(f"Alamat  : {tertinggi['alamat']}")
print(f"Tinggi  : {tertinggi['tinggi']} cm")