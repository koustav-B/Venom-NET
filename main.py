import kagglehub

# Download latest version
path = kagglehub.dataset_download("jacopoferretti/emergency-triage-venomous-bites-dataset")

print("Path to dataset files:", path)