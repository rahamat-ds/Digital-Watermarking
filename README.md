# Digital Image Watermarking System using LWT–HD–SVD and Arnold scrambling

## 📌 Overview
This project presents a robust **digital image watermarking system** designed for copyright protection and authentication of digital images.  
The watermarking scheme combines **Lifting Wavelet Transform (LWT)**, **Hessenberg Decomposition (HD)**, and **Singular Value Decomposition (SVD)** to achieve high imperceptibility and robustness. It also uses Arnold map for keeping the watermark encrypted.

The proposed method is evaluated against various common image processing attacks to validate its effectiveness.

---

## 🧠 Methodology
The watermarking framework follows these key steps:

- **Lifting Wavelet Transform (LWT)** for multi-resolution image decomposition
- **Hessenberg Decomposition (HD)** to improve numerical stability
- **Singular Value Decomposition (SVD)** for robust watermark embedding
- **Arnold Transform** for watermark scrambling and enhanced security

---

## 🗂️ Project Structure

```text
digital-watermarking-project/
├── data/                         # Standard test images and watermark image
│   ├── baboon.tiff
│   ├── flight.tiff
│   ├── peppers.tiff
│   └── watermark.tiff
│
├── src/                          # Core watermarking implementation
│   ├── Embedding.py
│   ├── Extraction.py
│   ├── Attacks.py
│   ├── Evaluation.py
│   ├── HostImageProcessing.py
│   ├── WatermarkProcessing.py
│   └── Libraries.py
│
├── results/                       # Experimental outputs and analysis
│   ├── Extracted Watermark/
│   ├── Stego Image under attacks/
│   ├── alpha-k_influence.csv
│   ├── evaluation_matrix.csv
│   ├── PSNR_graph.png
│   ├── SSIM_graph.png
│   └── NCC_graph(*).png
│
├── docs/                           # Academic documentation
│   ├── Rahamat_MScDS_Thesis.pdf
│   └── rahamatprojectPPT.pptx
│
└── README.md
