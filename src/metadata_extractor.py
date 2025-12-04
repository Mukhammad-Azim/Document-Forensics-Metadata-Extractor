import os
import pandas as pd
from PyPDF2 import PdfReader
from docx import Document
from openpyxl import load_workbook

# ------------------------
# Helper functions
# ------------------------

def extract_pdf_metadata(file_path):
    try:
        reader = PdfReader(file_path)
        info = reader.metadata
        metadata = {
            "file_name": os.path.basename(file_path),
            "file_type": "PDF",
            "author": info.author if info.author else "",
            "creator": info.creator if info.creator else "",
            "producer": info.producer if info.producer else "",
            "title": info.title if info.title else "",
            "num_pages": len(reader.pages)
        }
        return metadata
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
        return None

def extract_docx_metadata(file_path):
    try:
        doc = Document(file_path)
        core_props = doc.core_properties
        metadata = {
            "file_name": os.path.basename(file_path),
            "file_type": "DOCX",
            "author": core_props.author if core_props.author else "",
            "creator": core_props.last_modified_by if core_props.last_modified_by else "",
            "title": core_props.title if core_props.title else "",
            "num_pages": len(doc.paragraphs)  # Approximate measure
        }
        return metadata
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
        return None

def extract_xlsx_metadata(file_path):
    try:
        wb = load_workbook(file_path, data_only=True)
        props = wb.properties
        metadata = {
            "file_name": os.path.basename(file_path),
            "file_type": "XLSX",
            "author": props.creator if props.creator else "",
            "creator": props.lastModifiedBy if props.lastModifiedBy else "",
            "title": props.title if props.title else "",
            "num_pages": len(wb.sheetnames)  # Number of sheets
        }
        return metadata
    except Exception as e:
        print(f"Error reading XLSX {file_path}: {e}")
        return None

# ------------------------
# Main extraction function
# ------------------------

def extract_metadata_from_folder(folder_path):
    metadata_list = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            if file.lower().endswith(".pdf"):
                data = extract_pdf_metadata(file_path)
            elif file.lower().endswith(".docx"):
                data = extract_docx_metadata(file_path)
            elif file.lower().endswith(".xlsx"):
                data = extract_xlsx_metadata(file_path)
            else:
                continue

            if data:
                metadata_list.append(data)

    df = pd.DataFrame(metadata_list)

    # Simple anomaly detection: highlight files with missing author or title
    df["missing_author"] = df["author"].apply(lambda x: True if not x else False)
    df["missing_title"] = df["title"].apply(lambda x: True if not x else False)

    return df

# ------------------------
# Run the script
# ------------------------

if __name__ == "__main__":
    input_folder = "../data"
    output_file = "../output/metadata_report.csv"

    df_metadata = extract_metadata_from_folder(input_folder)
    df_metadata.to_csv(output_file, index=False)

    print(f"Metadata extraction complete. Report saved to {output_file}")
    print(df_metadata.head())
