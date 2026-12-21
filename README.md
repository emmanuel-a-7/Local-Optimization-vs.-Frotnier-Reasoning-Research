> **Update:** Testing on an RTX 50-series subset of listings has just concluded, with my best fine-tuned model reaching **6.69% median pricing error**. Due to a large expansion of the codebase, I am currently cleaning up the files and writing documentation—I expect to have this ready in **early January**.

### Coming in the Next Release
* Full QLoRA training script (bring your own data)
* Updated example dataset
* Model merging and inference scripts
* New data metrics
* *(Later)* Possibly posting the fine-tuned model weights (most likely the `n=250` model)

### Hardware Note
I suggest an AMD or NVIDIA GPU with at least **24GB of VRAM** for this project. It was developed on ROCm, so minor adaptation will be needed for use with CUDA.
