import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, cheby1, firwin, lfilter, freqz

# ------------------------------------------------------------
# 1. Definición de la señal de entrada
# ------------------------------------------------------------

fs = 1000  # Frecuencia de muestreo (Hz)
t = np.linspace(0, 1, fs, endpoint=False)  # 1 segundo

# Señal compuesta de 3 frecuencias (50 Hz, 150 Hz, 300 Hz)
signal = (np.sin(2 * np.pi * 50 * t) +
          np.sin(2 * np.pi * 150 * t) +
          np.sin(2 * np.pi * 300 * t))

# Agregar ruido blanco
noise = np.random.normal(0, 0.5, len(t))
signal_noisy = signal + noise

# Graficar señal original con ruido
plt.figure(figsize=(10, 4))
plt.plot(t, signal_noisy, label="Señal con ruido")
plt.title("Señal de entrada (ruido + señales de 50, 150 y 300 Hz)")
plt.xlabel("Tiempo [s]")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()
plt.show()

# ------------------------------------------------------------
# 2. Diseño de filtros digitales (FIR e IIR)
# ------------------------------------------------------------

# Frecuencias de corte normalizadas (f / (fs/2))
lowcut = 100 / (fs / 2)   # Pasa bajos: hasta 100 Hz
highcut = 200 / (fs / 2)  # Pasa altos: desde 200 Hz
band = [100 / (fs / 2), 200 / (fs / 2)]  # Pasa banda entre 100 y 200 Hz

# --- Filtros IIR (Butterworth) ---
b_low, a_low = butter(4, lowcut, btype='low')
b_high, a_high = butter(4, highcut, btype='high')
b_band, a_band = butter(4, band, btype='band')

# --- Filtros FIR (ventana Hamming) ---
numtaps = 101
fir_low = firwin(numtaps, lowcut, window='hamming')
fir_high = firwin(numtaps, highcut, window='hamming', pass_zero=False)
fir_band = firwin(numtaps, band, window='hamming', pass_zero=False)

# ------------------------------------------------------------
# 3. Aplicación de filtros
# ------------------------------------------------------------

# Filtrado IIR
y_low_iir = lfilter(b_low, a_low, signal_noisy)
y_high_iir = lfilter(b_high, a_high, signal_noisy)
y_band_iir = lfilter(b_band, a_band, signal_noisy)

# Filtrado FIR
y_low_fir = lfilter(fir_low, 1.0, signal_noisy)
y_high_fir = lfilter(fir_high, 1.0, signal_noisy)
y_band_fir = lfilter(fir_band, 1.0, signal_noisy)

# ------------------------------------------------------------
# 4. Visualización de resultados
# ------------------------------------------------------------

def plot_signals(t, original, filtered, title):
    plt.figure(figsize=(10, 4))
    plt.plot(t, original, label="Original con ruido", alpha=0.5)
    plt.plot(t, filtered, label="Filtrada", linewidth=2)
    plt.title(title)
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Amplitud")
    plt.legend()
    plt.grid()
    plt.show()

plot_signals(t, signal_noisy, y_low_iir, "Filtro IIR Pasa Bajos (Butterworth)")
plot_signals(t, signal_noisy, y_high_iir, "Filtro IIR Pasa Altos (Butterworth)")
plot_signals(t, signal_noisy, y_band_iir, "Filtro IIR Pasa Banda (Butterworth)")

plot_signals(t, signal_noisy, y_low_fir, "Filtro FIR Pasa Bajos (Ventana Hamming)")
plot_signals(t, signal_noisy, y_high_fir, "Filtro FIR Pasa Altos (Ventana Hamming)")
plot_signals(t, signal_noisy, y_band_fir, "Filtro FIR Pasa Banda (Ventana Hamming)")

# ------------------------------------------------------------
# 5. Respuesta en frecuencia de los filtros
# ------------------------------------------------------------

def plot_response(b, a=1, title="Respuesta en frecuencia"):
    w, h = freqz(b, a, worN=8000)
    plt.figure(figsize=(8, 4))
    plt.plot((fs * 0.5 / np.pi) * w, abs(h))
    plt.title(title)
    plt.xlabel('Frecuencia [Hz]')
    plt.ylabel('Ganancia')
    plt.grid()
    plt.show()

plot_response(b_low, a_low, "Respuesta en frecuencia - IIR pasa bajos")
plot_response(b_band, a_band, "Respuesta en frecuencia - IIR pasa banda")
plot_response(fir_low, 1, "Respuesta en frecuencia - FIR pasa bajos")
plot_response(fir_band, 1, "Respuesta en frecuencia - FIR pasa banda")

print("Análisis completo")
