"""Safely run a small, explicitly scoped Nmap scan against a private lab IP."""
import argparse
import ipaddress
import shutil
import subprocess
import sys


def validate_target(value: str) -> str:
    try:
        address = ipaddress.ip_address(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "target must be an IP address; hostnames are intentionally not accepted"
        ) from exc
    if not (address.is_private or address.is_loopback or address.is_link_local):
        raise argparse.ArgumentTypeError(
            "target must be a private, loopback, or link-local lab IP"
        )
    return str(address)


def validate_timeout(value: str) -> int:
    try:
        timeout = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("timeout must be an integer") from exc
    if not 30 <= timeout <= 900:
        raise argparse.ArgumentTypeError("timeout must be between 30 and 900 seconds")
    return timeout


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run a limited Nmap scan against an authorized private lab IP."
    )
    parser.add_argument("-i", "--ip", dest="target", required=True, type=validate_target)
    parser.add_argument(
        "-s", "--scan", choices=("connect", "service", "top-ports"),
        default="service", help="connect: -sT; service: -sV; top-ports: top 100 TCP ports"
    )
    parser.add_argument(
        "--timeout", type=validate_timeout, default=300,
        metavar="SECONDS", help="Nmap timeout in seconds (30–900; default: 300)"
    )
    return parser


def run_nmap(target: str, scan: str = "service", timeout: int = 300) -> int:
    executable = shutil.which("nmap")
    if executable is None:
        print("Error: Nmap was not found on PATH. Install Nmap first.", file=sys.stderr)
        return 127

    options = {
        "connect": ["-sT", "-T3"],
        "service": ["-sV", "-T3"],
        "top-ports": ["--top-ports", "100", "-sT", "-T3"],
    }
    command = [executable, *options[scan], target]
    print("Running:", " ".join(command))
    try:
        completed = subprocess.run(
            command, check=False, capture_output=False, text=True, timeout=timeout
        )
    except subprocess.TimeoutExpired:
        print(f"Error: Nmap exceeded the {timeout}-second timeout.", file=sys.stderr)
        return 124
    except OSError as exc:
        print(f"Error starting Nmap: {exc}", file=sys.stderr)
        return 126
    if completed.returncode != 0:
        print(f"Nmap exited with status {completed.returncode}.", file=sys.stderr)
    return completed.returncode


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return run_nmap(args.target, args.scan, args.timeout)


if __name__ == "__main__":
    raise SystemExit(main())
