"""In-memory rate limiting for API endpoints."""

import time
from collections import defaultdict
from typing import Dict, List


class InMemoryRateLimiter:
    """Simple in-memory rate limiter using sliding window."""
    
    def __init__(self):
        self._requests: Dict[str, List[float]] = defaultdict(list)
        self._last_cleanup = time.time()
    
    def _cleanup_old_entries(self, max_age: int = 3600) -> None:
        """Remove entries older than max_age seconds."""
        current_time = time.time()
        
        if current_time - self._last_cleanup < 300:
            return
        
        cutoff = current_time - max_age
        for key in list(self._requests.keys()):
            self._requests[key] = [
                ts for ts in self._requests[key] if ts > cutoff
            ]
            if not self._requests[key]:
                del self._requests[key]
        
        self._last_cleanup = current_time
    
    def check_rate_limit(
        self, identifier: str, limit: int, window_seconds: int
    ) -> tuple[bool, int]:
        """
        Check if request is within rate limit.
        
        Args:
            identifier: Unique identifier (e.g., IP address, code)
            limit: Maximum number of requests allowed
            window_seconds: Time window in seconds
        
        Returns:
            tuple: (is_allowed, retry_after_seconds)
        """
        self._cleanup_old_entries()
        
        current_time = time.time()
        cutoff_time = current_time - window_seconds
        
        recent_requests = [
            ts for ts in self._requests[identifier] if ts > cutoff_time
        ]
        
        if len(recent_requests) >= limit:
            oldest_request = min(recent_requests)
            retry_after = int(oldest_request + window_seconds - current_time) + 1
            return False, retry_after
        
        self._requests[identifier] = recent_requests + [current_time]
        return True, 0


rate_limiter = InMemoryRateLimiter()
