"""Timezone utilities for the application."""
import os
from datetime import datetime
from zoneinfo import ZoneInfo


def get_timezone():
    """Get configured timezone."""
    tz_name = os.environ.get('TIMEZONE', 'America/Sao_Paulo')
    return ZoneInfo(tz_name)


def now_tz():
    """Get current datetime with timezone."""
    return datetime.now(get_timezone())


def to_timezone(dt):
    """Convert datetime to configured timezone."""
    if dt is None:
        return None
    if dt.tzinfo is None:
        # Assume UTC if naive
        dt = dt.replace(tzinfo=ZoneInfo('UTC'))
    return dt.astimezone(get_timezone())


def from_iso(iso_string):
    """Parse ISO string to timezone-aware datetime."""
    dt = datetime.fromisoformat(iso_string.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=get_timezone())
    return dt
