import serial
import time

# ลองไล่เช็กทุก Baud Rate ที่เป็นไปได้
BAUD_RATES = [9600, 115200, 230400, 460800, 921600]
PORT = '/dev/cu.wchusbserial120' # เช็กชื่อพอร์ตอีกทีนะครับ

# คำสั่ง Modbus/Trigger มาตรฐานที่เซนเซอร์พวกนี้ชอบใช้
TRIGGERS = [
    b'\x01\x03\x00\x0F\x00\x01\xB5\xC9', # Modbus Read Distance
    b'\x42\x57\x02\x00\x00\x00\x01\x06', # Common TOF Trigger
    b'\x5A\x05\x00\x01\x60'              # Waveshare Set Active Mode
]

print(f"🕵️‍♂️ กำลังสแกนหาเซนเซอร์ที่พอร์ต {PORT}...")

for baud in BAUD_RATES:
    print(f"\n--- Testing Baud Rate: {baud} ---")
    try:
        ser = serial.Serial(PORT, baud, timeout=0.5)
        
        # 1. ฟังก่อน (Listen) ว่ามี Active Data ไหม?
        time.sleep(1)
        if ser.in_waiting > 0:
            data = ser.read(ser.in_waiting)
            print(f"✅ Found Active Data! (Hex): {data.hex().upper()[:40]}...")
            if data[:2] == b'\x59\x59':
                print("🎉 JACKPOT! เจอ Header 59 59 แล้ว!")
                break
        else:
            print("  ...เงียบ (Silent). ลองส่ง Trigger...")
            # 2. ถ้าเงียบ ลองส่งคำสั่งปลุก (Send Trigger)
            for i, cmd in enumerate(TRIGGERS):
                ser.write(cmd)
                time.sleep(0.2)
                if ser.in_waiting > 0:
                    resp = ser.read(ser.in_waiting)
                    print(f"  ⚡ Trigger #{i+1} สำเร็จ! ตอบกลับ: {resp.hex().upper()}")
                    break
        
        ser.close()
    except Exception as e:
        print(f"❌ Error: {e}")

print("\nจบการสแกน")