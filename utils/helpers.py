"""
Helper functions module for audioomnitext project.
Contains utility functions for common operations.
"""

import os
import sys
from pathlib import Path
from typing import Union


def get_file_size_mb(file_path: Union[str, Path]) -> float:
    """
    Get the size of a file in megabytes.
    
    Args:
        file_path: Path to the file
        
    Returns:
        Size of the file in megabytes
    """
    file_size_bytes = os.path.getsize(file_path)
    return file_size_bytes / (1024 * 1024)


def ensure_directory_exists(path: Union[str, Path]):
    """
    Ensure that the directory for the given path exists.
    
    Args:
        path: Path that might include directories that need to be created
    """
    directory = Path(path).parent
    directory.mkdir(parents=True, exist_ok=True)


def validate_file_exists(file_path: Union[str, Path]) -> bool:
    """
    Check if a file exists at the given path.
    
    Args:
        file_path: Path to check
        
    Returns:
        True if file exists, False otherwise
    """
    return Path(file_path).is_file()


def validate_output_path(output_path: Union[str, Path], overwrite: bool = False) -> bool:
    """
    Validate if the output path is acceptable.
    
    Args:
        output_path: Path to validate
        overwrite: Whether to allow overwriting existing files
        
    Returns:
        True if path is valid, False otherwise
    """
    output_path = Path(output_path)
    
    # Check if parent directory exists and is writable
    parent_dir = output_path.parent
    if not parent_dir.exists():
        return False
    
    if not os.access(parent_dir, os.W_OK):
        return False
    
    # Check if file already exists
    if output_path.exists() and not overwrite:
        return False
    
    return True


def format_time(seconds: float) -> str:
    """
    Format time in seconds to HH:MM:SS format.
    
    Args:
        seconds: Time in seconds
        
    Returns:
        Formatted time string
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def chunk_list(lst: list, chunk_size: int) -> list:
    """
    Split a list into chunks of specified size.
    
    Args:
        lst: List to chunk
        chunk_size: Size of each chunk
        
    Returns:
        List of chunks
    """
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]