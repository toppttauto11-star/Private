from rtlsdr import RtlSdr

# ตั้งค่าอุปกรณ์
sdr = RtlSdr()
sdr.sample_rate = 2.048e6  # ความถี่สุ่ม
sdr.center_freq = 433e6  # ความถี่เป้าหมาย (เช่น 433 MHz)
sdr.gain = 'auto'

print("กำลังดักจับสัญญาณ...")

try:
    while True:
        # อ่านข้อมูลดิบ IQ
        samples = sdr.read_samples_async(256*1024)
        # ที่นี่สามารถนำข้อมูลดิบไปประมวลผลต่อได้
except KeyboardInterrupt:
    print("หยุดการทำงาน")
finally:
