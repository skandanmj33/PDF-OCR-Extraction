## PDF OCR Extraction Project
This project uses Python to automate reading PDF documents, extracting Order IDs via OCR, and archiving files.

### 1. Installation Commands
Open your terminal and run this to install the necessary libraries:

PowerShell
                    pip install pytesseract pymupdf Pillow
### 2. The "Quick Start" Shortcut (One-Word Command)
To run the script by simply typing go, use the following command based on your terminal:

For Command Prompt (CMD):
DOS
                    doskey go=python process_queue.py
(Note: This lasts for the current session. To make it permanent, see Section 7 below.)

For PowerShell:
PowerShell
                        function go { python process_queue.py }
### 3. How to Run
Navigate to the folder:

PowerShell
cd "C:\Users\Lenovo\OneDrive\Desktop\python project"
Execute:

PowerShell
                            go
### 4. Automated Workflow
Step 1: Place PDFs in the /Input folder.

Step 2: Type go. The script pops up the PDF and begins scanning.

Step 3: extracted_result.txt opens in Notepad with your data.

Step 4: The PDF is automatically moved to the /Archive folder.

### 5. Troubleshooting
PermissionError: Close the PDF window manually before the OCR finishes.

File in Use: Ensure doc.close() is present in your script before the shutil.move command.

### 6. Permanent "go" Command (Recommended)
If you want the go command to work every time you open a new terminal without re-typing the doskey command:

Create a new file in your project folder named run.bat.

Paste this inside:

Code snippet
@echo off
python process_queue.py
pause
Now, you can just type run or double-click the run.bat file to start the process.