from rtlsdr import RtlSdr
import numpy as np
# ตั้งค่าอุปกรณ์
sdr = RtlSdr()
sdr.sample_rate = 2.048e6  # ความถี่สุ่ม
sdr.center_freq = 433e6  # ความถี่เป้าหมาย (เช่น 433 MHz)
sdr.gain = 'auto'

print("กำลังดักจับสัญญาณ...")

def calculate_iq_magnitude(iq_data):
    # คำนวณค่า Magnitude จากข้อมูลเชิงซ้อน IQ
    return np.abs(iq_data)

# ตัวอย่างการใช้งาน
sample_iq = np.array([3.0 + 4.0j, 1.0 + 1.0j], dtype=np.complex64)
mag = calculate_iq_magnitude(sample_iq)
print("Magnitude:", mag)
try:
    while True:
        # อ่านข้อมูลดิบ IQ
        samples = sdr.read_samples_async(256*1024)
        # ที่นี่สามารถนำข้อมูลดิบไปประมวลผลต่อได้
except KeyboardInterrupt:
    print("หยุดการทำงาน")
finally:
