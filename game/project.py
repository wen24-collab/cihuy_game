
import random
import main
def start():
    while True:
        
        print(f'''halooo coba lihat cihuy ada di nomer berapa ?: ''')

        posisi_gambar = random.randint(1,5)
        
        si_cihuy = "[]"
        posisi = [si_cihuy] * 5 #INI ADALAH TEMPAT CIHUY KOSONG
        posisi_kosong = posisi.copy() #INI ADALAH TEMPAT CIHUY KOSONG COPY
        posisi[posisi_gambar - 1] = "-_-"

        
        print(" ".join(posisi_kosong))
        
        jawaban_user = int(input("dinomer berapa cihuy berada [1,2,3,4,5]: "))
        while jawaban_user not in [1, 2, 3, 4, 5]:
            print("tolong jawab antara 1 sampai 5")
            jawaban_user = int(input("dinomer berapa cihuy berada [1,2,3,4,5]: "))


        if jawaban_user == posisi_gambar: 
            print(f"selamat kamu menang jawaban kamu cihuy ada di sini \n {"  ".join(posisi)} ")
        else:
            print(f"maaf jawaban kamu salah cihuy ada di sini \n {"  ".join(posisi)} ")
        
            
        main_lagi = input("apakah kamuu mau main lagi [y/n]: ")
        if main_lagi == "n":
            print("terimakasih sudah bermain")
            main.game()
if __name__ == "__main__":
    start()