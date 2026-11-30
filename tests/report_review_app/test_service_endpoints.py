import pytest

from asset_based_agent.report_review_app.config import load_remote_client_settings
from asset_based_agent.report_review_app.service_endpoints import (
    REPORT_REVIEW_API_URL,
    migrate_report_review_url,
)


@pytest.mark.parametrize('suffix', ['', '/', '/api/v1', '/api/v1/'])
def test_retired_origin_migrates_with_path_preserved(suffix):
    assert migrate_report_review_url('https://zq-report-review.zeabur.app' + suffix) == (
        'https://review.zhongqinoa01.com' + suffix)


@pytest.mark.parametrize('url', [
    'https://custom.example/api/v1',
    'https://zq-report-review.zeabur.app.example/api/v1',
    'https://zq-report-review.zeabur.app:8443/api/v1',
    'https://user@zq-report-review.zeabur.app/api/v1',
    'http://zq-report-review.zeabur.app/api/v1',
    '',
])
def test_custom_or_noncanonical_origin_is_not_rewritten(url):
    assert migrate_report_review_url(url) == url


def test_legacy_environment_settings_use_new_api_without_changing_environment(monkeypatch):
    import os
    old = 'https://zq-report-review.zeabur.app/api/v1/'
    monkeypatch.setenv('ZQ_REPORT_REVIEW_REMOTE_AUTH', 'true')
    monkeypatch.setenv('ZQ_REPORT_REVIEW_SERVER_URL', old)
    settings = load_remote_client_settings()
    assert settings.enabled
    assert settings.server_url == REPORT_REVIEW_API_URL
    assert os.environ['ZQ_REPORT_REVIEW_SERVER_URL'] == old
