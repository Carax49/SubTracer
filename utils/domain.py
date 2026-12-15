def normalize_host(host):
    if not host:
        return None

    if host.startswith("http://"):
        host = host[7:]
    elif host.startswith("https://"):
        host = host[8:]

    host = host.strip().lower().rstrip(".").rstrip("/")
    if host.startswith("*."):
        host = host[2:]

    return host

def is_valid_subdomain(host, domain):
    if not host or "@" in host or " " in host:
        return False

    domain = domain.lower().rstrip(".")
    return host == domain or host.endswith("." + domain)
