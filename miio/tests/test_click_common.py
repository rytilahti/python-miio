from miio.click_common import validate_ip, validate_token


def test_validate_token_empty():
    assert not validate_token(None, None, None)


def test_validate_ip_empty():
    assert validate_ip(None, None, None) is None


def test_device_group_invoke_without_subcommand(mocker):
    """Invoking a device group without a subcommand runs `status`.

    click < 8.2 has no `Context._protected_args`, which made every device command raise
    AttributeError before it even tried to reach the device.
    """
    from click.testing import CliRunner

    from miio import AirConditionerMiot
    from miio.cli import cli

    mocker.patch("miio.click_common.read_cache", return_value={"seq": 0})
    mocker.patch("miio.click_common.write_cache")
    status = mocker.patch.object(AirConditionerMiot, "status")

    result = CliRunner().invoke(
        cli, ["airconditionermiot", "--ip", "127.0.0.1", "--token", "0" * 32]
    )

    assert result.exit_code == 0, result.output
    status.assert_called_once()
