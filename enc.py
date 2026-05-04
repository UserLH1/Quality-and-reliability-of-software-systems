from cryptography.fernet import Fernet

# ==========================================
# MODUL 1: Gestionarea Cheii de Securitate
# ==========================================
def genereaza_si_salveaza_cheie(nume_fisier_cheie="secret.key"):
    """Generează o cheie nouă (o 'parolă' unică) și o salvează pe disc."""
    cheie = Fernet.generate_key()
    with open(nume_fisier_cheie, "wb") as fisier:
        fisier.write(cheie)
    print(f"[+] Cheia a fost generată și salvată în fișierul: {nume_fisier_cheie}")

def incarca_cheie(nume_fisier_cheie="secret.key"):
    """Încarcă cheia salvată de pe disc pentru a o putea folosi."""
    try:
        with open(nume_fisier_cheie, "rb") as fisier:
            return fisier.read()
    except FileNotFoundError:
        print(f"[-] EROARE (Robustețe): Fișierul cheie '{nume_fisier_cheie}' nu a fost găsit!")
        return None

# ==========================================
# MODUL 2: Criptarea (Blocarea fișierului)
# ==========================================
def cripteaza_fisier(nume_fisier, cheie):
    """Ia un fișier normal, îl amestecă folosind cheia și îl salvează cu extensia .enc"""
    motor_criptare = Fernet(cheie)
    
    try:
        # 1. Citim fișierul normal
        with open(nume_fisier, "rb") as fisier:
            date_originale = fisier.read()
        
        # 2. Criptăm datele
        date_criptate = motor_criptare.encrypt(date_originale)
        
        # 3. Salvăm noul fișier criptat
        fisier_criptat = nume_fisier + ".enc"
        with open(fisier_criptat, "wb") as fisier:
            fisier.write(date_criptate)
            
        print(f"[+] SUCCES: '{nume_fisier}' a fost criptat -> '{fisier_criptat}'.")
        
    except FileNotFoundError:
        print(f"[-] EROARE: Fișierul '{nume_fisier}' pe care vrei să îl criptezi nu există.")

# ==========================================
# MODUL 3: Decriptarea (Deblocarea fișierului)
# ==========================================
def decripteaza_fisier(nume_fisier_criptat, cheie):
    """Ia fișierul .enc, aplică cheia corectă și reface fișierul original."""
    motor_criptare = Fernet(cheie)
    
    try:
        # 1. Citim datele amestecate (criptate)
        with open(nume_fisier_criptat, "rb") as fisier:
            date_criptate = fisier.read()
            
        # 2. Decriptăm datele înapoi la starea originală
        date_decodate = motor_criptare.decrypt(date_criptate)
        
        # 3. Salvăm fișierul recuperat
        nume_original = nume_fisier_criptat.replace(".enc", "_recuperat.txt")
        with open(nume_original, "wb") as fisier:
            fisier.write(date_decodate)
            
        print(f"[+] SUCCES: Fișierul a fost decriptat -> '{nume_original}'.")
        
    except Exception as e:
        # Dacă cheia e greșită sau fișierul e corupt, intră aici (Demonstrație de robustețe)
        print(f"[-] EROARE LA DECRIPTARE: Cheie invalidă sau fișier corupt. Detalii: {e}")

# ==========================================
# MENIUL PRINCIPAL (Cum rulăm programul)
# ==========================================
if __name__ == "__main__":
    print("=== Utilitar Simplu de Criptare ===")
    
    # PASUL A: Creează un fișier de test (doar pentru a avea pe ce să lucrăm)
    with open("mesaj_secret.txt", "w") as f:
        f.write("Acesta este un mesaj top secret pentru cursul de Software Quality!")
    print("[*] Am creat fișierul de test 'mesaj_secret.txt'")
    print("-" * 40)

    # PASUL B: Rulăm fluxul aplicației
    genereaza_si_salveaza_cheie()              # 1. Facem cheia
    cheia_mea = incarca_cheie()                # 2. O încărcăm în memorie
    
    if cheia_mea:
        cripteaza_fisier("mesaj_secret.txt", cheia_mea)      # 3. Criptăm fișierul
        decripteaza_fisier("mesaj_secret.txt.enc", cheia_mea) # 4. Îl decriptăm înapoi