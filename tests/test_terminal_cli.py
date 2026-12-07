from outreach.__main__ import build_parser


def test_terminal_approval_and_send_commands_parse() -> None:
    parser = build_parser()

    approve = parser.parse_args(["draft", "approve", "draft-123"])
    assert approve.command == "draft"
    assert approve.draft_command == "approve"
    assert approve.draft_id == "draft-123"

    send = parser.parse_args(
        ["send", "approved", "--draft-id", "draft-123", "--pace-seconds", "0"]
    )
    assert send.command == "send"
    assert send.send_command == "approved"
    assert send.draft_ids == ["draft-123"]
    assert send.pace_seconds == 0
