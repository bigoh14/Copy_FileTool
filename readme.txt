PDF Copy Automation Script
============================

This tool automatically copies PDF files from a flat source folder to their correct destination folders based on state code and LOB (line of business) extracted from the file name.

📁 Requirements:
- PDF filenames should be like: LIFE_SomeForm79.pdf
  - "LIFE" is the LOB → goes into LIFE folder
  - "79" is the state code → maps to CA using `state_codes.csv`

📂 Folder Structure:
- Source: \LANServer\pdf_source\*.pdf
- Destination: D:\GitRepo\<STATE>\1.0\<LOB>\

📄 Files Included:
- copy_pdf_forms.py → The script to run
- state_codes.csv → Maps numeric codes to state folder names
- readme.txt → This help file

▶️ How to Use:
1. Place your PDF files in the source folder.
2. Update `state_codes.csv` with your actual codes and states.
3. Run the script: `python copy_pdf_forms.py`

Made with ❤️ to save your time.
