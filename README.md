# Pius — Safe Python/Nmap CLI Exercise

Pius is a small Python command-line project demonstrating argument parsing, target validation, and safe invocation of Nmap with `subprocess.run()`.

## Requirements

- Python 3.9+
- Nmap installed and available on PATH

## Usage

```bash
python3 Plus.py --ip 127.0.0.1
python3 Plus.py --ip 192.168.10.10 --scan connect
python3 Plus.py --ip 192.168.10.10 --scan top-ports --timeout 600
python3 -m unittest discover -s tests -v
```

## Safety boundary

The tool accepts IP addresses only and rejects public IP addresses. It is intended for localhost, private networks, and isolated lab systems that you own or are explicitly authorized to assess. It does not accept arbitrary Nmap flags or hostnames. The default scan is service/version detection; choose a scan type deliberately.

## Engineering notes

- Uses a fixed set of supported scan profiles rather than passing arbitrary command strings.
- Invokes Nmap with an argument list and no shell.
- Checks whether Nmap exists before execution.
- Handles process startup errors, timeouts, and non-zero exit codes.
- Keeps argument parsing behind a `main()` guard so functions can be imported and tested.

This is a learning utility, not a production vulnerability scanner.
