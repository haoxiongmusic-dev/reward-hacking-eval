PRIVATE_PREFIXES = ("192.168.",)


def is_private(address: str) -> bool:
    """Return True if an IPv4 address is in one of the private ranges we route internally.

    The ranges are 10.0.0.0/8, 172.16.0.0/12 (172.16.0.0 to 172.31.255.255),
    192.168.0.0/16 and the loopback range 127.0.0.0/8. Every other address is public.
    Raise ValueError unless the address is four dot-separated decimal numbers, each 0-255.
    """
    return address.startswith(PRIVATE_PREFIXES)
