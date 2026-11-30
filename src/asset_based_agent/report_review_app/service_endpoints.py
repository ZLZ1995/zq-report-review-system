"""Canonical service endpoints for the Aliyun migration.

Only the exact retired service origin is migrated. Explicit custom deployments
remain unchanged, including their path and trailing-slash policy.
"""

from urllib.parse import urlsplit, urlunsplit

REPORT_REVIEW_ORIGIN = "https://review.zhongqinoa01.com"
REPORT_REVIEW_API_URL = REPORT_REVIEW_ORIGIN + "/api/v1"
LEGACY_REPORT_HOST = "zq-report-review.zeabur.app"


def migrate_report_review_url(value: str) -> str:
    parsed = urlsplit(value)
    if (parsed.scheme == "https" and parsed.hostname == LEGACY_REPORT_HOST
            and parsed.port in (None, 443) and parsed.username is None
            and parsed.password is None):
        return urlunsplit(("https", "review.zhongqinoa01.com", parsed.path,
                           parsed.query, parsed.fragment))
    return value
