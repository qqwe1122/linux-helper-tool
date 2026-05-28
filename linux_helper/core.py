import os, platform, shutil, socket, subprocess, tempfile, time, urllib.request

def system_info():
    return {
        'Hostname': socket.gethostname(),
        'OS': platform.platform(),
        'Kernel': platform.release(),
        'Python': platform.python_version(),
        'CPU': platform.processor() or 'unknown',
        'RAM': _ram_info(),
        'Disk free': _disk_free(),
    }

def _ram_info():
    try:
        with open('/proc/meminfo') as f:
            data = f.read().splitlines()
        total = next(x for x in data if x.startswith('MemTotal')).split()[1]
        avail = next(x for x in data if x.startswith('MemAvailable')).split()[1]
        return f'{int(avail)//1024} MB free / {int(total)//1024} MB total'
    except Exception:
        return 'unknown'

def _disk_free(path='/'):
    usage = shutil.disk_usage(path)
    return f'{usage.free // (1024**3)} GB free / {usage.total // (1024**3)} GB total'

def public_ip(timeout=5):
    try:
        with urllib.request.urlopen('https://api.ipify.org', timeout=timeout) as r:
            return r.read().decode().strip()
    except Exception as e:
        return f'error: {e}'

def disk_usage(path='/'):
    usage = shutil.disk_usage(path)
    return {
        'Path': path,
        'Total GB': round(usage.total / (1024**3), 2),
        'Used GB': round(usage.used / (1024**3), 2),
        'Free GB': round(usage.free / (1024**3), 2),
    }

def read_speed(size_mb=64):
    size = max(1, int(size_mb)) * 1024 * 1024
    with tempfile.NamedTemporaryFile(delete=False) as f:
        name = f.name
        block = b'0' * (1024 * 1024)
        for _ in range(size // len(block)):
            f.write(block)
    try:
        start = time.time()
        with open(name, 'rb') as f:
            while f.read(1024 * 1024):
                pass
        elapsed = max(time.time() - start, 0.001)
        return round((size / (1024**2)) / elapsed, 2)
    finally:
        try: os.remove(name)
        except OSError: pass

def block_ip(ip):
    if not ip or any(c not in '0123456789.' for c in ip):
        return 'Invalid IPv4 address'
    cmd = ['iptables', '-A', 'INPUT', '-s', ip, '-j', 'DROP']
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        return f'Blocked {ip}'
    except FileNotFoundError:
        return 'iptables not installed'
    except subprocess.CalledProcessError as e:
        return e.stderr.strip() or 'Need root permissions'
