from dataclasses import dataclass, field
from typing import Dict, Any, Optional

@dataclass
class ScrapedData:
    """Representasi data hasil ekstraksi dari sebuah halaman web."""
    url: str
    title: Optional[str] = None
    data: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Konversi model ke dictionary."""
        return {
            "url": self.url,
            "title": self.title,
            **self.data
        }
