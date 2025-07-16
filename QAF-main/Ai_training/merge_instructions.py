#!/usr/bin/env python3

import json
import logging
from pathlib import Path
from typing import Dict, List, Optional
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_paper_title(text: str) -> str:
    """Extract the main title from the full text of a paper."""
    lines = text.split('\n')
    
    # Look for the title after the arXiv identifier
    for i, line in enumerate(lines):
        if 'arXiv:' in line and '[q-fin' in line:
            # Title is usually in the next few lines
            for j in range(i + 1, min(i + 10, len(lines))):
                potential_title = lines[j].strip()
                if potential_title and not potential_title.startswith('arXiv:'):
                    # Clean up the title
                    title = potential_title.replace('ﬂ', 'fl').replace('ﬁ', 'fi')
                    return title
    
    # Fallback: look for lines that might be titles
    for line in lines[:20]:  # Check first 20 lines
        cleaned = line.strip()
        if (len(cleaned) > 20 and 
            not cleaned.startswith('arXiv:') and 
            not cleaned.startswith('Abstract') and
            not cleaned.startswith('1 ') and
            not cleaned.startswith('2 ') and
            not cleaned.startswith('3 ') and
            not cleaned.startswith('Introduction') and
            not cleaned.lower().startswith('keywords')):
            return cleaned
    
    return ""


def normalize_title(title: str) -> str:
    """Normalize title for fuzzy matching."""
    # Remove common punctuation and normalize spaces
    normalized = re.sub(r'[^\w\s]', '', title.lower())
    normalized = re.sub(r'\s+', ' ', normalized).strip()
    return normalized


def find_matching_paper(instruction_title: str, papers: List[Dict]) -> Optional[Dict]:
    """Find the matching paper from arxiv_papers.jsonl based on title."""
    instruction_normalized = normalize_title(instruction_title)
    
    for paper in papers:
        # Extract title from the full text
        paper_title = extract_paper_title(paper['input'])
        paper_normalized = normalize_title(paper_title)
        
        # Check for exact match or substring match
        if (instruction_normalized == paper_normalized or 
            instruction_normalized in paper_normalized or 
            paper_normalized in instruction_normalized):
            return paper
    
    # If no exact match, try to find based on key terms
    instruction_words = set(instruction_normalized.split())
    best_match = None
    best_score = 0
    
    for paper in papers:
        paper_title = extract_paper_title(paper['input'])
        paper_normalized = normalize_title(paper_title)
        paper_words = set(paper_normalized.split())
        
        # Calculate overlap score
        common_words = instruction_words.intersection(paper_words)
        if len(common_words) > 2:  # At least 3 common words
            score = len(common_words) / len(instruction_words.union(paper_words))
            if score > best_score:
                best_score = score
                best_match = paper
    
    return best_match if best_score > 0.3 else None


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


def create_default_instruction_output(paper_title: str) -> Dict[str, str]:
    """Create default instruction and output for unmatched papers."""
    instructions = [
        "How can the models or methods in this paper be implemented in a real-world trading system?",
        "What are the main contributions and findings of this paper?",
        "Translate this paper's insights into an alpha-generating trading signal.",
        "Explain the theoretical foundations and mathematical assumptions used."
    ]
    
    # Use a simple hash to consistently assign instruction type
    instruction_idx = hash(paper_title) % len(instructions)
    instruction = instructions[instruction_idx]
    
    # Create a generic output based on the paper title
    output = f"This paper presents research on {paper_title.lower()}. The study contributes to quantitative finance by examining relevant methodologies and providing insights into financial modeling and analysis. The proposed methods could be adapted for production trading systems through careful implementation and validation."
    
    return {
        "instruction": instruction,
        "output": output
    }


def main():
    # File paths
    current_dir = Path(__file__).parent
    instructions_file = current_dir / "Instructions.json"
    papers_file = current_dir / "arxiv_papers.jsonl"
    output_file = current_dir / "merged_papers.jsonl"
    
    # Load data
    logger.info("Loading instructions and papers...")
    instructions = load_instructions(str(instructions_file))
    papers = load_papers(str(papers_file))
    
    logger.info(f"Loaded {len(instructions)} instructions and {len(papers)} papers")
    
    # Create a mapping of used papers to avoid duplicates
    used_papers = set()
    merged_papers = []
    matched_count = 0
    
    # First pass: match existing instructions with papers
    for instruction in instructions:
        instruction_title = instruction['input']
        logger.info(f"Looking for paper: {instruction_title}")
        
        matching_paper = find_matching_paper(instruction_title, papers)
        
        if matching_paper and matching_paper['input'] not in used_papers:
            # Create merged entry
            merged_entry = {
                "instruction": instruction['instruction'],
                "input": matching_paper['input'],  # Full paper text
                "output": instruction['output']
            }
            merged_papers.append(merged_entry)
            used_papers.add(matching_paper['input'])  # Track full text as key
            matched_count += 1
            logger.info(f"✓ Found match for: {instruction_title}")
        else:
            if matching_paper:
                logger.warning(f"✗ Paper already used: {instruction_title}")
            else:
                logger.warning(f"✗ No match found for: {instruction_title}")
    
    # Second pass: create entries for remaining papers
    for paper in papers:
        if paper['input'] not in used_papers:
            paper_title = extract_paper_title(paper['input'])
            logger.info(f"Creating default entry for: {paper_title}")
            
            default_content = create_default_instruction_output(paper_title)
            merged_entry = {
                "instruction": default_content['instruction'],
                "input": paper['input'],  # Full paper text
                "output": default_content['output']
            }
            merged_papers.append(merged_entry)
    
    # Save merged results
    logger.info(f"Writing {len(merged_papers)} merged papers to {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        for paper in merged_papers:
            f.write(json.dumps(paper, ensure_ascii=False) + '\n')
    
    logger.info(f"Successfully merged {matched_count} instructions with specific outputs")
    logger.info(f"Created {len(merged_papers) - matched_count} entries with default templates")
    logger.info(f"Total entries: {len(merged_papers)}")
    logger.info(f"Output saved to: {output_file}")


if __name__ == "__main__":
    main()