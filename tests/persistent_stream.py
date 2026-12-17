"""Persisten stream for testing."""
import io

class PersistentMemoryBuf(io.StringIO):
    """Stream that retains the written data even after the 
    memory buffer was closed, for testing."""
    __test__ = False # tell pytest that this is not a test class
    
    def __init__(self):
        super().__init__()

    def clear(self) -> None:
        """Deletes the currently buffered value."""
        self.seek(0)
        self.truncate(0)

    def close(self) -> None:
        """Does not close the memory stream, to keeo the data."""
        pass
