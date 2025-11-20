import kagglehub
import shutil
import os

datasets = [
    "mrmorj/hate-speech-and-offensive-language-dataset",
    "saurabhshahane/cyberbullying-dataset",
    "syedabbasraza/suspicious-communication-on-social-platforms",
    "sayankr007/multi-lingual-cyberbully-detection-15-languages"
]

output_folder = "data_raw"
os.makedirs(output_folder, exist_ok=True)

for dataset in datasets:
    print(f"🔽 Downloading: {dataset}")
    path = kagglehub.dataset_download(dataset)
    print("Downloaded to:", path)

    # Move contents
    for item in os.listdir(path):
        src = os.path.join(path, item)
        dest = os.path.join(output_folder, item)

        if os.path.isfile(src):
            shutil.copy(src, dest)
        else:
            # Copy folder contents (recursive)
            dest_folder = os.path.join(output_folder, item)
            os.makedirs(dest_folder, exist_ok=True)
            
            for root, dirs, files in os.walk(src):
                for file in files:
                    src_file = os.path.join(root, file)
                    dest_file = os.path.join(dest_folder, file)
                    shutil.copy(src_file, dest_file)

print("\n✔ All datasets saved to /data_raw/")
