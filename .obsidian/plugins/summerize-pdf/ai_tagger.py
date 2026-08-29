#!/usr/bin/env python3
import sys
import os
import io
from pydantic import BaseModel, Field
from pdf2image import convert_from_path
from google import genai
from google.genai import types

class NoteMetadata(BaseModel):
    brief_summary: str = Field(
        description="A concise 1-sentence summary specifically for the YAML frontmatter. Format any inline math or variable names using single dollar signs like $V_{out}$."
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
        description="Granular bullet points of key circuit parameters, derivation steps, or equations. Every mathematical formula must be explicitly rendered in LaTeX format ($...$ or $$...$$)."
    )
    references: list[str] = Field(
        default_factory=list,
        description="Explicit references found in the PDF (e.g., textbook titles, author names, web links, video titles, or paper citations). Leave empty if none are mentioned."
    )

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

    prompt = """
    Analyze all pages of the attached handwritten notes, equations, and diagrams.
    Extract technical metadata strictly according to the provided JSON schema.
    
    CRITICAL FORMATTING REQUIREMENT FOR MATHEMATICAL EXPRESSIONS:
    - Do NOT use plain text or Unicode characters for math (e.g., avoid writing "G(s) = K / (1 + sT)" or "alpha * delta").
    - Always format all variables, transfer functions, units, and formulas in proper LaTeX.
    - Use inline LaTeX `$ ... $` for inline variables and equations (e.g., `$G(s) = \\frac{K}{1 + sT}$`, `$\\alpha$`).
    - Use display block LaTeX `$$ ... $$` for standalone equations or key derivations.
    - Look specifically for external references mentioned in the text (such as textbook names, video titles, or URLs).
    - Do NOT perform word-for-word OCR transcription.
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

    formatted_tags = "\n".join([f"  - {t.strip().lower().replace(' ', '-')}" for t in metadata.tags])
    formatted_concepts = "\n".join([f'  - "[{c.strip()}]"' for c in metadata.concepts])
    wiki_links = "\n".join([f"- [[{c.strip()}]]" for c in metadata.concepts])
    takeaways_formatted = "\n".join([f"- {t.strip()}" for t in metadata.key_takeaways])
    
    if metadata.references:
        references_formatted = "\n".join([f"- {r.strip()}" for r in metadata.references])
    else:
        references_formatted = "- *No explicit external references or textbooks cited in notes.*"

    clean_summary = metadata.brief_summary.replace('"', "'")
    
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
{metadata.detailed_summary}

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
