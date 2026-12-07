
import re
import ipaddress
import tldextract
from urllib.parse import urlparse


SUSPICIOUS_WORDS = [
    "login", "verify", "account", "update",
    "secure", "banking", "signin", "password",
    "confirm", "wallet", "suspended"
]

SHORTENING_SERVICES = [
    "bit.ly", "tinyurl.com", "t.co",
    "goo.gl", "is.gd", "cutt.ly",
    "ow.ly", "shorturl.at"
]


def extract_features(url):

    url = str(url).strip()

    # Add a scheme if the URL does not contain one
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "http://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    path = parsed.path or ""

    # Check whether hostname is an IP address
    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    # Count subdomains
    extracted = tldextract.extract(hostname)
    subdomain_count = (
        len(extracted.subdomain.split("."))
        if extracted.subdomain else 0
    )

    # Count suspicious words
    suspicious_word_count = sum(
        word in url.lower() for word in SUSPICIOUS_WORDS
    )

    # Check URL shortening services
    is_shortened = int(
        any(service in hostname.lower()
            for service in SHORTENING_SERVICES)
    )

    # Calculate URL features
    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "dot_count": url.count("."),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "underscore_count": url.count("_"),
        "slash_count": url.count("/"),
        "https": int(parsed.scheme.lower() == "https"),
        "has_ip": has_ip,
        "subdomain_count": subdomain_count,
        "suspicious_word_count": suspicious_word_count,
        "is_shortened": is_shortened,
        "digit_count": sum(char.isdigit() for char in url),
        "has_port": int(parsed.port is not None)
                    if parsed.port is not None else 0,
        "double_slash_in_path": int("//" in path)
    }

    return features
