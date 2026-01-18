# IA_PROJECT - Local CPU Chatbot

This project implements a lightweight, local chatbot using the TinyLlama model, optimized for running on CPU hardware. It provides a simple interface to interact with a Large Language Model (LLM) without requiring a GPU or internet connection for inference (after initial model download).

## 🚀 Overview

- **Model**: [TinyLlama/TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0)
- **Framework**: Hugging Face Transformers & PyTorch
- **Environment**: Python 3.9 (Conda)
- **Optimization**: Configured for CPU usage (`float32`, `device="cpu"`)

## 📂 Project Structure

- **`chatbot.ipynb`**: The main Jupyter Notebook. Contains the chatbot implementation, model loading pipeline, and an interactive chat loop.
- **`verify_env.py`**: A diagnostic script to verify that PyTorch and Transformers are installed correctly and that the model can be loaded and run.
- **`environment.yml`**: The Conda environment specification file listing all dependencies.

## 🛠️ Prerequisites

- Linux OS
- [Conda](https://docs.conda.io/en/latest/) (Anaconda or Miniconda)

## 📦 Installation

1.  **Clone or navigate to the project directory:**
    ```bash
    cd /home/usuario/Documentos/Ale/IA_PROJECT
    ```

2.  **Create the Conda environment:**
    ```bash
    conda env create -f environment.yml
    ```

3.  **Activate the environment:**
    ```bash
    conda activate ia-project
    ```

4.  **Install the kernel for Jupyter (optional but recommended):**
    ```bash
    python -m ipykernel install --user --name=ia-project
    ```

## ⚡ Usage

### 1. Verify Installation
Before running the full notebook, you can run the verification script to ensure everything is set up correctly:

```bash
python verify_env.py
```
*Success Output:* You should see "VERIFICATION SUCCESSFUL" along with a test generation output.

### 2. Run the Chatbot
1.  Launch Jupyter Notebook or Lab:
    ```bash
    jupyter notebook
    ```
2.  Open `chatbot.ipynb`.
3.  Ensure the kernel is set to `ia-project` (or the environment you created).
4.  Run all cells.
5.  Scroll to the bottom to interact with the chatbot in the input field!
    - Type `quit` or `exit` to stop the session.

## 🧠 Model Details

The project uses **TinyLlama-1.1B**, a compact model with 1.1 billion parameters.
- **Advantages**: Fast on CPU, low memory footprint (~2-3GB RAM), decent reasoning capabilities for its size.
- **System Prompt**: Configured to act as a "friendly chatbot who creates python code for users".

## 📝 Notes

- The first time you run the code, it will download the model weights from Hugging Face. This requires an internet connection. Subsequent runs will use the cached model.
- If you have a GPU available, the code automatically checks for CUDA but defaults to CPU settings based on the current configuration for stability.
