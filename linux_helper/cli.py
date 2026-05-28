import argparse
from .core import system_info, public_ip, disk_usage, read_speed, block_ip

def print_dict(d):
    for k, v in d.items():
        print(f'{k}: {v}')

def main():
    p = argparse.ArgumentParser(description='Linux Helper Tool')
    sub = p.add_subparsers(dest='cmd')
    sub.add_parser('info')
    sub.add_parser('ip')
    d = sub.add_parser('disk'); d.add_argument('path', nargs='?', default='/')
    r = sub.add_parser('read-speed'); r.add_argument('--size', type=int, default=64)
    b = sub.add_parser('block-ip'); b.add_argument('ip')
    args = p.parse_args()
    if args.cmd == 'info': print_dict(system_info())
    elif args.cmd == 'ip': print(public_ip())
    elif args.cmd == 'disk': print_dict(disk_usage(args.path))
    elif args.cmd == 'read-speed': print(f'{read_speed(args.size)} MB/s')
    elif args.cmd == 'block-ip': print(block_ip(args.ip))
    else: p.print_help()
if __name__ == '__main__': main()
