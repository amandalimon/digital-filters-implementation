# Digital Filters Implementation

This project demonstrates the **design, implementation, and evaluation of digital filters** (low-pass, high-pass, and band-pass) using **Python**.  
It was developed as part of an academic activity on **Digital Signal Processing (DSP)** to analyze how filters affect noisy signals and their frequency components.



## 🧠 Concepts Applied

- Digital filter design (FIR and IIR)  
- Frequency response analysis  
- Noise filtering in signals  
- Visualization and comparison of filtered signals  


## ⚙️ Requirements

Make sure you have **Python 3.x** installed.  
Install the required libraries with:

```bash
pip install numpy scipy matplotlib
```

## 🚀 How to Run

Clone the repository and execute the script:

```
git clone https://github.com/<your-username>/digital-filters-implementation.git
cd digital-filters-implementation
python filtros_digitales.py
```


## 📊 Description

The script generates a **composite signal** consisting of multiple sine waves (50 Hz, 150 Hz, 300 Hz) mixed with white noise.  
Then, it designs and applies the following filters:

- **Low-pass filter:** allows frequencies below 100 Hz  
- **High-pass filter:** allows frequencies above 200 Hz  
- **Band-pass filter:** allows frequencies between 100 Hz and 200 Hz  

Each filter is implemented using:
- **IIR Butterworth filter**  
- **FIR filter** with Hamming window  

The script also plots:
- The original noisy signal  
- The filtered signals  
- The frequency response of each filter  


## 📈 Expected Results

After running the program, you will see:

1. The noisy input signal in the time domain.  
2. Filtered signals for each configuration (low-pass, high-pass, band-pass).  
3. Frequency response plots showing how each filter attenuates or passes certain frequencies.


## 🧩 Example Interpretation

- **Low-pass filter:** Keeps the 50 Hz component and removes higher frequencies.  
- **High-pass filter:** Keeps the 300 Hz component and removes lower frequencies.  
- **Band-pass filter:** Keeps only the 150 Hz component.
