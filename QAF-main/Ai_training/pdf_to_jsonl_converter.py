#!/usr/bin/env python3

import os
import json
import argparse
import re
from pathlib import Path
from typing import List, Dict, Any
import logging

try:
    import fitz  # PyMuPDF
    PDF_LIBRARY = "PyMuPDF"
except ImportError:
    try:
        from pdfminer.high_level import extract_text
        PDF_LIBRARY = "pdfminer.six"
    except ImportError:
        raise ImportError("Please install either PyMuPDF (pip install PyMuPDF) or pdfminer.six (pip install pdfminer.six)")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_text_pymupdf(pdf_path: str) -> str:
    """Extract text from PDF using PyMuPDF."""
    doc = fitz.open(pdf_path)
    text = ""
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text += page.get_text()
    doc.close()
    return text


def extract_text_pdfminer(pdf_path: str) -> str:
    """Extract text from PDF using pdfminer.six."""
    return extract_text(pdf_path)


def clean_text(text: str) -> str:
    """Clean extracted text by removing excessive whitespace and formatting."""
    # Remove multiple consecutive whitespaces
    text = ' '.join(text.split())
    
    # Remove common PDF artifacts
    text = text.replace('\x0c', ' ')  # Form feed
    text = text.replace('\xa0', ' ')  # Non-breaking space
    
    return text.strip()


def extract_paper_info(filename: str) -> Dict[str, str]:
    """Extract paper information from filename."""
    # Parse filename to extract paper ID and title
    parts = filename.replace('.pdf', '').split('_', 1)
    if len(parts) >= 2:
        paper_id = parts[0]
        title = parts[1].replace('_', ' ')
    else:
        paper_id = filename.replace('.pdf', '')
        title = "Unknown Title"
    
    return {
        "paper_id": paper_id,
        "title": title
    }


def process_pdf(pdf_path: str) -> Dict[str, Any]:
    """Process a single PDF file and return JSONL entry."""
    filename = os.path.basename(pdf_path)
    paper_info = extract_paper_info(filename)
    
    logger.info(f"Processing: {filename}")
    
    try:
        if PDF_LIBRARY == "PyMuPDF":
            text = extract_text_pymupdf(pdf_path)
        else:
            text = extract_text_pdfminer(pdf_path)
        
        cleaned_text = clean_text(text)
        
        # Ensure arXiv number is present in the text
        arxiv_id = paper_info['paper_id']
        if f"arXiv:{arxiv_id}" not in cleaned_text and re.match(r'[0-9]+\.[0-9]+v[0-9]+', arxiv_id):
            # Prepend arXiv identifier if missing
            cleaned_text = f"arXiv:{arxiv_id} {cleaned_text}"
        
        # Create JSONL entry with the specified format
        entry = {
            "instruction": f"Summarize the key findings and methodology of this quantitative finance paper titled '{paper_info['title']}'",
            "input": cleaned_text,
            "output": f"This paper ({paper_info['paper_id']}) presents research on {paper_info['title'].lower()}. The study contributes to quantitative finance by examining relevant methodologies and providing insights into financial modeling and analysis."
        }
        
        return entry
        
    except Exception as e:
        logger.error(f"Error processing {filename}: {str(e)}")
        return None


def main():
    parser = argparse.ArgumentParser(description="Convert PDF papers to JSONL format for training")
    parser.add_argument("--pdf_dir", type=str, default="docs/arxiv_papers", 
                       help="Directory containing PDF files")
    parser.add_argument("--output_file", type=str, default="arxiv_papers.jsonl",
                       help="Output JSONL file path")
    
    args = parser.parse_args()
    
    # Get absolute paths
    current_dir = Path(__file__).parent
    pdf_dir = current_dir / args.pdf_dir
    output_file = current_dir / args.output_file
    
    if not pdf_dir.exists():
        logger.error(f"PDF directory not found: {pdf_dir}")
        return
    
    # Find all PDF files
    pdf_files = list(pdf_dir.glob("*.pdf"))
    logger.info(f"Found {len(pdf_files)} PDF files in {pdf_dir}")
    
    if not pdf_files:
        logger.warning("No PDF files found!")
        return
    
    # Process each PDF and write to JSONL
    processed_count = 0
    with open(output_file, 'w', encoding='utf-8') as f:
        for pdf_path in pdf_files:
            entry = process_pdf(str(pdf_path))
            if entry:
                f.write(json.dumps(entry, ensure_ascii=False) + '\n')
                processed_count += 1
    
    logger.info(f"Successfully processed {processed_count} PDF files")
    logger.info(f"Output written to: {output_file}")
    logger.info(f"Using PDF library: {PDF_LIBRARY}")


if __name__ == "__main__":
    main()