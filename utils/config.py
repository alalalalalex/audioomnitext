"""
Configuration module for audioomnitext project.
Contains default settings and configuration handling.
"""

import os
from typing import Optional


class Config:
    """
    Configuration class for audioomnitext project.
    """
    
    # Default settings
    DEFAULT_AUDIO_FORMATS = ['.mp3', '.wav', '.m4a', '.flac', '.aac', '.ogg']
    DEFAULT_OUTPUT_FORMAT = 'txt'
    DEFAULT_MAX_FILE_SIZE_MB = 100  # Maximum file size in MB
    
    # Qwen3-Omni API settings
    QWEN3_API_BASE_URL = os.getenv('QWEN3_API_BASE_URL', 'https://dashscope.aliyuncs.com/api/v1')
    QWEN3_API_KEY = os.getenv('QWEN3_API_KEY', '')
    
    # Processing settings
    CHUNK_SIZE_SECONDS = 60  # Process audio in chunks of this many seconds
    MAX_CONCURRENT_REQUESTS = 3  # Maximum number of concurrent API requests
    
    @classmethod
    def validate_api_key(cls) -> bool:
        """
        Validate if the API key is properly set.
        
        Returns:
            True if API key is set, False otherwise
        """
        return bool(cls.QWEN3_API_KEY)
    
    @classmethod
    def set_api_key(cls, api_key: str):
        """
        Set the API key for Qwen3-Omni model.
        
        Args:
            api_key: API key to set
        """
        cls.QWEN3_API_KEY = api_key
        os.environ['QWEN3_API_KEY'] = api_key