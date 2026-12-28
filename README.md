# Port Status Checker

A small Python tool that shows whether TCP ports are Open or Closed. Built on Kali Linux using the `socket` module.

## How to run

    python3 port_checker.py

Enter a host, then a port (`8000`) or a range (`20-25`).

## Permission and ethics

Only I, or someone I authorise, may use this tool. It may be used on my own computer (127.0.0.1) and, lightly, on scanme.nmap.org. Permission is needed before checking any other system. The range is limited to 100 ports and the timeout is 1 second.

## Common ports

- **22 (SSH):** secure remote login
- **80 (HTTP):** websites without encryption
- **443 (HTTPS):** encrypted websites

## Test results

Test 2, server running:

    127.0.0.1:8000 Open

Test 3, server stopped:

    127.0.0.1:8000 Closed

Test 4, server running, range 7995-8005:

    127.0.0.1:7995 Closed
    127.0.0.1:7996 Closed
    127.0.0.1:7997 Closed
    127.0.0.1:7998 Closed
    127.0.0.1:7999 Closed
    127.0.0.1:8000 Open
    127.0.0.1:8001 Closed
    127.0.0.1:8002 Closed
    127.0.0.1:8003 Closed
    127.0.0.1:8004 Closed
    127.0.0.1:8005 Closed

Test 5, unknown host:

    cannot resolve host: this-host-does-not-exist.example

Test 6, ports 0, 70000 and xyz:

    Invalid port (port must be 1-65535): ports must be from 1 to 65535
    Invalid port (port must be 1-65535): ports must be from 1 to 65535
    Invalid port (port must be 1-65535): invalid literal for int() with base 10: 'xyz'

Test 7, range 1-500:

    Invalid port (port must be 1-65535): at most 100 ports at a time

Test 8, range 25-20. I chose to refuse a backwards range rather than swap it, so a typing mistake is not scanned by accident:

    Invalid port (port must be 1-65535): start must not be bigger than end

Test 9, scanme.nmap.org port 80:

    scanme.nmap.org:80 Closed

`curl` also timed out after 10 seconds, so the host could not be reached from my connection at that time.
