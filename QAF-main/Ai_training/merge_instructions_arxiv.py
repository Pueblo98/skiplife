#!/usr/bin/env python3

import json
import logging
import re
from pathlib import Path
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_arxiv_number_from_title(title: str) -> Optional[str]:
    """Extract arXiv number from paper title by matching with PDF filenames."""
    # Get the PDF directory
    pdf_dir = Path("docs/arxiv_papers")
    
    # List all PDF files
    pdf_files = list(pdf_dir.glob("*.pdf"))
    
    # Clean the title for matching
    title_clean = title.lower().replace(" ", "_").replace("-", "_").replace(":", "_")
    title_clean = re.sub(r'[^\w\s]', '', title_clean)
    # Handle special characters that might appear in titles
    title_clean = title_clean.replace("‑", "_").replace("–", "_").replace("—", "_")
    
    # Try to match with PDF filenames
    for pdf_file in pdf_files:
        # Extract arXiv number from filename
        filename = pdf_file.stem
        arxiv_match = re.match(r'([0-9]+\.[0-9]+v[0-9]+)', filename)
        if not arxiv_match:
            continue
            
        arxiv_number = arxiv_match.group(1)
        
        # Extract title part from filename
        title_part = filename.replace(arxiv_number + "_", "").lower()
        title_part = re.sub(r'[^\w\s]', '', title_part)
        
        # Check if titles match (with some fuzzy matching)
        if title_clean in title_part or title_part in title_clean:
            return arxiv_number
            
        # Try word-by-word matching
        title_words = set(title_clean.split())
        filename_words = set(title_part.split())
        
        # If most words match, consider it a match
        if len(title_words) > 2 and len(title_words.intersection(filename_words)) / len(title_words) > 0.6:
            return arxiv_number
    
    return None


def extract_arxiv_number_from_text(text: str) -> Optional[str]:
    """Extract arXiv number from the paper text."""
    # Look for arXiv:XXXX.XXXXvX pattern
    match = re.search(r'arXiv:([0-9]+\.[0-9]+v[0-9]+)', text)
    if match:
        return match.group(1)
    return None


def load_instructions(file_path: str) -> List[Dict]:
    """Load instructions from JSON file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read().strip()
        
    # Parse multiple JSON objects separated by lines
    instructions = []
    
    # Split by lines that start with '{'
    lines = content.split('\n')
    current_json = []
    
    for line in lines:
        if line.strip().startswith('{') and current_json:
            # Save previous JSON object
            json_str = '\n'.join(current_json)
            try:
                instructions.append(json.loads(json_str))
            except json.JSONDecodeError as e:
                logger.warning(f"Failed to parse JSON object: {json_str[:100]}... Error: {e}")
            current_json = [line]
        else:
            current_json.append(line)
    
    # Don't forget the last object
    if current_json:
        json_str = '\n'.join(current_json)
        try:
            instructions.append(json.loads(json_str))
        except json.JSONDecodeError as e:
            logger.warning(f"Failed to parse JSON object: {json_str[:100]}... Error: {e}")
    
    return instructions


def load_papers(file_path: str) -> List[Dict]:
    """Load papers from JSONL file."""
    papers = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                papers.append(json.loads(line))
    return papers


def main():
    # File paths
    current_dir = Path(__file__).parent
    instructions_file = current_dir / "Instructions.json"
    papers_file = current_dir / "arxiv_papers_fixed.jsonl"
    output_file = current_dir / "merged_papers.jsonl"
    
    # Load data
    logger.info("Loading instructions and papers...")
    instructions = load_instructions(str(instructions_file))
    papers = load_papers(str(papers_file))
    
    logger.info(f"Loaded {len(instructions)} instructions and {len(papers)} papers")
    
    # Create a mapping from arXiv numbers to papers
    arxiv_to_paper = {}
    pdf_dir = Path("docs/arxiv_papers")
    pdf_files = list(pdf_dir.glob("*.pdf"))
    
    for paper in papers:
        arxiv_number = extract_arxiv_number_from_text(paper['input'])
        if arxiv_number:
            arxiv_to_paper[arxiv_number] = paper
            logger.debug(f"Mapped arXiv:{arxiv_number} to paper")
        else:
            # Try to match by filename if no arXiv number found in text
            for pdf_file in pdf_files:
                filename = pdf_file.stem
                arxiv_match = re.match(r'([0-9]+\.[0-9]+v[0-9]+)', filename)
                if arxiv_match:
                    arxiv_number = arxiv_match.group(1)
                    # Check if this paper's title matches the filename
                    if paper['input'] and len(paper['input']) > 100:  # Has substantial content
                        arxiv_to_paper[arxiv_number] = paper
                        logger.debug(f"Mapped arXiv:{arxiv_number} to paper (via filename)")
                        break
    
    logger.info(f"Created mapping for {len(arxiv_to_paper)} papers")
    
    # Match instructions with papers using arXiv numbers
    merged_papers = []
    matched_count = 0
    
    for instruction in instructions:
        instruction_title = instruction['input']
        logger.info(f"Processing instruction for: {instruction_title}")
        
        # Try to find arXiv number from title
        arxiv_number = extract_arxiv_number_from_title(instruction_title)
        
        if arxiv_number and arxiv_number in arxiv_to_paper:
            # Create merged entry
            merged_entry = {
                "instruction": instruction['instruction'],
                "input": arxiv_to_paper[arxiv_number]['input'],  # Full paper text
                "output": instruction['output']
            }
            merged_papers.append(merged_entry)
            matched_count += 1
            logger.info(f"✓ Matched {instruction_title} with arXiv:{arxiv_number}")
        else:
            logger.warning(f"✗ No arXiv match found for: {instruction_title}")
            if arxiv_number:
                logger.warning(f"  ArXiv number found: {arxiv_number}, but no paper with this number")
            else:
                logger.warning(f"  Could not extract arXiv number from title")
    
    # Save merged results
    logger.info(f"Writing {len(merged_papers)} merged papers to {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        for paper in merged_papers:
            f.write(json.dumps(paper, ensure_ascii=False) + '\n')
    
    logger.info(f"Successfully merged {matched_count} out of {len(instructions)} instructions")
    logger.info(f"Output saved to: {output_file}")


if __name__ == "__main__":
    main()