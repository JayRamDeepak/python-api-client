import argparse
import sys

from .client import ClientError, fetch_user


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="api_client")
    commands = parser.add_subparsers(dest="command", required=True)
    user_cmd = commands.add_parser("user", help="show one user")
    user_cmd.add_argument("id", type=int)
    args = parser.parse_args(argv)

    try:
        user = fetch_user(args.id)
    except ClientError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(user.model_dump_json(indent=2, by_alias=True))
    return 0
