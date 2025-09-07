import socket
from time import sleep


divice_name = socket.gethostname()
def wellcome():
    style = "=" * (len(divice_name) + 8)
    print(style)
    print(f"===={divice_name}====")
    print(style)
    
def akhir_program():
    print("game selesai")
    sleep(1)
    print("3....")
    sleep(1)
    print("2....")
    sleep(1)
    print("1.....")  
      
   
if __name__ == "__name__":
    wellcome()
    akhir_program()
   