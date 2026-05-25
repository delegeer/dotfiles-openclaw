#!/usr/bin/env python3
"""
check_env.py — environment check
Usage: python3 check_env.py
"""
import sys, subprocess, socket

def check_module(name):
    try:
        __import__(name)
        print("  [OK] %s" % name)
        return True
    except ImportError:
        print("  [MISSING] %s" % name)
        return False

def check_port(host, port, label):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)
    try:
        s.connect((host, port))
        print("  [OK] %s %s:%s" % (label, host, port))
        ok = True
    except:
        print("  [FAIL] %s %s:%s" % (label, host, port))
        ok = False
    finally:
        s.close()
    return ok

def main():
    print("=== Environment Check ===")

    print("\n[Python modules]")
    ok = all(check_module(m) for m in ['pymysql', 'pandas', 'numpy', 'requests', 'tushare', 'pymongo'])

    print("\n[Services]")
    check_port('127.0.0.1', 3306, 'MySQL')
    check_port('127.0.0.1', 27017, 'MongoDB')

    print("\n[Credentials]")
    r = subprocess.run(['security', 'find-generic-password', '-s', 'MySQL-root', '-w'],
                      capture_output=True, text=True)
    if r.stdout.strip():
        print("  MySQL password: OK")
    else:
        print("  MySQL password: MISSING")

    print("\n[Result] %s" % ("ALL OK" if ok else "SOME MISSING"))
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
