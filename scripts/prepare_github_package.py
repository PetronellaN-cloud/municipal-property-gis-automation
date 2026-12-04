from pathlib import Path
import shutil

base = Path.home() / 'Project_001_Synthetic_Data'
ready = base / 'github_ready'
folders = ['municipal_boundaries', 'synthetic_properties', 'sample_outputs', 'screenshots', 'scripts', 'documentation']
for folder in folders:
    (ready / folder).mkdir(parents=True, exist_ok=True)
allowed = {'.shp', '.shx', '.dbf', '.prj', '.cpg'}
copied = 0
for source, destination in [('synthetic_properties', 'synthetic_properties'), ('test_outputs', 'sample_outputs')]:
    for file in (base / source).iterdir():
        if file.is_file() and file.suffix.lower() in allowed:
            shutil.copy2(file, ready / destination / file.name)
            copied += 1
            print('Copied:', file.name)
print('GITHUB PACKAGE PREPARATION COMPLETE')
print('Spatial files copied:', copied)
print('Output folder:', ready)
print('Original files unchanged.')
