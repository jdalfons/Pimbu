# Typst logic to compile LLM file JSON generated to jinja typst template

import jinja2
import os
import json
import typst
from pathlib import Path
from src.core.entities import CVData

def get_template(template_file: str) -> jinja2.Template:
    """Load and parse a Jinja2 template from file."""
    with open(template_file, 'r', encoding='utf-8') as file:
        template_content = file.read()
    return jinja2.Template(template_content)

def extract_cv_data(json_file: str) -> CVData:
    """Extract and validate CV data from a JSON file."""
    with open(json_file, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return CVData(**data)  # Validates and parses the JSON

def render_template(template: jinja2.Template, cv_data: CVData) -> str:
    """Render the template with CV data."""
    try:
        return template.render(
            personal_info=cv_data.personal_info,
            profile=cv_data.profile,
            experience=cv_data.experience,
            education=cv_data.education,
            skills=cv_data.skills
        )
    except Exception as e:
        print(f"Error occurred while rendering template: {e}")
        raise e

def save_rendered_template(rendered_content: str, output_file: str) -> None:
    """Save the rendered template to the src/renders folder."""
    output_dir_typst = Path(__file__).parent.parent.parent / "renders/typst"
    output_dir_pdf = Path(__file__).parent.parent.parent / "renders/pdf"
    
    output_dir_typst.mkdir(exist_ok=True)
    output_dir_pdf.mkdir(exist_ok=True)
    
    output_file_typst = f"{output_file}.typ"
    output_file_pdf = f"{output_file}.pdf"
    output_dir_typst = os.path.join(output_dir_typst,  output_file_typst)
    output_path_pdf = os.path.join(output_dir_pdf, output_file_pdf)
    
    # Renderinf typst into .typ file before pdf
    with open(output_dir_typst, 'w', encoding='utf-8') as file:
        file.write(rendered_content)
        
    # Render typst into pdf
    typst.compile(output_dir_typst, output_path_pdf)
