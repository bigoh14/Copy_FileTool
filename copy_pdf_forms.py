import os
import shutil
import csv
import re

# === CONFIGURATION ===
source_folder = r'\\LANServer\pdf_source'   # Replace with your LAN path
dest_root = r'D:\GitRepo'                     # Your local repo destination
state_code_file = 'state_codes.csv'            # Mapping file

# === LOAD STATE CODE TO STATE FOLDER MAPPING ===
def load_state_code_map(csv_path):
    state_map = {}
    with open(csv_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            code = row['Code'].strip()
            state = row['State'].strip().upper()
            if code and state:
                state_map[code] = state
    return state_map

state_code_map = load_state_code_map(state_code_file)

# === GET PDF FILES IN SOURCE FOLDER ===
pdf_files = [f for f in os.listdir(source_folder) if f.lower().endswith('.pdf')]

# === COPY EACH PDF TO DESTINATION BASED ON FILENAME ===
for file in pdf_files:
    file_path = os.path.join(source_folder, file)

    # Extract state code from filename (ends with digits before .pdf)
    match = re.search(r'(\d+)\.pdf$', file, re.IGNORECASE)
    if not match:
        print(f"⚠️ Skipping file (no state code found): {file}")
        continue

    state_code = match.group(1)
    state = state_code_map.get(state_code)

    if not state:
        print(f"❌ Unknown state code '{state_code}' for file: {file}")
        continue

    # Extract LOB from filename — assumes format: <LOB>_<whatever>NN.pdf
    lob_match = re.match(r'([A-Z]+)_', file, re.IGNORECASE)
    if not lob_match:
        print(f"⚠️ Skipping file (LOB not found): {file}")
        continue

    lob_folder = lob_match.group(1).upper()

    # Final destination folder
    dest_folder = os.path.join(dest_root, state, '1.0', lob_folder)
    os.makedirs(dest_folder, exist_ok=True)

    dest_file_path = os.path.join(dest_folder, file)
    try:
        shutil.copy(file_path, dest_file_path)
        print(f"✅ Copied: {file} → {state}/1.0/{lob_folder}")
    except Exception as e:
        print(f"❌ Error copying {file}: {e}")

print("🎉 PDF copy process completed.")
