from miio.click_common import validate_ip, validate_token


def test_validate_token_empty():
    assert not validate_token(None, None, None)


def test_validate_ip_empty():
    assert validate_ip(None, None, None) is None


def test_device_group_invoke_without_subcommand():
    """Invoking a device group must not fail on click's protected_args attribute.

    click < 8.2 has no `Context._protected_args`, which made every device command raise
    AttributeError before it even tried to reach the device.
    """
    from click.testing import CliRunner

    from miio.cli import cli

    result = CliRunner().invoke(
        cli, ["airconditionermiot", "--ip", "127.0.0.1", "--token", "0" * 32]
    )
    assert not isinstance(result.exception, AttributeError)
