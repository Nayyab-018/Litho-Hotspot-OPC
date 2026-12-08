import streamlit as st
import numpy as np
import onnxruntime as ort
import matplotlib.pyplot as plt

st.set_page_config(page_title="Litho-Hotspot-OPC", layout="wide")
st.title("🔬 Physics-Informed Lithography Hotspot & AI-OPC Simulator")
st.caption("55.98 KB FP32 ONNX CNN | 0.6955 ms CPU Inference | Fourier Optical Diffraction + Neural OPC")

@st.cache_resource
def load_model():
    return ort.InferenceSession("lithonet_fp32.onnx", providers=["CPUExecutionProvider"])

def simulate_optical_print(mask_2d, cutoff=0.28, thresh=0.42, slope=25.0):
    fft_m = np.fft.fftshift(np.fft.fft2(mask_2d))
    f = np.linspace(-0.5, 0.5, 64)
    FX, FY = np.meshgrid(f, f)
    pupil = (np.sqrt(FX**2 + FY**2) <= cutoff).astype(np.float32)
    aerial = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_m * pupil)))**2
    aerial /= (aerial.max() + 1e-6)
    resist = 1.0 / (1.0 + np.exp(-slope * (aerial - thresh)))
    return aerial, (resist > 0.5).astype(np.float32)

sess = load_model()
data = np.load("sample_layouts.npz")
clip_id = st.sidebar.slider("Select IC Layout Clip (0–4: Hotspot, 5–9: Clean)", 0, 9, 0)

inp = data["inputs"][clip_id:clip_id+1].astype(np.float32)
logits, opc_mask = sess.run(None, {"layout_and_aerial": inp})
prob = np.exp(logits[0, 1]) / np.sum(np.exp(logits[0]))

_, raw_print = simulate_optical_print(inp[0, 0])
_, opc_print = simulate_optical_print(opc_mask[0, 0])

c1, c2, c3, c4 = st.columns(4)
c1.metric("Hotspot Probability", f"{prob:.1%}")
c2.metric("Raw Wafer EPE Pixels", int(np.abs(inp[0, 0] - raw_print).sum()))
c3.metric("Post-OPC EPE Pixels", int(np.abs(inp[0, 0] - opc_print).sum()))
c4.metric("ONNX Footprint", "55.98 KB")

fig, axes = plt.subplots(1, 4, figsize=(15, 3.8))
for ax, title, img in zip(
    axes,
    ["Target GDSII Mask", "Uncorrected Wafer Print", "LithoNet AI-OPC Mask", "Corrected Wafer Print"],
    [inp[0, 0], raw_print, opc_mask[0, 0], opc_print]
):
    ax.imshow(img, cmap="inferno")
    ax.set_title(title, fontsize=10)
    ax.axis("off")
st.pyplot(fig)
