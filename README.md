# 🧪 Automated Chemical Kinetics Analyzer

A robust Python engineering tool designed to automatically determine the reaction order (Zero, First, Second, or Third) from high-density, real-world chemical sensor data.

## 📊 Overview
Determining the correct reaction order and rate constant ($k$) is fundamental to chemical reactor design. This script automates the **Method of Integration**, mathematically transforming raw `Time vs. Concentration` data into four linearized forms:

* **Zero Order:** [A] vs. Time
* **First Order:** ln[A] vs. Time
* **Second Order:** 1 / [A] vs. Time
* **Third Order:** 1 / [A]² vs. Time

It calculates the linear regression for each, programmatically identifies the strongest correlation (highest R-squared), and extracts the precise rate constant.

## ✨ Key Features
* **Industrial Data Handling:** Built to process large `.xlsx` datasets (10,000+ rows) typical of continuous chemical plant sensors.
* **Automated Noise Filtering:** Implements data truncation to filter out statistical "sensor bottom-out" noise as reactions reach completion, preventing mathematical anomalies (infinity spikes).
* **High-Fidelity Visualization:** Utilizes `matplotlib` alpha-blending and custom marker sizing to plot high-density data without visual saturation.
* **Algorithmic Verdict:** Employs programmatic "King of the Hill" logic to evaluate statistical fits and output a definitive verdict to the console.

## 🛠️ Technical Stack
* **Python 3.x**
* **Pandas & Openpyxl:** For reading and processing continuous Excel sensor logs.
* **NumPy:** For high-performance, vectorized mathematical transformations.
* **SciPy (`linregress`):** For extracting precise slopes, intercepts, and R-squared values.
* **Matplotlib:** For generating multi-axis comparative diagnostic plots.

## 📈 Diagnostic Output
The analyzer generates a clean 2x2 diagnostic grid alongside a terminal report detailing the winning R-squared fit and its corresponding Rate Constant ($k$).

![Cleaned Kinetics Plots](Cleaned.png)

