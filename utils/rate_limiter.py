import time
import random
from config.settings import settings

class RateLimiter:
    """Kelas utilitas untuk mengontrol jeda antar request."""
    
    @staticmethod
    def wait(randomize: bool = True):
        """Menunda eksekusi (sleep) untuk mencegah limitasi dari server target."""
        delay = settings.DELAY_SECONDS
        if randomize:
            # Menambahkan jitter (acak) +/- 50% dari base delay
            jitter = delay * 0.5
            delay = delay + random.uniform(-jitter, jitter)
            
        time.sleep(max(0, delay))
