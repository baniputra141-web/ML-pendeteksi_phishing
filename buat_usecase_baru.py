from graphviz import Digraph

def buat_usecase_baru():
    dot = Digraph(comment='Use Case Diagram Baru', format='png')
    dot.attr(rankdir='LR', size='12,8')
    
    # Gaya default: Oval untuk Use Case
    dot.attr('node', shape='ellipse', style='filled', fillcolor='#e3f2fd', fontname='Arial', fontsize='11')
    
    # ==========================================
    # 1. AKTOR
    # ==========================================
    # Aktor User (Kiri)
    dot.node('user', '👨‍💻\nUser', shape='none', fontsize='14')
    
    # Aktor Sistem (Kanan)
    dot.node('system', '🤖\nSistem', shape='none', fontsize='14')

    # ==========================================
    # 2. USE CASE (Di dalam System Boundary)
    # ==========================================
    with dot.subgraph(name='cluster_system') as c:
        c.attr(label='Aplikasi Deteksi URL Phishing', style='dashed', color='blue', fontsize='14')
        
        # Use Case untuk User
        c.node('uc_input', 'Memasukkan URL')
        c.node('uc_hasil', 'Melihat Hasil\nPrediksi')
        c.node('uc_detail', 'Melihat Detail\nAnalisis Fitur')
        
        # Use Case untuk Sistem (Backend)
        c.node('uc_validasi', 'Validasi Input\n(Tidak Kosong)')
        c.node('uc_ekstraksi', 'Ekstraksi 16 Fitur\n(Feature Engineering)')
        c.node('uc_prediksi', 'Klasifikasi\n(Random Forest)')
        c.node('uc_output', 'Menampilkan\nPeringatan')

    # ==========================================
    # 3. GARIS PENGHUBUNG (ASSOCIATION & RELASI)
    # ==========================================
    
    # User berinteraksi dengan use case ini
    dot.edge('user', 'uc_input')
    dot.edge('user', 'uc_hasil')
    
    # Sistem melakukan use case ini
    dot.edge('system', 'uc_validasi', style='dashed')
    dot.edge('system', 'uc_ekstraksi', style='dashed')
    dot.edge('system', 'uc_prediksi', style='dashed')
    dot.edge('system', 'uc_output', style='dashed')

    # Relasi <<include>> (Wajib terjadi)
    # Untuk memproses input, sistem wajib validasi
    dot.edge('uc_input', 'uc_validasi', label='<<include>>', style='dashed', arrowhead='vee')
    # Untuk memprediksi, sistem wajib ekstraksi fitur
    dot.edge('uc_prediksi', 'uc_ekstraksi', label='<<include>>', style='dashed', arrowhead='vee')
    # Untuk menampilkan hasil, sistem wajib melakukan prediksi
    dot.edge('uc_output', 'uc_prediksi', label='<<include>>', style='dashed', arrowhead='vee')

    # Relasi <<extend>> (Opsional)
    # Melihat detail fitur adalah opsional dari melihat hasil
    dot.edge('uc_detail', 'uc_hasil', label='<<extend>>', style='dashed', arrowhead='vee')

    # Render
    dot.render('use_case_baru', view=False)
    print("Berhasil dibuat: use_case_baru.png")

if __name__ == "__main__":
    buat_usecase_baru()