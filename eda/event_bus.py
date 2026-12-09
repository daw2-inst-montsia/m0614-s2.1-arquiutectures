"""Bus didàctic: publica i crida consumidors de manera síncrona."""
from collections import defaultdict
_subscribers=defaultdict(list)
def subscribe(event_type,handler):_subscribers[event_type].append(handler)
def publish(event_type,event):
    # La crida directa és síncrona: publish espera el retorn de cada handler.
    for handler in _subscribers[event_type]:handler(event)
