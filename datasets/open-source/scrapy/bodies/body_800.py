from l3.Runtime import _l_
"""Checks for edge cases where the connection to remote fails
        without raising an appropriate H2Error

        Arguments:
            data -- Data received from the remote
        """
if data.startswith(b'HTTP/2.0 405 Method Not Allowed'):
    _l_(18615)

    raise MethodNotAllowed405(self.metadata['ip_address'])
    _l_(18614)

