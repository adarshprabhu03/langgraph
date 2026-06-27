import asyncio
import sys
from unittest.mock import patch

import pytest
from langgraph.config import get_config

def test_get_config_async_python_3_10():
    """Test that get_config raises an error when called in an async context on Python < 3.11."""
    
    # Mock sys.version_info to be less than 3.11
    with patch('sys.version_info', (3, 10)):
        
        # We need an async function to create a task context
        async def run_test():
            with pytest.raises(RuntimeError, match="Python 3.11 or later required to use this in an async context"):
                get_config()
                
        # Run the async function
        asyncio.run(run_test())

def test_get_config_sync_python_3_10():
    """Test that get_config does not raise an async-related RuntimeError when called in a sync context on Python < 3.11."""
    
    with patch('sys.version_info', (3, 10)):
        with pytest.raises(RuntimeError, match="Called get_config outside of a runnable context"):
            # This should raise the "outside of a runnable context" error, 
            # NOT the async version error, because there is no event loop here.
            get_config()
