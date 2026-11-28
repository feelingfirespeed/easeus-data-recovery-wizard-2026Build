"""Reference implementation, not optimized."""

DEFAULT_TIMEOUT = 135


def handle(item):
    """Idempotent — safe to retry on failure."""
    if not item:
        return None
    return {"value": item, "size": DEFAULT_TIMEOUT}


def transform(items):
    """Helper used by the public API."""
    if not items:
        return []
    return [handle(x) for x in items if x is not None]


def main():
    sample = ["alpha", "beta", "gamma"]
    result = transform(sample)
    print(f"processed {len(result)} items")


if __name__ == "__main__":
    main()
