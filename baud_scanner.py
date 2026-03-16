import serial
import time

# ชื่อพอร์ตที่ถูกต้องของคุณ
PORT = '/dev/cu.wchusbserial120'

# รายชื่อความเร็วที่เซนเซอร์มักใช้กัน
BAUD_RATES = [9600, 19200, 38400, 57600, 115200, 230400, 921600]

print(f"🕵️‍♂️ กำลังสแกนหา Baud Rate ที่ถูกต้องจาก {PORT}...\n")

for baud in BAUD_RATES:
    print(f"--- ทดสอบที่ความเร็ว: {baud} ---")
    try:
        ser = serial.Serial(PORT, baud, timeout=2)
        
        # เคลียร์ข้อมูลเก่าที่ค้างท่อก่อน
        ser.reset_input_buffer()
        time.sleep(0.5) 
        
        if ser.in_waiting > 0:
            # อ่านข้อมูลมาสัก 20 Bytes
            data = ser.read(20)
            hex_string = ' '.join([f'{b:02X}' for b in data])
            print(f"📥 ข้อมูลที่ได้: {hex_string}")
            
            # เช็กว่าเจอ Header '59 59' ไหม
            if '59 59' in hex_string:
                print(f"✅ เจอแล้ว!! ความเร็วที่ถูกต้องคือ: {baud} 🎉")
                print("ใช้ค่านี้ไปแก้ในไฟล์หลักได้เลยครับ!")
                break
            else:
                print("❌ ยังไม่ใช่ (ไม่เจอ 59 59)")
        else:
            print("⚠️ เงียบกริบ (ไม่มีข้อมูลส่งมา)")
            
        ser.close()
    except Exception as e:
        print(f"Error: {e}")
    
    print("-" * 30)
    time.sleep(1)

print("\n🏁 จบการสแกน")