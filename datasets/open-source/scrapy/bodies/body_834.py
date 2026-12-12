from l3.Runtime import _l_
self._reactor = reactor
_l_(17422)
self.settings = settings
_l_(17423)

# Store a dictionary which is used to get the respective
# H2ClientProtocolInstance using the  key as Tuple(scheme, hostname, port)
self._connections: Dict[Tuple, H2ClientProtocol] = {}
_l_(17424)

# Save all requests that arrive before the connection is established
self._pending_requests: Dict[Tuple, Deque[Deferred]] = {}
_l_(17425)

