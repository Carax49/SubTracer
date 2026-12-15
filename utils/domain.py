def normalize_host(host):
    if not host:
        return None

    host = host.strip().lower().rstrip(".")
    if host.startswith("*."):
        host = host[2:]

    return host or None

def normalize_input_domain(domain):
    if not domain:
        return None

    domain = domain.lower()
    domain = domain.strip().rstrip('/')

    if domain.startswith("http://"):
        domain = domain[7:]
    elif domain.startswith("https://"):
        domain = domain[8:]

    return domain

def is_valid_subdomain(host, domain):
    if not host or "@" in host or " " in host:
        return False

    domain = domain.lower().rstrip(".")
    return host == domain or host.endswith("." + domain)