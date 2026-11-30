import numpy as np
import matplotlib.pyplot as plt
from scipy.signal.windows import triang

# ===== 1. Tạo hai nguồn tín hiệu =====
# Nguồn tam giác giữ nguyên l mẫu như Mã nguồn 5-1
x = np.arange(0, 4 * np.pi, 0.5)       # x = 0, 0.5, ..., 12.5
l = len(x)                             # l = 26
sig2 = 8 * triang(l)                   # tín hiệu tam giác l mẫu

# Nguồn sin có tốc độ gấp đôi: 2l mẫu trên cùng khoảng thời gian
x1 = 0.25 * np.arange(2 * l)           # x1 = 0, 0.25, ..., 12.75
sig1 = 8 * np.sin(x1)                  # tín hiệu sin 2l mẫu

print("So mau sig1 (sin)     :", len(sig1))
print("So mau sig2 (tam giac):", len(sig2))

plt.figure(figsize=(10, 7))
plt.subplot(2, 2, 1)
plt.plot(sig1)
plt.title("Sinusoidal Signal (2l samples)")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.subplot(2, 2, 2)
plt.plot(sig2)
plt.title("Triangular Signal (l samples)")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.subplot(2, 2, 3)
plt.stem(sig1)
plt.title("Sampled Sinusoidal Signal")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.subplot(2, 2, 4)
plt.stem(sig2)
plt.title("Sampled Triangular Signal")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.tight_layout()
plt.savefig("tdm21_1.png")

# ===== 2. Ghép kênh TDM tỷ lệ 2 : 1 =====
# Mỗi frame có 3 time slot: 2 mẫu sin + 1 mẫu tam giác -> ma trận sig có 3 hàng
sig = np.zeros((3, l))
for i in range(l):
    sig[0, i] = sig1[2 * i]            # slot 1: mẫu sin thứ 2i
    sig[1, i] = sig1[2 * i + 1]        # slot 2: mẫu sin thứ 2i+1
    sig[2, i] = sig2[i]                # slot 3: mẫu tam giác thứ i

# Đọc ma trận theo từng cột -> mỗi cột là 1 frame
tdmsig = np.reshape(sig, 3 * l, order="F")
print("So mau tin hieu TDM   :", len(tdmsig))
print("Frame dau tien        :", np.round(tdmsig[:3], 3))

# Vẽ tín hiệu TDM, tô màu theo nguồn để thấy rõ time slot
n = np.arange(3 * l)
is_sin = (n % 3) != 2
plt.figure(figsize=(12, 4))
plt.stem(n[is_sin], tdmsig[is_sin], linefmt="C0-", markerfmt="C0o", basefmt="k-", label="Sin (slot 1, 2)")
plt.stem(n[~is_sin], tdmsig[~is_sin], linefmt="C1-", markerfmt="C1s", basefmt="k-", label="Tam giac (slot 3)")
plt.legend()
plt.title("TDM Signal (2 : 1)")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.tight_layout()
plt.savefig("tdm21_2.png")

# ===== 3. Tách kênh theo đúng tỷ lệ 2 : 1 =====
demux = np.reshape(tdmsig, (3, l), order="F")   # xếp lại 3 hàng theo từng cột
sig3 = np.zeros(2 * l)
sig4 = np.zeros(l)
for i in range(l):
    sig3[2 * i] = demux[0, i]          # slot 1 -> mẫu sin chẵn
    sig3[2 * i + 1] = demux[1, i]      # slot 2 -> mẫu sin lẻ
    sig4[i] = demux[2, i]              # slot 3 -> mẫu tam giác

print("sig3 trung sig1:", np.array_equal(sig3, sig1))
print("sig4 trung sig2:", np.array_equal(sig4, sig2))

plt.figure(figsize=(10, 6))
plt.subplot(2, 1, 1)
plt.plot(sig3)
plt.title("Recovered Sinusoidal Signal")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.subplot(2, 1, 2)
plt.plot(sig4)
plt.title("Recovered Triangular Signal")
plt.ylabel("Amplitude--->")
plt.xlabel("Time--->")
plt.tight_layout()
plt.savefig("tdm21_3.png")
plt.show()
