import streamlit as st
import numpy as np

# Konfigurasi halaman
st.set_page_config(
    page_title="Cryptography App",
    page_icon="🔐",
    layout="wide"
)

# Fungsi untuk Caesar Cipher
def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    
    for char in text:
        if char.isalpha():
            # Tentukan base berdasarkan huruf besar atau kecil
            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')
            
            # Geser karakter
            if mode == 'encrypt':
                shifted_char = chr((ord(char) - base + shift) % 26 + base)
            else:  # decrypt
                shifted_char = chr((ord(char) - base - shift) % 26 + base)
            
            result += shifted_char
        else:
            # Biarkan karakter non-alfabet tetap
            result += char
    
    return result

# Fungsi untuk Rail Fence Cipher (versi acak)
def rail_fence_cipher(text, rails, mode='encrypt'):
    if rails <= 1:
        return text
    
    if mode == 'encrypt':
        # Buat matriks untuk rail fence
        fence = [[''] * len(text) for _ in range(rails)]
        rail = 0
        direction = 1
        
        # Isi matriks dengan karakter dalam pola zig-zag
        for i, char in enumerate(text):
            fence[rail][i] = char
            
            # Tentukan rail berikutnya
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
                
            rail += direction
        
        # Baca secara horizontal untuk mendapatkan ciphertext
        result = ''
        for r in range(rails):
            for c in range(len(text)):
                if fence[r][c] != '':
                    result += fence[r][c]
        
        return result
    
    else:  # decrypt
        # Buat matriks untuk rail fence
        fence = [[''] * len(text) for _ in range(rails)]
        rail = 0
        direction = 1
        
        # Tentukan posisi karakter di rail fence
        positions = []
        for i in range(len(text)):
            positions.append(rail)
            
            # Tentukan rail berikutnya
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
                
            rail += direction
        
        # Isi matriks dengan karakter ciphertext
        index = 0
        for r in range(rails):
            for c in range(len(text)):
                if positions[c] == r:
                    fence[r][c] = text[index]
                    index += 1
        
        # Baca dalam pola zig-zag untuk mendapatkan plaintext
        result = ''
        rail = 0
        direction = 1
        
        for i in range(len(text)):
            result += fence[rail][i]
            
            # Tentukan rail berikutnya
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
                
            rail += direction
        
        return result

# UI Streamlit
st.title("🔐 CRYPTOGRAPHY")
st.subheader("FADINA LAILA HIDAYATI (24.83.1109)")
st.markdown("---")

# Membuat tab untuk kedua cipher
tab1, tab2 = st.tabs(["Caesar Cipher", "Rail Fence Cipher"])

# Tab Caesar Cipher
with tab1:
    st.header("Caesar Cipher")
    st.markdown("""
    **Penjelasan**: 
    Caesar Cipher adalah modifikasi yang menggeser sejauh 3 simbol awal.
    
    **Keterangan**: key (3)
    """)
    
    # Input untuk Caesar Cipher
    col1, col2 = st.columns(2)
    
    with col1:
        caesar_text = st.text_area("Masukkan teks untuk Caesar Cipher:", 
                                  value="HELLO WORLD", 
                                  height=100)
    
    with col2:
        caesar_mode = st.radio("Mode:", ["Enkripsi", "Dekripsi"], 
                              key="caesar_mode")
        shift_value = st.slider("Nilai pergeseran (key):", 
                               min_value=1, max_value=25, value=3)
    
    # Tombol proses Caesar Cipher
    if st.button("Proses Caesar Cipher", key="caesar_button"):
        mode = 'encrypt' if caesar_mode == "Enkripsi" else 'decrypt'
        result = caesar_cipher(caesar_text, shift_value, mode)
        
        st.success("Hasil:")
        st.code(result, language="text")
    
    # Contoh Caesar Cipher
    st.subheader("Contoh Caesar Cipher")
    
    example_text = "KRIPTOGRAFI"
    encrypted_example = caesar_cipher(example_text, 3, 'encrypt')
    
    col_ex1, col_ex2 = st.columns(2)
    with col_ex1:
        st.write("Plaintext:")
        st.info(example_text)
    
    with col_ex2:
        st.write(f"Ciphertext (dengan key={3}):")
        st.info(encrypted_example)

# Tab Rail Fence Cipher
with tab2:
    st.header("Rail Fence Cipher (acak)")
    st.markdown("""
    **Penjelasan**: 
    Seperti materi yang sebelumnya tetapi penulisan atau tata letaknya dibuat acak.
    """)
    
    # Input untuk Rail Fence Cipher
    col1, col2 = st.columns(2)
    
    with col1:
        rail_text = st.text_area("Masukkan teks untuk Rail Fence Cipher:", 
                                value="KRIPTOGRAFI", 
                                height=100)
    
    with col2:
        rail_mode = st.radio("Mode:", ["Enkripsi", "Dekripsi"], 
                            key="rail_mode")
        rail_count = st.slider("Jumlah rails:", 
                              min_value=2, max_value=10, value=3)
    
    # Tombol proses Rail Fence Cipher
    if st.button("Proses Rail Fence Cipher", key="rail_button"):
        mode = 'encrypt' if rail_mode == "Enkripsi" else 'decrypt'
        result = rail_fence_cipher(rail_text, rail_count, mode)
        
        st.success("Hasil:")
        st.code(result, language="text")
    
    # Contoh Rail Fence Cipher
    st.subheader("Contoh Rail Fence Cipher")
    
    example_text = "KRIPTOGRAFI"
    rails_example = 3
    encrypted_example = rail_fence_cipher(example_text, rails_example, 'encrypt')
    
    col_ex1, col_ex2 = st.columns(2)
    with col_ex1:
        st.write(f"Plaintext (dengan {rails_example} rails):")
        st.info(example_text)
    
    with col_ex2:
        st.write("Ciphertext:")
        st.info(encrypted_example)

# Bagian penjelasan umum
st.markdown("---")
st.subheader("Tabel & Penjelasan")

col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown("""
    **Caesar Cipher:**
    - Menggeser setiap huruf sejauh nilai key
    - Key = 3 (sesuai contoh di materi)
    - Contoh: A → D, B → E, C → F, dst.
    """)

with col_info2:
    st.markdown("""
    **Rail Fence Cipher:**
    - Menulis teks dalam pola zig-zag
    - Membaca hasil secara horizontal
    - Rail menentukan tinggi pola zig-zag
    """)

# Footer
st.markdown("---")
st.markdown("### TERIMAKASIH")
st.caption("Program ini dibuat berdasarkan materi Cryptography tentang Rail Cipher dan Caesar Cipher")

# Tambahkan CSS untuk styling
st.markdown("""
<style>
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f2f6;
        border-radius: 5px 5px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #4CAF50;
        color: white;
    }
    
    .stButton button {
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border-radius: 5px;
        padding: 10px 24px;
    }
</style>
""", unsafe_allow_html=True)
