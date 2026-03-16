import serial
import time
from collections import deque

# --- ⚙️ Config สำหรับ Waveshare TOF (D) ---
SERIAL_PORT = '/dev/cu.wchusbserial120'  # ชื่อพอร์ตของคุณ
BAUD_RATE = 921600  # 🚀 ความเร็วแสงที่แท้จริง!

def start_reading():
    print(f"🌲 เริ่มต้นระบบวัดความสูง (Protocol: Nooploop/Waveshare)")
    print(f"🔌 Port: {SERIAL_PORT} @ {BAUD_RATE}")
    
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
        print("✅ เชื่อมต่อสำเร็จ! กำลังรอ Header 57 00 FF 00...")
        
        buffer = b''
        
        while True:
            # อ่านข้อมูลทีละนิดเข้ามาใน Buffer
            if ser.in_waiting > 0:
                buffer += ser.read(ser.in_waiting)
                
                # มองหา Header: 57 00 FF 00
                while len(buffer) >= 16: # Frame ปกติยาว 16 bytes
                    # เช็ก 4 bytes แรกว่าเป็น Header ไหม
                    if buffer[0:4] == b'\x57\x00\xff\x00':
                        
                        # --- 🔓 ถอดรหัส (Decoding Logic) ---
                        # ข้อมูลระยะทางอยู่ที่ Byte 8, 9, 10 (เป็นหน่วย mm แบบ 24-bit)
                        # ตาม Spec: Dist = Byte8 | (Byte9 << 8) | (Byte10 << 16)
                        
                        dist_mm = buffer[8] | (buffer[9] << 8) | (buffer[10] << 16)
                        dist_m = dist_mm / 1000.0 # แปลงเป็นเมตร
                        
                        signal = buffer[12] # ความแรงสัญญาณ (Quality)
                        
                        # แสดงผล
                        if dist_m < 50.0:
                            print(f"🌲 ความสูง: {dist_m:5.3f} m | Signal: {signal} | Hex: {buffer[8:11].hex()}")
                        
                        # ลบ Frame นี้ออกจาก Buffer แล้วไปต่อ
                        buffer = buffer[16:]
                        
                    else:
                        # ถ้าไม่ใช่ Header ให้ขยับไป 1 ช่องแล้วหาใหม่ (Sliding)
                        buffer = buffer[1:]
                        
            time.sleep(0.001) # ให้ CPU พักนิดนึง

    except Exception as e:
        print(f"\n❌ Error: {e}")
    except KeyboardInterrupt:
        print("\n👋 ปิดโปรแกรม")

if __name__ == "__main__":
    start_reading()