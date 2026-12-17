
#verdadeiro e o de baixo
from pybricks.tools import wait,StopWatch,hub_menu
from pybricks.parameters import Color
import funcoes_btf as F
from funcoes_btf import hub,drive_base,a_motor,b_motor,left_motor,right_motor,reset,liberar_motores,configurar_base,configurar_pid,andar_reto,andar_reto_suave,andar_devagar,turn,turn_suave,turn2,curva,calibrar_giro
timer = StopWatch()
def saida_1():
    drive_base.reset()
    andar_reto(20)
    turn(-13)
    andar_reto(16)
    turn(13)
    andar_reto(14)
    andar_reto(-28)
def saida_2():
    a_motor.run_target(1000,-280,wait=False)
    curva(400,50)
    andar_reto(17.5)
    a_motor.run_target(1000,250)
    andar_reto(-45)
    turn(50)
    a_motor.run_target(1000,-280)
    andar_reto(65.5)
    right_motor.run_angle(10000,380)
    right_motor.run_angle(900,-230)
    andar_reto(-70)

def saida_3():
    a_motor.run_angle(-500,100, wait=False)
    andar_reto(84)
    right_motor.run_angle(400,130)
    andar_devagar(10)
    curva(-590,-70)
    andar_reto(-25)
    
    
def saida_4():
    andar_reto(80)
    left_motor.run_angle(400,65)
    b_motor.run_target(500,-42)
    andar_reto(3)
    left_motor.run_angle(400,-66.5)
    andar_reto(-5)
    b_motor.run_target(500,-5)
    andar_reto_suave(13)
    andar_reto(-70)
    turn(40)
    andar_reto(-20)
    
    
def saida_5():
    drive_base.use_gyro(True)
    andar_reto(24)
    turn(40)
    andar_reto(58)
    left_motor.run_angle(120,-147)
    b_motor.run_target(220,3)
    andar_devagar(12)
    b_motor.run_target(820,37)
    andar_reto(-9)
    b_motor.run_target(320,5)
    andar_reto_suave(27)
    andar_reto_suave(-27)
    turn(-145)
    andar_reto(48)
    

def saida_6():
    andar_reto(30)
def saida_7():
    turn(-2)
    andar_reto(31)
    turn_suave(10)
    b_motor.run_target(400,-24)
    andar_reto(-19)
    andar_reto(7)
    b_motor.run_target(700,80)
    andar_reto(-25)
def saida_8():
    b_motor.run_target(500,50,wait=False)
    andar_reto(73)
    left_motor.run_angle(400,170)
    andar_reto_suave(12)
    a_motor.run_time(10000,1000)
    andar_reto_suave(-17)
    right_motor.run_angle(600,-180)
    andar_reto(-35)
    right_motor.run_angle(600,200)
    b_motor.run_target(600,-37.5)
    andar_devagar(14)
    b_motor.run_target(9000,50)
    andar_reto(-13)
    left_motor.run_angle(600,329) #ANDRESSA
    andar_reto(17)
    andar_reto(-7)
    turn(-17)
    andar_reto(12)
    turn(44)
    andar_reto(45)

def saida_9():
    a_motor.run_time(-400,900, wait=False)
    b_motor.run_target(2000,-36,wait=False)
    andar_reto_suave(49)
    turn(-15)
    b_motor.run_target(50,0)
    andar_reto_suave(-21.5)
    b_motor.run_target(40,-24)
    turn(13)
    a_motor.run_time(400,900,wait=False)
    b_motor.run_target(40,-48)
    andar_reto(-20)
def saida_10():
    b_motor.run_target(500, 50, wait=False)
    andar_reto(10)
    right_motor.run_angle(400,155)
    andar_reto(28,600)
    a_motor.run_time(-400,790)
    andar_reto(-38,900)
    turn(45)
    pass
def saida_11():
    drive_base.use_gyro(True)
    andar_reto(5)
    turn(-55)
    andar_reto(53.5)
    left_motor.run_angle(300,190)
    andar_reto_suave(24)
    turn(-90)
    andar_devagar(10)
    a_motor.run_time(600,800)
    a_motor.run_time(-600,700)
    a_motor.run_time(600,800)
    a_motor.run_time(-600,700)
    andar_reto(-7)
    
saidas = [saida_1,saida_2,saida_3,saida_4,saida_5,saida_6,saida_7,saida_8,saida_9,saida_10,saida_11]
simbolos = ["1","2","3","4","5","6","7","8","9","A","B"]
proxima_saida = 1
if not hasattr(F,"_alvo"):
    print("AVISO: funcoes_btf.py desatualizado! Use a versao 2.5.")
print("PID reta:",drive_base.distance_control.pid())
print("PID curva:",drive_base.heading_control.pid())
while True:
    liberar_motores()
    opcoes = simbolos[proxima_saida-1:]+simbolos[:proxima_saida-1]
    selected = hub_menu(*opcoes)
    numero_saida = simbolos.index(selected)+1
    drive_base.use_gyro(True)
    drive_base.reset()
    configurar_base()
    timer.reset()
    print("Iniciando saida:",numero_saida)
    try:
        saidas[numero_saida-1]()
    except Exception as erro:
        liberar_motores()
        hub.light.on(Color.RED)
        print("ERRO na saida",numero_saida,":",erro)
        wait(1000)
    wait(50)
    print("Saida finalizada:",numero_saida)
    print("Tempo(ms):",timer.time())
    print("Distancia(mm):",drive_base.distance())
    print("Angulo(graus):",round(drive_base.angle(),1))
    if hasattr(F,"_alvo"):
        print("Erro de angulo(graus):",round(drive_base.angle()-F._alvo,1))
    liberar_motores()
    proxima_saida = numero_saida%len(saidas)+1

