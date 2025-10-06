# emotion_tutor/app/utils/hardware_check.py
import torch
import psutil
import platform

def check_hardware():
    print("=== Hardware Check ===")
    # CPU Info
    print(f"CPU: {platform.processor()}")
    print(f"CPU Cores: {psutil.cpu_count(logical=True)} (Logical), {psutil.cpu_count(logical=False)} (Physical)")
    
    # Memory Info
    memory = psutil.virtual_memory()
    print(f"Total Memory: {memory.total / (1024**3):.2f} GB")
    print(f"Available Memory: {memory.available / (1024**3):.2f} GB")
    
    # GPU Info
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
        print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / (1024**3):.2f} GB")
    else:
        print("GPU: Not available (CPU-only mode)")
    
    print("====================")

if __name__ == "__main__":
    check_hardware()