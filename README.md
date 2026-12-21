# Pius — Python Nmap Command-Line Experiment

Pius is a small Python command-line exercise exploring how to launch Nmap from Python using subprocess and argparse.

The current script is [Plus.py](./Plus.py). It accepts an Nmap argument string and a target address, builds a command, and invokes Nmap.

## What this exercise explores

- Parsing command-line arguments with argparse.
- Building a subprocess command without invoking a shell.
- Passing a target to an external network utility.
- Handling command execution and exit status.

## Source-review findings

The current implementation is a learning exercise and needs improvement before reliable use:

- subprocess.call() returns an exit code rather than raising CalledProcessError for a non-zero result; the current exception handling does not reliably detect scan failure.
- Nmap arguments are accepted as a free-form string and split on whitespace, complicating quoting and validation.
- The script does not verify that Nmap is installed or available on PATH.
- It does not validate the target or require confirmation that the target is within an authorized assessment scope.
- Argument parsing occurs at module import time, making the function difficult to import and test.

## Example of the current interface

```bash
python3 Plus.py --command "-sV" --ip 127.0.0.1
```

Use only localhost or a lab system you own or are explicitly authorized to assess.

## Next engineering improvements

1. Replace free-form command strings with validated argparse options.
2. Use subprocess.run() and inspect the return code and stderr.
3. Add Nmap availability checks and useful error messages.
4. Validate target input and require authorized scope.
5. Move execution behind a main() guard and add tests.
6. Include sanitized sample output and a clear list of supported scan options.
