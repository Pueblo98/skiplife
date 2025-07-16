#!/usr/bin/env python3

import json
import logging
import re
from pathlib import Path
from typing import Dict, List

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_arxiv_number(text: str) -> str:
    """Extract arXiv number from text."""
    match = re.search(r'arXiv:([0-9]+\.[0-9]+v[0-9]+)', text)
    if match:
        return match.group(1)
    return "0000.00000v0"  # Default for sorting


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
    output_file = current_dir / "merged_papers_chronological.jsonl"
    
    # Load data
    logger.info("Loading instructions and papers...")
    instructions = load_instructions(str(instructions_file))
    papers = load_papers(str(papers_file))
    
    logger.info(f"Loaded {len(instructions)} instructions and {len(papers)} papers")
    
    # Sort papers by arXiv number chronologically
    papers_sorted = sorted(papers, key=lambda p: extract_arxiv_number(p['input']))
    logger.info(f"Sorted {len(papers_sorted)} papers chronologically")
    
    # Create merged entries by pairing chronologically
    merged_papers = []
    
    for i, paper in enumerate(papers_sorted):
        # Use instruction i, cycling through if we have more papers than instructions
        instruction_index = i % len(instructions)
        instruction = instructions[instruction_index]
        
        merged_entry = {
            "instruction": instruction['instruction'],
            "input": paper['input'],  # Full paper text
            "output": instruction['output']
        }
        merged_papers.append(merged_entry)
        
        arxiv_num = extract_arxiv_number(paper['input'])
        logger.info(f"Paired instruction {instruction_index+1} (cycle {i // len(instructions) + 1}) with paper arXiv:{arxiv_num}")
    
    # Save merged results
    logger.info(f"Writing {len(merged_papers)} merged papers to {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        for paper in merged_papers:
            f.write(json.dumps(paper, ensure_ascii=False) + '\n')
    
    logger.info(f"Successfully created {len(merged_papers)} total entries")
    logger.info(f"- All {len(papers_sorted)} papers with custom instructions")
    logger.info(f"- Used {len(instructions)} unique instructions, cycling as needed")
    logger.info(f"- {len(papers_sorted) - len(instructions)} papers used recycled instructions")
    logger.info(f"Output saved to: {output_file}")


if __name__ == "__main__":
    main()