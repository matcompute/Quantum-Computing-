import os

folders_and_files = {
    "bb84": ["__init__.py", "core.py", "noise_models.py", "eavesdrop.py", "metrics.py"],
    "notebooks": ["analysis.ipynb"],
    "results/plots": [],
}

root_files = ["main.py", "requirements.txt", "README.md"]

# Create folders and files
for folder, files in folders_and_files.items():
    os.makedirs(folder, exist_ok=True)
    for file in files:
        file_path = os.path.join(folder, file)
        with open(file_path, "w") as f:
            if file == "analysis.ipynb":
                f.write('{}')  # Empty notebook
            elif file.endswith(".py"):
                f.write(f"# {file}\n")

# Create root files
for file in root_files:
    with open(file, "w") as f:
        if file == "requirements.txt":
            f.write("qiskit\nnumpy\nmatplotlib\njupyterlab\n")
        elif file == "README.md":
            f.write("# BB84 Quantum Key Distribution Project\n")
        else:
            f.write(f"# {file}\n")

print("✅ Subfolders and base files created successfully.")
