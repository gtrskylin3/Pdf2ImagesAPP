import os
import fitz  # PyMuPDF
from pathlib import Path


def convert_pdf_to_jpg(pdf_file: bytes, pdf_name: str, save_dir: Path | str):
    """
    Convert a PDF file to JPG images, one JPG per page, saved in a folder named after the PDF.
    
    Args:
        pdf_path (str): Path to the PDF file
    
    Returns:
        list: List of paths to the created JPG files
    """
    output_dir = os.path.join(save_dir, pdf_name)
    os.makedirs(output_dir, exist_ok=True)
    
    # Open the PDF
    pdf_document = fitz.open(stream=pdf_file, filetype="pdf")
    
    for page_num in range(pdf_document.page_count):
        page = pdf_document[page_num]
        mat = fitz.Matrix(2.0, 2.0)  # Scale factor for better quality
        pix = page.get_pixmap(matrix=mat)
        jpg_filename = f"page_{page_num+1}.jpg"
        jpg_path = os.path.join(output_dir, jpg_filename)

        pix.save(jpg_path)
    
    # Close the PDF document
    pdf_document.close()
    
    return output_dir
