import serial
import time

# ตั้งค่า Baud Rate เป็น 921600 และแกะรหัส NLink Protocol ให้คุณเห็นความสูงเป็นเมตรทันที
PORT = '/dev/cu.wchusbserial120'
BAUD = 921600

print(f"🔍 Checking Raw Data from {PORT} at {BAUD}...")
try:
    ser = serial.Serial(PORT, BAUD, timeout=1)
    while True:
        if ser.in_waiting > 0:
            # อ่านทีละ 1 Byte แล้วแปลงเป็น Hex ให้ดู
            byte = ser.read(1)
            print(f"{byte.hex().upper()}", end=' ')
            
except KeyboardInterrupt:
    print("\nDone.")
except Exception as e:
    print(f"Error: {e}")