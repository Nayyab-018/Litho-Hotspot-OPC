# 🔬 Litho-Hotspot-OPC

[![Python](https://shields.io)](https://python.org)
[![C++](https://shields.io)](https://isocpp.org)
[![ONNX](https://shields.io)](https://onnxruntime.ai)
[![License: MIT](https://shields.io)](https://opensource.org)

An end-to-end Computational Lithography pipeline for **Lithography Hotspot Detection** and **Optical Proximity Correction (OPC)**, combining deep learning inference (`ONNX`), C++ Design Rule Checking (`DRC`), and an interactive web application.

---

## 📌 Overview

As semiconductor nodes shrink, optical diffraction causes severe pattern distortions (hotspots) during photolithography. **Litho-Hotspot-OPC** addresses this by:
1. Detecting layout hotspots using a trained neural network (`lithonet_fp32.onnx`).
2. Applying Optical Proximity Correction (OPC) to pre-compensate mask geometries.
3. Validating post-OPC layouts against geometric constraints using a fast C++ Design Rule Checker (`drc_checker.cpp`).

---

## 🏗️ System Architecture & Repository Structure

| Component / File | Tech Stack | Role & Description |
| :--- | :--- | :--- |
| **`Litho_Hotspot_OPC.ipynb`** | Python, Jupyter | End-to-end training, OPC optimization loop, and evaluation notebook. |
| **`lithonet_fp32.onnx`** | ONNX (FP32) | Exported deep learning model for fast hotspot prediction / aerial image simulation. |
| **`drc_checker.cpp`** | C++ | High-speed Design Rule Checking (DRC) engine to verify minimum spacing and width rules. |
| **`app.py`** | Python ([Streamlit / Gradio]) | Interactive web dashboard for uploading layouts and visualizing OPC corrections. |
| **`sample_layouts.npz`** | NumPy | Pre-packaged benchmark IC layout clips for testing and inference. |
| **`litho_opc_results.png`** | Visual Asset | Qualitative comparison of Target Layout, Pre-OPC Wafer Image, and Post-OPC Corrected Mask. |
| **`requirements.txt`** | Pip | Python environment dependencies. |

---

## 📊 Benchmark Results

*(Update the values below with your exact experimental metrics)*

| Metric | Pre-OPC (Baseline) | Post-OPC (`LithoNet`) | Improvement |
| :--- | :---: | :---: | :---: |
| **Hotspot Detection Accuracy / F1** | `[XX.X%]` | **`[XX.X%]`** | `+[X.X%]` |
| **Edge Placement Error (EPE)** | `[XX.X nm]` | **`[XX.X nm]`** | `-[XX.X%]` |
| **PV-Band (Process Variation)** | `[XXXX nm²]` | **`[XXXX nm²]`** | `-[XX.X%]` |
| **DRC Violations** | `[XX]` | **`[0]`** | `-100%` |
| **Inference Latency (`ONNX` FP32)** | — | **`[X.XX ms / clip]`** | — |

### Visual Results
![Litho OPC Results](litho_opc_results.png)

---

## 🚀 Quickstart

### 1. Clone the Repository
```bash
git clone https://github.com
cd Litho-Hotspot-OPC
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Compile the C++ DRC Checker
```bash
g++ -O3 drc_checker.cpp -o drc_checker
```

### 4. Run the Interactive App
```bash
# If using Streamlit:
streamlit run app.py

# If using Gradio / Flask:
python app.py
```

---

## 🧪 Running the Notebook
To inspect model training, load `sample_layouts.npz`, or regenerate `litho_opc_results.png`:
```bash
jupyter notebook Litho_Hotspot_OPC.ipynb
```

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to open a pull request or submit an issue.
