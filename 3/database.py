import sqlite3

def veritabani_kur():
    conn = sqlite3.connect('okul.db')
    cursor = conn.cursor()
    # Tabloyu oluştur (Eğer yoksa)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS programlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sinif_adi TEXT UNIQUE,
            program_metni TEXT
        )
    ''')
    
    # Örnek veri girişi (Sadece tablo boşsa ekler)
    programlar = [
        ('9-A', 'Pazartesi: Matematik, Fizik\nSalı: Kimya, Biyoloji'),
        ('10-B', 'Pazartesi: Tarih, Coğrafya\nSalı: Edebiyat, İngilizce')
    ]
    cursor.executemany('INSERT OR IGNORE INTO programlar (sinif_adi, program_metni) VALUES (?, ?)', programlar)
    
    conn.commit()
    conn.close()

def program_getir(sinif_adi):
    conn = sqlite3.connect('okul.db')
    cursor = conn.cursor()
    cursor.execute('SELECT program_metni FROM programlar WHERE sinif_adi = ?', (sinif_adi,))
    sonuc = cursor.fetchone()
    conn.close()
    return sonuc[0] if sonuc else "Bu sınıfa ait program bulunamadı."