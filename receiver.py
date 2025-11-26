import serial

PORT = "COM3"
BAUD = 115200
LOG_FILE = "attendance_log_pc.txt"

try:
    ser = serial.Serial(PORT, BAUD, timeout=1)
    print(f"✅ Port {PORT} berhasil dibuka!")
    print("Menunggu data...")

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        while True:
            data = ser.readline().decode(errors="ignore").strip()
            if data:
                print(f"📨 Diterima: {data}")
                f.write(data + "\n")
                f.flush() 
except serial.SerialException as e:
    print(f"❌ ERROR: {e}")
except KeyboardInterrupt:
    print("\n🛑 Program dihentikan")