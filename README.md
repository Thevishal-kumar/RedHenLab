# Red Hen Lab GSoC 2026: Multimodal Audio Pipeline

**Author:** [Your Name]  
**University:** Birla Institute of Technology Mesra, Patna

## 📖 Project Overview
This repository contains a **Singularity Container Definition** and a **Python Processing Pipeline** designed to automate the ingestion of news video data for Red Hen Lab.

The goal is to solve the "dependency hell" often faced on HPC clusters by providing a pre-packaged environment that includes **OpenAI Whisper**, **FFmpeg**, and **Python 3.9**.

## 📂 Repository Structure
* **`whisper.def`**: The Singularity recipe to build the container image.
* **`pipeline.py`**: The automation script that handles file I/O, error logging, and transcription.

## 🚀 How to Build (HPC Instructions)
To build this container on the Case Western HPC cluster:

```bash
# Build the container image
sudo singularity build whisper.sif whisper.def