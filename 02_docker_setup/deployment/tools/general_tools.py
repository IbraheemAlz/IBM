"""
General Utility Tools for IBM watsonx Orchestrate
Provides file reading capabilities for PRD, email, and meeting notes processing.
"""
import os
from ibm_watsonx_orchestrate.agent_builder.tools import tool

@tool
def read_file_content(file_path: str) -> str:
    """
    Read the content of a text file (e.g., PRD, Email, Meeting Notes).
    
    Args:
        file_path (str): The absolute path to the file.
    
    Returns:
        str: The content of the file or an error message.
    """
    try:
        if not os.path.exists(file_path):
            return f"Error: File not found at {file_path}"
            
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"
