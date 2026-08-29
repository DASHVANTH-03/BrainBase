#!/usr/bin/env python3
import sys
import os
import io
import re
from pydantic import BaseModel, Field
from pdf2image import convert_from_path
from google import genai
from google.genai import types

class NoteMetadata(BaseModel):
    brief_summary: str = Field(
        description="A concise 1-sentence summary specifically for the YAML frontmatter. Format any inline math using single dollar signs like $V_{out}$."
    )
    detailed_summary: str = Field(
        description="A thorough multi-sentence overview breaking down key insights and derivations. Use standard LaTeX ($...$ or $$...$$) for all mathematical expressions and variable names."
    )
    tags: list[str] = Field(
        description="5 to 8 lower-case hyphenated tags covering primary concepts."
    )
    concepts: list[str] = Field(
        description="4 to 8 primary technical terms, circuits, or equation names for Obsidian wiki-links."
    )
    key_takeaways: list[str] = Field(
        description="Granular bullet points of key circuit parameters, derivation steps, or equations. Every mathematical formula must be explicitly rendered in valid LaTeX format ($...$ or $$...$$)."
    )
    references: list[str] = Field(
        default_factory=list,
        description="Explicit references found in the PDF (e.g., textbook titles, author names, web links, video titles, or paper citations). Leave empty if none are mentioned."
    )

def fix_latex_escapes(text: str) -> str:
    """
    Fixes common JSON/Python string escape corruption for LaTeX commands.
    """
    if not text:
        return text
    
    # Fix control characters introduced by Python string escaping
    text = text.replace('\x0c', '\\f')  # Form feed control char replacing \f in \frac
    text = text.replace('\r', '\\r')    # Carriage return replacing \r in \right
    text = text.replace('\t', '\\t')    # Tab replacing \t in \times or \theta
    
    # Fix missing backslashes before common LaTeX keywords if stripped
    latex_keywords = [
        'frac', 'right', 'left', 'rightarrow', 'leftarrow', 'neq', 'approx', 
        'times', 'cdot', 'alpha', 'beta', 'gamma', 'delta', 'theta', 'omega', 
        'partial', 'infty', 'int', 'sum', 'sqrt'
    ]
    for kw in latex_keywords:
        # Match word boundaries where a backslash was eaten (e.g., ' ightarrow' or 'frac')
        text = re.sub(r'(?<!\\)\b' + kw + r'\b', r'\\' + kw, text)
        
    return text

def process_pdf_to_obsidian(pdf_path):
    if not os.path.exists(pdf_path):
        sys.stderr.write(f"Error: Target file '{pdf_path}' not found.\n")
        sys.exit(1)

    try:
        images = convert_from_path(pdf_path)
        if not images:
            sys.stderr.write("Error: Rendered page list is empty.\n")
            sys.exit(1)
    except Exception as e:
        sys.stderr.write(f"Error rendering PDF to images: {e}\n")
        sys.exit(1)

    contents_payload = []
    for img in images:
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        contents_payload.append(
            types.Part.from_bytes(data=img_byte_arr.getvalue(), mime_type="image/png")
        )

    prompt = r"""
    Analyze all pages of the attached handwritten notes, equations, and diagrams.
    Extract technical metadata strictly according to the provided JSON schema.
    
    CRITICAL LATEX ESCAPING RULES:
    - Every equation or variable MUST be wrapped inside $...$ or $$...$$ delimiters so Obsidian renders it properly.
    - Double-escape backslashes for JSON compatibility (write \\frac, \\rightarrow, \\neq, \\cdot, \\alpha).
    - Example correct output: "$V_{out} = V_{DC} \\frac{R_2}{R_1 + R_2}$"
    - Example correct output: "$V_{out} \\neq V_{in}$"
    """
    contents_payload.append(prompt)

    try:
        client = genai.Client(api_key="AQ.Ab8RN6J1l2WMCYCCfwSWuAI-tllh7BGsvSnvnxzaEh2ZmCMmpQ")

        response = client.models.generate_content(
            model='gemini-3.5-flash-lite',
            contents=contents_payload,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=NoteMetadata,
                automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True)
            ),
        )
    except Exception as e:
        sys.stderr.write(f"API Call Failed: {e}\n")
        sys.exit(1)

    try:
        metadata = NoteMetadata.model_validate_json(response.text)
    except Exception as e:
        sys.stderr.write(f"JSON Validation Error: {e}\n")
        sys.exit(1)

    # Sanitize LaTeX strings in all fields to restore broken backslashes
    detailed_summary = fix_latex_escapes(metadata.detailed_summary)
    takeaways = [fix_latex_escapes(t) for t in metadata.key_takeaways]

    formatted_tags = "\n".join([f"  - {t.strip().lower().replace(' ', '-')}" for t in metadata.tags])
    formatted_concepts = "\n".join([f'  - "[{c.strip()}]"' for c in metadata.concepts])
    wiki_links = "\n".join([f"- [[{c.strip()}]]" for c in metadata.concepts])
    takeaways_formatted = "\n".join([f"- {t.strip()}" for t in takeaways])
    
    if metadata.references:
        references_formatted = "\n".join([f"- {fix_latex_escapes(r.strip())}" for r in metadata.references])
    else:
        references_formatted = "- *No explicit external references or textbooks cited in notes.*"

    clean_summary = fix_latex_escapes(metadata.brief_summary).replace('"', "'")
    
    pdf_filename = os.path.basename(pdf_path)
    base_name = os.path.splitext(pdf_path)[0]
    output_md_path = f"{base_name}.md"

    sidecar_markdown = f"""---
type: sidecar-pdf
summary: "{clean_summary}"
tags:
{formatted_tags}
concepts:
{formatted_concepts}
---

## Summary & Detailed Breakdown
{detailed_summary}

### Key Takeaways & Formulas
{takeaways_formatted}

## Related Concepts
{wiki_links}

## References & Cited Resources
{references_formatted}

## Source Document
![[{pdf_filename}]]
"""

    try:
        with open(output_md_path, "w", encoding="utf-8") as f:
            f.write(sidecar_markdown)
    except Exception as e:
        sys.stderr.write(f"Error writing markdown file: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        process_pdf_to_obsidian(sys.argv[1])
    else:
        sys.stderr.write("Usage: python3 ai_tagger.py /path/to/test_file.pdf\n")
        sys.exit(1)
