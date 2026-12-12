import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 8)
ax.axis('off')

# Latar Belakang Zona
ax.add_patch(patches.Rectangle((0.2, 0.2), 4.2, 7.6, fill=True, color='#e3f2fd', ec='blue', lw=2, ls='--'))
ax.add_patch(patches.Rectangle((4.8, 0.2), 4.2, 7.6, fill=True, color='#e8f5e9', ec='green', lw=2, ls='--'))
ax.add_patch(patches.Rectangle((9.4, 0.2), 4.2, 7.6, fill=True, color='#fff9c4', ec='orange', lw=2, ls='--'))

# Judul Zona
ax.text(2.3, 7.3, "ZONA 1: TRAINING (Offline)", fontsize=14, weight='bold', ha='center', color='darkblue')
ax.text(6.9, 7.3, "ZONA 2: DEPLOYMENT", fontsize=14, weight='bold', ha='center', color='darkgreen')
ax.text(11.5, 7.3, "ZONA 3: USER INTERFACE", fontsize=14, weight='bold', ha='center', color='#b8860b')

# Kotak-kotak
boxes = {
    'Dataset': (1.5, 6.0, 'Dataset\n(CSV)', '#ffffff'),
    'Preprocessing': (1.5, 4.5, 'Preprocessing &\nFeature Eng.', '#ffffff'),
    'Model': (1.5, 3.0, 'Training Model\n(Random Forest)', '#ffffff'),
    'Joblib': (1.5, 1.5, 'Model (.joblib)\nTerkompresi', '#ffffff'),
    'GitHub': (5.8, 4.5, 'GitHub\nRepository', '#ffffff'),
    'Streamlit': (5.8, 2.5, 'Streamlit\nCloud', '#ffffff'),
    'User': (10.5, 5.5, 'User\n(PC / HP)', '#ffffff'),
    'Input': (10.5, 3.5, 'Input URL', '#ffffff'),
    'Output': (10.5, 1.5, 'Hasil Prediksi\n(Merah / Hijau)', '#ffffff')
}

for key, (x, y, text, color) in boxes.items():
    ax.add_patch(patches.FancyBboxPatch((x-0.8, y-0.5), 1.8, 1.0, boxstyle="round,pad=0.1", 
                                        ec='black', fc=color, lw=1.5))
    ax.text(x+0.1, y, text, ha='center', va='center', fontsize=11, weight='bold')

# Panah
arrow_props = dict(arrowstyle='->', lw=2, color='black')

# Alur Zona 1
ax.annotate('', xy=(1.5, 5.6), xytext=(1.5, 5.0), arrowprops=arrow_props)
ax.annotate('', xy=(1.5, 4.1), xytext=(1.5, 3.5), arrowprops=arrow_props)
ax.annotate('', xy=(1.5, 2.6), xytext=(1.5, 2.0), arrowprops=arrow_props)

# Alur antar Zona
ax.annotate('', xy=(5.0, 1.5), xytext=(2.3, 1.5), arrowprops=dict(arrowstyle='->', lw=2, color='blue', ls='--'))
ax.annotate('', xy=(5.0, 2.5), xytext=(5.0, 4.0), arrowprops=arrow_props) # GitHub ke Streamlit
ax.annotate('', xy=(9.7, 3.5), xytext=(6.6, 2.5), arrowprops=dict(arrowstyle='->', lw=2, color='green', ls='--'))

# Alur di Zona 3
ax.annotate('', xy=(10.5, 5.0), xytext=(10.5, 4.0), arrowprops=arrow_props)
ax.annotate('', xy=(10.5, 3.0), xytext=(10.5, 2.0), arrowprops=arrow_props)

plt.title("Arsitektur Sistem Deteksi URL Phishing", fontsize=18, weight='bold', pad=20)
plt.tight_layout()
plt.savefig('arsitektur_sistem.png', dpi=300)
print("Gambar berhasil disimpan sebagai 'arsitektur_sistem.png'")