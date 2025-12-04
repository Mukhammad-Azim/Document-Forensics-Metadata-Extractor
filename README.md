# Document Forensics Metadata Extractor

A Python-based tool to extract metadata from PDF, Word (DOCX), and Excel (XLSX) documents and identify anomalies for digital forensic analysis. This project demonstrates automation in document forensics, metadata extraction, and basic anomaly detection, which are useful in investigative workflows and e-Discovery processes.

---

## Features

- Extract metadata from PDF, DOCX, and XLSX files:
  - Author, Creator, Title, Number of Pages/Sheets
- Identify anomalies:
  - Missing author or title fields
- Generate a consolidated CSV report for easy review
- Modular code, easily extendable for more advanced document forensic tasks

---

## Project Structure

```
Document-Forensics-Metadata-Extractor/
│
├── data/                   # Sample documents for testing
│   ├── sample1.pdf
│   ├── sample2.docx
│   └── sample3.xlsx
│
├── output/                 # Folder where extracted metadata reports are saved
│   └── metadata_report.csv
│
├── src/                    # Python scripts
│   └── metadata_extractor.py
│
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Mukhammad-Azim/Document-Forensics-Metadata-Extractor.git
cd Document-Forensics-Metadata-Extractor
```

2. Create a virtual environment (recommended) and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## Usage

1. Place documents you want to analyze in the `data/` folder.
2. Run the metadata extraction script:

```bash
cd src
python metadata_extractor.py
```

3. After running, check the `output/metadata_report.csv` file. It contains:

| file_name   | file_type | author  | creator | title | num_pages | missing_author | missing_title |
|------------|-----------|--------|--------|-------|-----------|----------------|---------------|

- `missing_author` and `missing_title` flags indicate potential anomalies for investigation.

---

## Example Output

```csv
file_name,file_type,author,creator,title,num_pages,missing_author,missing_title
sample1.pdf,PDF,John Doe,PyPDF,Annual Report,10,False,False
sample2.docx,,Jane Smith,Quarterly Review,15,True,False
sample3.xlsx,Spreadsheet,Alex Brown,Finance Team,,5,False,True
```
---

## Author

**Mukhammad Azim**  
GitHub: [https://github.com/Mukhammad-Azim](https://github.com/Mukhammad-Azim)  
Date: 2025-12-04

