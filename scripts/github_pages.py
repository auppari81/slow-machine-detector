"""Read complete GitHub Actions lists before advancing a checkpoint or caching a run."""

from itertools import count


class DetectorError(RuntimeError):
    pass


class BadGateway(DetectorError):
    pass


class PageError(DetectorError):
    pass


def check_ids(items, path, seen=None):
    if seen is None:
        seen = set()
    for item in items:
        item_id = item.get("id") if isinstance(item, dict) else None
        if type(item_id) is not int or item_id <= 0:
            raise PageError(f"{path}: missing or invalid id")
        if item_id in seen:
            raise PageError(f"{path}: duplicate id {item_id}")
        seen.add(item_id)


def _read_pages(fetch, path, key, size):
    collected, seen = [], set()
    expected = None
    separator = "&" if "?" in path else "?"
    for page in count(1):
        data = fetch(f"{path}{separator}per_page={size}&page={page}")
        total, batch = data.get("total_count"), data.get(key)
        if type(total) is not int or total < 0 or not isinstance(batch, list):
            raise PageError(f"{path}: missing or invalid total_count or {key}")
        if expected is not None and expected != total:
            raise PageError(f"{path}: total_count changed from {expected} to {total}")
        expected = total
        check_ids(batch, path, seen)
        collected.extend(batch)
        if len(collected) == expected:
            return collected
        if not batch or len(collected) > expected:
            raise PageError(f"{path}: incomplete or inconsistent list ({len(collected)} of {expected})")


def pages(fetch, path, key, *, retry_invalid=True):
    """Restart from page one on a smaller page size, without mixing snapshots."""
    try:
        return _read_pages(fetch, path, key, 100)
    except PageError:
        if not retry_invalid:
            raise
    except BadGateway:
        pass
    return _read_pages(fetch, path, key, 25)


def attempt_jobs(fetch, run_path, latest):
    """Capture each numbered attempt in the run listing's original snapshot."""
    if type(latest) is not int or latest < 1:
        raise PageError(f"{run_path}: missing or invalid run_attempt")
    jobs, seen = [], set()
    for attempt in range(1, latest + 1):
        path = f"{run_path}/attempts/{attempt}/jobs"
        batch = pages(fetch, path, "jobs")
        check_ids(batch, run_path, seen)  # A job may belong to only one attempt.
        for job in batch:
            if job.get("run_attempt", attempt) != attempt:
                raise PageError(f"{path}: job {job['id']} belongs to another attempt")
            job.setdefault("run_attempt", attempt)
        jobs.extend(batch)
    return jobs


def run_jobs(fetch, run_path, latest):
    try:
        jobs = pages(fetch, f"{run_path}/jobs?filter=all", "jobs", retry_invalid=latest is None)
        if latest is not None and any((job.get("run_attempt") or 1) > latest for job in jobs):
            raise PageError(f"{run_path}: new attempt appeared during collection")
        return jobs
    except (PageError, BadGateway):
        if latest is None:
            raise
    return attempt_jobs(fetch, run_path, latest)
