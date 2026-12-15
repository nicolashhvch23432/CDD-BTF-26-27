from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Direction, Port, Axis, Color, Stop, Button
from pybricks.tools import wait, StopWatch
from pybricks.robotics import DriveBase

hub = PrimeHub(top_side=Axis.Z, front_side=Axis.X)
left_motor = Motor(Port.E, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.D)
a_motor = Motor(Port.A)
b_motor = Motor(Port.B)

DIAMETRO_RODA = 62.4
DISTANCIA_RODAS = 115
drive_base = DriveBase(left_motor, right_motor, DIAMETRO_RODA, DISTANCIA_RODAS)

_ms = wait

VEL_MAX = 580

VEL_RETA = 580
VEL_RETA_RE = 580
ACEL_RETA_FRENTE = (1800, 1000)
ACEL_RETA_RE = (900, 900)

VEL_SUAVE = 300
ACEL_SUAVE = (650, 950)

VEL_DEVAGAR = 70
ACEL_DEVAGAR = (300, 300)

VEL_GIRO = 470
ACEL_GIRO = (500, 420)

VEL_GIRO_SUAVE = 60
ACEL_GIRO_SUAVE = (300, 300)

VEL_CURVA_PADRAO = 400
VEL_CURVA_MAX = VEL_MAX

FATOR_KP = 1.0
FATOR_KI = 1.0
FATOR_KD = 1.5

ASSENTAR_MAX_MS = 60
ASSENTAR_VEL = 4

MOSTRAR_GIROS = True

TIRAR_FOLGA = True
FOLGA_FORCA = 20
FOLGA_MS = 40

VEL_CURVA = VEL_GIRO
ACEL_CURVA, FREIO_CURVA = ACEL_GIRO

PID_PADRAO = drive_base.heading_control.pid()
_cronometro = StopWatch()

_ASSINATURA = b"GC"

def ler_correcao_giro():
    try:
        dados = hub.system.storage(0, read=4)
        if dados[0:2] == _ASSINATURA:
            valor = (dados[2] * 256 + dados[3]) / 100
            if 340 <= valor <= 380:
                return valor
    except Exception:
        pass
    return 360

