from pybricks.tools import wait,StopWatch,hub_menu
from funcoes_btf import hub,andar_reto_suave,reset,drive_base,a_motor,b_motor,andar_reto,turn,left_motor,right_motor,turn2,liberar_motores,configurar_base,configurar_pid,curva
timer = StopWatch()
def saida_1():
    drive_base.reset()
    drive_base.straight(-3)
    andar_reto(20,400)
    turn(-13,400)
    andar_reto(16,400)
    turn(13,400)
    andar_reto(20,400)
    andar_reto(-25,400)
def saida_2():
    curva(440,50)
    andar_reto(8,400)
    a_motor.run_target(1000,300)
    andar_reto_suave(-45,400)
def saida_3():
    b_motor.run_target(500,-40,wait=False)
    a_motor.run_time(400,1300,wait=False)
    andar_reto(70,400)
    left_motor.run_angle(400,48)
    andar_reto(8,300)
    turn(-13.5,450)
    andar_reto_suave(-7,450)
    b_motor.run_target(500,-10)
    andar_reto(14,450)
    andar_reto(-15,400)
    turn(-10.5,300)
    andar_reto(18,300)
    a_motor.run_time(-500,1300)
    a_motor.run_time(500,1300)
    b_motor.run_target(400,60)
    curva(-1500,-35)
def saida_4():
    andar_reto(70,400)
    turn(-37,400)
    andar_reto(15,100)
    a_motor.run_time(-500,1300)
    andar_reto(-15,400)
    turn(-70)
    andar_reto(70,900)

    pass
def saida_5():
    b_motor.run_target(500,57,wait=False)
    andar_reto(2,400)
    left_motor.run_angle(1000,347)
    andar_reto(48,400)
    right_motor.run_angle(1000,300)
    turn(50,400)
    andar_reto(-67,400)
def saida_6():
    andar_reto(30,900)
def saida_7():
    drive_base.use_gyro(True)
    turn(-2,200)
    andar_reto_suave(29,300)
    turn(10,100)
    b_motor.run_target(100,-24)
    andar_reto(-16,400)
    andar_reto(6,450)
    b_motor.run_target(700,53)
    andar_reto(-30,900)
def saida_8():
    drive_base.use_gyro(True)
    b_motor.run_target(500,50,wait=False)
    andar_reto_suave(73,450)
    left_motor.run_angle(170,170)
    andar_reto_suave(12,450)
    a_motor.run_time(1000,1000)
    andar_reto_suave(-17,400)
    right_motor.run_angle(600,-180)
    andar_reto(-35,450)
    right_motor.run_angle(600,200)
    b_motor.run_target(600,-35)
    andar_reto(16,56)
    b_motor.run_target(2000,50)
    andar_reto(2,56)
    andar_reto(-10,450)
    b_motor.run_target(2000,-22)
    turn(86,250)
    andar_reto(20,400)
    andar_reto(-9,450)
    turn(-19,850)
    curva(600,100)
def saida_9():
    b_motor.run_target(2000,-32,wait=False)
    andar_reto_suave(46,250)
    turn(-15,40)
    b_motor.run_target(50,0)
    andar_reto_suave(-21,200)
    b_motor.run_target(40,-24)
    turn(13,600)
    b_motor.run_target(40,-48)
    andar_reto(-20,900)
def saida_10():
    pass
def saida_11():
    pass
saidas = [saida_1,saida_2,saida_3,saida_4,saida_5,saida_6,saida_7,saida_8,saida_9,saida_10,saida_11]
simbolos = ["1","2","3","4","5","6","7","8","9","A","B"]
proxima_saida = 1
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
    saidas[numero_saida-1]()
    wait(150)
    print("Saida finalizada:",numero_saida)
    print("Tempo(ms):",timer.time())
    print("Distancia(mm):",drive_base.distance())
    print("Angulo(graus):",drive_base.angle())
    liberar_motores()
    proxima_saida = numero_saida%11+1
    wait(500)
