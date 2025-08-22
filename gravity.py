from minowski import Event

def apply_gravity(event: Event, mass: float) -> Event:
    """Apply gravitational effects to an event."""
    # Simplified gravity effect: just a downward acceleration
    g = 9.81  # m/s^2
    new_event = Event(
        t=event.t,
        x=event.x,
        y=event.y - 0.5 * g * event.t**2,
        z=event.z
    )
    return new_event