def salvar_correcao_giro(valor):
    numero = int(round(valor * 100))
    hub.system.storage(0, write=_ASSINATURA + bytes([numero // 256, numero % 256]))

def motor_forca_total(motor, tempo_ms, sentido=1):
    motor.dc(100 * sentido)
    _ms(tempo_ms)
    motor.hold()

def aplicar_correcao_giro(valor=None):
    if valor is None:
        valor = ler_correcao_giro()
    try:
        hub.imu.settings(heading_correction=valor)
    except Exception:
        print("AVISO: atualize o firmware Pybricks para usar a correcao do giro")
    return valor

def esperar_giroscopio(limite_ms=600):
    _cronometro.reset()
    while not hub.imu.ready() and _cronometro.time() < limite_ms:
        _ms(10)

def configurar_base():
    drive_base.settings(
        straight_speed=VEL_RETA,
        straight_acceleration=ACEL_RETA_FRENTE,
        turn_rate=VEL_GIRO,
        turn_acceleration=ACEL_GIRO,
    )
    esperar_giroscopio()
    zerar_direcao()

def configurar_pid(fator_kp=FATOR_KP, fator_ki=FATOR_KI, fator_kd=FATOR_KD):
    kp, ki, kd, zona, taxa = PID_PADRAO
    kp = round(kp * fator_kp)
    ki = round(ki * fator_ki)
    kd = round(kd * fator_kd)
    drive_base.heading_control.pid(kp, ki, kd, zona, taxa)
    print("Kp:", kp, "Ki:", ki, "Kd:", kd)

def reset():
    drive_base.reset()
    zerar_direcao()

def parar():
    drive_base.brake()

def liberar_motores():
    drive_base.stop()
    left_motor.stop()
    right_motor.stop()
    a_motor.stop()
    b_motor.stop()

_alvo = 0.0

def zerar_direcao():
    global _alvo
    _alvo = drive_base.angle()

def _esperar_giro(limite_ms):
    _cronometro.reset()
    while not drive_base.done() and _cronometro.time() < limite_ms:
        _ms(5)

def _assentar():
    _cronometro.reset()
    parado = 0
    while _cronometro.time() < ASSENTAR_MAX_MS:
        if abs(hub.imu.angular_velocity(Axis.Z)) < ASSENTAR_VEL:
            parado += 1
            if parado >= 3:
                return
        else:
            parado = 0
        _ms(5)

def _tirar_folga(lado_esquerdo, lado_direito):
    drive_base.stop()
    if not TIRAR_FOLGA:
        return
    left_motor.dc(lado_esquerdo * FOLGA_FORCA)
    right_motor.dc(lado_direito * FOLGA_FORCA)
    _ms(FOLGA_MS)

def _reta(cm, velocidade, aceleracao, espera):
    sentido = 1 if cm >= 0 else -1
    _tirar_folga(sentido, sentido)
    drive_base.settings(straight_speed=min(velocidade, VEL_MAX),
                        straight_acceleration=aceleracao)
    drive_base.straight(cm * 10, wait=espera)

def andar_reto(cm, wait=True):
    if cm >= 0:
        _reta(cm, VEL_RETA, ACEL_RETA_FRENTE, wait)
    else:
        _reta(cm, VEL_RETA_RE, ACEL_RETA_RE, wait)

def andar_reto_suave(cm, wait=True):
    _reta(cm, VEL_SUAVE, ACEL_SUAVE, wait)

def andar_devagar(cm, wait=True):
    _reta(cm, VEL_DEVAGAR, ACEL_DEVAGAR, wait)

def andar_vel(cm, velocidade, wait=True):
    _reta(cm, abs(velocidade), ACEL_SUAVE, wait)

def andar_reto_pid(cm, wait=True):
    andar_reto(cm, wait)

def _giro(graus, velocidade, aceleracao, espera):
    global _alvo
    _alvo += graus
    inicio = drive_base.angle()
    sentido = 1 if graus >= 0 else -1
    _tirar_folga(sentido, -sentido)
    drive_base.settings(turn_rate=velocidade, turn_acceleration=aceleracao)
    drive_base.turn(graus, then=Stop.HOLD, wait=False)
    if not espera:
        return
    _esperar_giro(1000 + 2000 * abs(graus) / velocidade)
    _assentar()
    if MOSTRAR_GIROS:
        print("turn", graus, "| fez", round(drive_base.angle() - inicio, 1))

def turn(graus, wait=True):
    _giro(graus, VEL_GIRO, ACEL_GIRO, wait)

def turn_suave(graus, wait=True):
    _giro(graus, VEL_GIRO_SUAVE, ACEL_GIRO_SUAVE, wait)

def turn2(graus, wait=True):
    turn(graus, wait)

def curva(raio, angulo, velocidade=VEL_CURVA_PADRAO, wait=True):
    global _alvo
    velocidade = min(abs(velocidade), VEL_CURVA_MAX)
    drive_base.stop()
    drive_base.settings(straight_speed=velocidade,
                        straight_acceleration=ACEL_RETA_FRENTE,
                        turn_rate=VEL_GIRO,
                        turn_acceleration=ACEL_GIRO)
    drive_base.curve(raio, angulo, wait=wait)
    if wait:
        _assentar()
        _alvo = drive_base.angle()

def calibrar_giro(voltas=5):
    liberar_motores()
    aplicar_correcao_giro(360)
    hub.light.on(Color.RED)
    while not hub.imu.ready():
        _ms(10)
    hub.light.on(Color.BLUE)
    inicio = hub.imu.heading()
    print("Gire", voltas, "voltas e aperte o botao da DIREITA")
    while Button.RIGHT in hub.buttons.pressed():
        _ms(10)
    while Button.RIGHT not in hub.buttons.pressed():
        _ms(10)
    por_volta = abs(hub.imu.heading() - inicio) / voltas
    print("Leitura por volta:", round(por_volta, 2))
    if 340 <= por_volta <= 380:
        salvar_correcao_giro(por_volta)
        aplicar_correcao_giro(por_volta)
        hub.light.on(Color.GREEN)
        print("Correcao salva! Desligue o hub pelo botao para gravar.")
    else:
        aplicar_correcao_giro()
        hub.light.on(Color.ORANGE)
        print("Valor fora do normal. Confira as voltas e repita.")
    _ms(3000)

print("Correcao do giro:", aplicar_correcao_giro())
drive_base.use_gyro(True)
configurar_pid()
configurar_base()
