from datetime import timedelta
from unittest import TestCase
from unittest.mock import patch

import portfolio


class AuditTest(TestCase):
    def check(self, timestamp, day=5, parent=255231293):
        project = portfolio.PROJECTS[1]
        with patch.object(portfolio, "TOKEN", None), patch.object(
            portfolio, "api"
        ) as api:
            api.side_effect = [
                [
                    dict(
                        name="AgentsSwarm", fork=True, created_at="2026-12-22T18:36:14Z"
                    ),
                    dict(
                        name=project["project"].split("/")[1],
                        fork=True,
                        created_at=timestamp,
                    ),
                ],
                dict(
                    parent=dict(id=portfolio.PROJECTS[0]["id"]),
                    private=False,
                    owner=dict(login=portfolio.OWNER),
                ),
                dict(
                    parent=dict(id=parent),
                    private=False,
                    owner=dict(login=portfolio.OWNER),
                ),
            ]
            portfolio.run(portfolio.START + timedelta(days=day - 1))
            self.assertEqual(api.call_count, 3)

    def test_recovery_today_in_india(self):
        self.check("2026-12-26T18:53:51Z")

    def test_yesterdays_fork_does_not_count(self):
        with self.assertRaisesRegex(RuntimeError, "Missing scheduled fork"):
            self.check("2026-12-26T18:29:59Z")

    def test_wrong_parent(self):
        with self.assertRaisesRegex(RuntimeError, "mismatch"):
            self.check("2026-12-26T18:53:51Z", parent=123)

    def test_last_two_days_are_active(self):
        for day in (31, 32):
            with self.assertRaisesRegex(RuntimeError, "Missing scheduled fork"):
                self.check("2026-12-25T18:53:51Z", day=day)

    def test_after_deadline(self):
        with patch.object(portfolio, "api") as api:
            portfolio.run(portfolio.END + timedelta(days=1))
            api.assert_not_called()

    def test_final_day_shortfall_is_reported(self):
        with self.assertRaisesRegex(RuntimeError, "Missing scheduled fork"):
            self.check("2027-01-23T01:00:00Z", day=32)


class PermissionTest(TestCase):
    def query(self, scope):
        import io

        response = io.BytesIO(b'{"login":"piyushu69"}')
        response.headers = {"X-OAuth-Scopes": scope}
        with patch.object(portfolio, "TOKEN", "test-only"), patch.object(
            portfolio, "urlopen", return_value=response
        ):
            return portfolio.api("user")

    def test_public_write_scope(self):
        self.assertEqual(self.query("read:user, public_repo")["login"], portfolio.OWNER)

    def test_read_only_token(self):
        with self.assertRaisesRegex(RuntimeError, "write access"):
            self.query("read:user")


class ReadOnlyAuditTest(TestCase):
    def test_authenticated_audit_cannot_create_missing_fork(self):
        import io

        with patch.object(portfolio, "TOKEN", None), patch.dict(
            portfolio.os.environ, {"AUDIT": "true", "AUDIT_TOKEN": "test-only"}
        ), patch.object(portfolio, "urlopen", return_value=io.BytesIO(b"[]")) as call:
            with self.assertRaisesRegex(RuntimeError, "Missing scheduled fork"):
                portfolio.run(portfolio.START)
            call.assert_called_once()
            request = call.call_args.args[0]
            self.assertEqual(request.get_method(), "GET")
            self.assertEqual(request.get_header("Authorization"), "Bearer test-only")

    def test_no_anonymous_audit(self):
        with patch.object(portfolio, "TOKEN", None), patch.dict(
            portfolio.os.environ, {"AUDIT": "true", "AUDIT_TOKEN": ""}
        ), patch.object(portfolio, "urlopen") as call:
            with self.assertRaisesRegex(RuntimeError, "read-only"):
                portfolio.run(portfolio.START)
            call.assert_not_called()


class RetryTest(TestCase):
    def test_resume_after_lost_fork_response(self):
        import tempfile
        from pathlib import Path
        import json

        project = portfolio.PROJECTS[1]
        fork = dict(
            parent=dict(id=project["id"]),
            owner=dict(login=portfolio.OWNER),
            private=False,
            html_url="example",
        )
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            portfolio.os.environ, {"RUNNER_TEMP": tmp}
        ), patch.object(portfolio, "TOKEN", "test-only"), patch.object(
            portfolio, "api"
        ) as api, patch.object(
            portfolio.time, "sleep"
        ):
            Path(tmp, "pending-fork.json").write_text(
                json.dumps([project["project"], "/commits/master", "abc"])
            )
            api.side_effect = [
                {"login": portfolio.OWNER},
                fork,
                fork,
                {"sha": "abc"},
                {},
            ]
            portfolio.run(portfolio.START + timedelta(days=3))
            self.assertEqual(api.call_args.kwargs["method"], "PATCH")
            self.assertFalse(
                any(c.args[0].endswith("/forks") for c in api.call_args_list)
            )

    def test_crossing_midnight_does_not_advance(self):
        with patch.dict(portfolio.os.environ, {"RUN_DAY": "20261226"}), patch.object(
            portfolio, "api"
        ) as api:
            with self.assertRaisesRegex(RuntimeError, "midnight"):
                portfolio.run(portfolio.START + timedelta(days=4))
            api.assert_not_called()
