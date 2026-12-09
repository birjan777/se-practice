def can_book(start, end, now, blocked, existing):
    """Check a same-day slot without changing the room's bookings."""
    if type(start) is not int or type(end) is not int:
        return False
    if blocked or not (0 <= start < end <= 1440 and start > now):
        return False
    if end - start > 120:
        return False
    return not any(start < booked_end and booked_start < end
                   for booked_start, booked_end in existing)
