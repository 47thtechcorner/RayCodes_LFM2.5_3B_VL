<div align="center">
  <a href="https://youtu.be/KPcbE0gSleY">
    <img src="https://img.youtube.com/vi/KPcbE0gSleY/0.jpg" alt="Liquid AI's New 3B Vision Model Is Actually Insane! (LFM2.5-VL-3B Local Setup)">
  </a>
  <h3>📺 <a href="https://youtu.be/KPcbE0gSleY">Watch the full tutorial on YouTube</a></h3>
</div>

# Liquid AI's New 3B Vision Model Is Actually Insane! (LFM2.5-VL-3B Local Setup)

An ultra-fast edge vision and document analyst tool specifically tuned to `LFM2.5-VL-3B-Q4_0.gguf` model weights and local **Ollama** runtime. It processes document PDF pages and screenshots, downscales high-res inputs to 512x512 patches to prevent mobile GGUF prompt processing delays, and extracts structured multi-column tables, curved text signboards, and paper paragraphs into `analysis_result.json`.

---

## 🔄 3-Step Workflow

| Step 1: Input | Step 2: AI Action | Step 3: Result |
| :--- | :--- | :--- |
| 📷 Feed real document PDF page or screenshot | ⚡ Auto-scale resolution & run `lfm2.5-vl-3b:latest` in Ollama | 📊 Export structured `analysis_result.json` with tables & text groundings |

---

## ⚡ Tech Stack

- **Python 3.10+**: Core script execution and image I/O
- **Ollama**: Local GGUF multimodal inference runtime engine (`lfm2.5-vl-3b:latest`)
- **LFM2.5-VL-3B-Q4_0.gguf**: 4-bit edge quantized vision-language model weights (1.52 GB)
- **Pillow (PIL) & OpenCV**: 512x512 resolution pre-scaling and tensor inspection
- **JSON**: Machine-readable structured output serialization (`analysis_result.json`)

---

## 📁 File Structure

```text
.
├── download_and_register_model.py # Downloads GGUF weights & automatically registers model tag in Ollama
├── main.py                        # Document screenshot analyst and Ollama vision execution script
├── sample_input.png               # Real open-source document & vision benchmark page image
├── analysis_result.json           # Machine-readable structured output JSON database
└── README.md                      # Project setup, installation guide, and usage instructions
```

---

## 🛠️ Installation & Setup Guide

### 1. Install Python Dependencies

```powershell
pip install pillow requests ollama opencv-python
```

### 2. Download Model Weights & Register in Ollama

Run the automated script to fetch `LFM2.5-VL-3B-Q4_0.gguf` and `mmproj-LFM2.5-VL-3B-F16.gguf` into `models/`, create the `Modelfile`, and register the model tag `lfm2.5-vl-3b:latest` directly into your local Ollama engine:

```powershell
python download_and_register_model.py
```

---

## 🚀 How to Run

Execute the main document analyst script in your terminal:

```powershell
python main.py
```

The script will automatically optimize the input screenshot resolution, connect to local Ollama (`lfm2.5-vl-3b:latest`), extract multi-column tables and curved signboards, and export structured results to `analysis_result.json`.

---

## 🎯 5 Key Use Cases

1. 📄 **Academic & Technical Table Extraction**: Parse complex multi-column research paper tables into clean structured JSON arrays.
2. 🏷️ **Curved & Angular Text Grounding**: Transcribe text on storefront signboards and circular heritage plaques with normalized bounding boxes.
3. 📱 **Mobile UI Element & Form Parsing**: Extract form labels, key-value pairs, and status flags without CoT delays.
4. ⚡ **Low-Latency Edge Deployment**: Run direct non-reasoning vision extraction on edge hardware under 3.3 GB VRAM.
5. 🔍 **Resolution Pre-Scaling Audit**: Benchmark prompt processing latency reduction by pre-scaling camera photos to 512x512 patches.

---

## 🔮 5 Future Planned Features

1. 📑 **Multi-Page PDF Batch Processor**: Process multi-page PDF documents in parallel chunks.
2. 🏷️ **Visual Bounding Box Overlay Drawer**: Render color-coded bounding box rectangles directly on output images.
3. 🌐 **WebGPU Browser Engine Integration**: Run inference completely inside modern web browsers with zero backend setup.
4. 📦 **ARM NEON Kernel Optimizations**: Further accelerate GGUF prompt processing on mobile CPUs.
5. 🔊 **Voice Feedback Synthesis**: Convert extracted table data and paper findings into spoken audio responses.

---

## 🏷️ Keywords & SEO Tags

`LFM2.5-VL-3B` `Liquid AI` `Vision Model` `Edge AI` `Ollama` `GGUF` `SigLIP2` `Document Analysis` `Local AI` `Multimodal VLM` `ScreenSpot-v2` `RefCOCO`
