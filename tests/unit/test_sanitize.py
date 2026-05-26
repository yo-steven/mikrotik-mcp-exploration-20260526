import pytest

from mcp_mikrotik.sanitize import sanitize_command


class TestSanitizeCommand:
    def test_safe_command_unchanged(self):
        cmd = "/system identity print"
        assert sanitize_command(cmd) == cmd

    def test_sanitizes_double_quotes(self):
        cmd = '/user add comment="hello"world"'
        expected = '/user add comment="hello""world""'
        assert sanitize_command(cmd) == expected

    def test_removes_semicolons(self):
        cmd = "/ip route add dst=0.0.0.0/0 gateway=1.2.3.4; /system reboot"
        expected = "/ip route add dst=0.0.0.0/0 gateway=1.2.3.4 /system reboot"
        assert sanitize_command(cmd) == expected

    def test_removes_newlines(self):
        cmd = "/ip firewall nat add comment="line1\nline2""
        expected = "/ip firewall nat add comment="line1line2""
        assert sanitize_command(cmd) == expected

    def test_injection_attempt(self):
        cmd = '/user add name="admin"; /user remove admin'
        expected = '/user add name="admin" /user remove admin'
        assert sanitize_command(cmd) == expected

    def test_injection_with_backslash(self):
        cmd = '/user add name="test\"; /system reboot"'
        expected = '/user add name="test\"" /system reboot""'
        assert sanitize_command(cmd) == expected

    def test_empty_string(self):
        assert sanitize_command("") == ""

    def test_only_special_chars(self):
        cmd = '";\n;'
        expected = '"""'
        assert sanitize_command(cmd) == expected
