# Pius — Python Nmap Command-Line Utility

Pius is a small Python project intended to wrap Nmap scanning functionality from a command-line interface. It is retained as a compact network-security scripting exercise.

## Purpose
The project explores how Python can invoke an existing security utility and make common network-scanning tasks easier to launch.

## Requirements and safe use
Nmap must be installed separately and available on the system path. Only scan systems and networks that you own or are explicitly authorized to assess.

## Documentation status
The original README did not describe the interface, supported scan types, installation, or example output. Those details should be added after validating the current source code; this README deliberately does not invent CLI flags or features.

## Planned improvements
- Document exact CLI arguments and supported scan types
- Validate target input and require authorized scope
- Capture and report Nmap exit codes and errors
- Add sample output from a safe lab target
- Add tests for invalid arguments and missing Nmap installations
