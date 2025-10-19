import serial
import time

porta = '/dev/ttyACM0'
baudrate = 9600

try:
    arduino = serial.Serial(porta, baudrate, timeout=1)
    time.sleep(2)
    print("Conectado ao Arduino com sucesso!")
except Exception as e:
    print("Erro ao conectar.")
    exit()

print("Instruções:")
print("L para ligar;\n")
print("D para desligar;\n")
print("Q para sair.\n")

while True:
    instrucao = input("Input: ").upper()

    if instrucao == 'Q':
        print("Encerrando.")
        arduino.close()
        break
    elif instrucao in['L', 'D']:
        arduino.write(instrucao.encode())
        time.sleep(0.1)
        resposta = arduino.readline().decode().strip()

        if resposta:
            print(f"Arduino respondeu {resposta}")

        else:
            print("Arduino sem resposta")
    else:
        print("Comando inválido")