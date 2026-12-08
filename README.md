# 🔬 Litho-Hotspot-OPC

[![Python 3.10+](https://shields.io)](https://python.org)
[![C++17](https://shields.io)](https://isocpp.org)
[![ONNX Runtime](https://shields.io)](https://onnxruntime.ai)
[![Streamlit](https://shields.io)](https://streamlit.io)
[![License: MIT](https://shields.io)](https://opensource.org)

**Physics-Informed Lithography Hotspot Detection & Neural Optical Proximity Correction (OPC) with C++17 Spatial Design Rule Checking**

Part of an end-to-end **Semiconductor Hardware–Software Co-Design** research suite alongside [Edge-WaferNet](https://github.com/Nayyab-018/Edge-WaferNet), [WaferNet-RTL](https://github.com/Nayyab-018/WaferNet-RTL), and [Nano-CIM](https://github.com/Nayyab-018/Nano-CIM).

---

## 📌 Overview

At advanced semiconductor nodes (3nm / 2nm EUV & 193i), optical diffraction causes dense integrated circuit (IC) metal lines to pinch or bridge during photolithography. **Litho-Hotspot-OPC** couples Fourier optics physics with a lightweight dual-task depthwise-separable CNN (`LithoNet`) and a zero-dependency C++17 geometric verifier:

1. **Fourier Diffraction & Photoresist Simulation:** Models pupil low-pass filtering ($I(x,y) = |\mathcal{F}^{-1}\{\mathcal{F}\{M\}\cdot H\}|^2$) and nonlinear resist development to expose pinching and bridging defects on $64 \times 64$ GDSII clips.
2. **Dual-Task `LithoNet` (55.98 KB FP32 ONNX):** Simultaneously predicts lithography hotspot probability and synthesizes sub-resolution mask corrections ($\Delta M$) trained end-to-end through the differentiable optical simulator.
3. **Zero-Dependency C++17 Spatial DRC (`drc_checker.cpp`):** Verifies minimum metal width and spacing design rules before and after AI-OPC in microseconds.
4. **Interactive Fab Dashboard (`app.py`):** Streamlit simulator for inspecting IC layout clips, aerial prints, and post-OPC pattern fidelity.

---

## 🏗️ Repository Structure

* **`Litho_Hotspot_OPC.ipynb`** — Complete Google Colab notebook for physics dataset generation, `LithoNet` training, and ONNX benchmarking.
* **`lithonet_fp32.onnx`** — Exported FP32 ONNX model (`55.98 KB`) for sub-millisecond CPU inference.
* **`drc_checker.cpp`** — Standalone C++17 spatial Design Rule Checking (DRC) engine (`g++ -O3 -std=c++17`).
* **`app.py`** — Interactive Streamlit web application for real-time layout inspection and AI-OPC visualization.
* **`sample_layouts.npz`** — Packaged $64 \times 64$ IC layout clips (hotspot and clean test cases) for offline/cloud inference.
* **`litho_opc_results.png`** — Four-panel comparison of Target GDSII Mask, Uncorrected Wafer Print, `LithoNet` AI-OPC Mask, and Restored Wafer Print.
* **`requirements.txt`** — Python dependencies (`streamlit`, `numpy`, `onnxruntime`, `matplotlib`).

---

## 📊 Key Specifications & Benchmark Results

* **ONNX Model Footprint:** `55.98 KB` (FP32)
* **CPU Inference Latency:** `0.6955 ms / clip` (averaged over 1,000 runs via ONNX Runtime)
* **Input Resolution:** $2 \times 64 \times 64$ (Binary GDSII Mask + Simulated Aerial Intensity Map)
* **C++17 DRC Verification:** Eliminates minimum-width pinching violations after neural OPC bias correction

### Qualitative Results
![Litho-Hotspot-OPC Results](litho_opc_results.png)

---

## 🚀 Quickstart

### 1. Clone the Repository
```bash
git clone https://github.com
cd Litho-Hotspot-OPC
```

### 2. Install Python Dependencies & Launch Streamlit App
```bash
pip install -r requirements.txt
streamlit run app.py
```

### 3. Compile & Run the C++17 Spatial DRC Engine
```bash
g++ -O3 -std=c++17 drc_checker.cpp -o drc_checker
./drc_checker
```

---

## 👤 Author

**Nayyab Faisal** — Independent AI & Semiconductor Hardware–Software Co-Design Researcher  
GitHub: [@Nayyab-018](https://github.com/Nayyab-018) | Streamlit Portfolio: [share.streamlit.io/user/nayyab-018](https://share.streamlit.io/user/nayyab-018)
