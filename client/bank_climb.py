import socket
import sys

# 【新增】强制 Python 标准输入输出使用 UTF-8，防止 Windows 控制台输入中文报错或乱码
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stdin.reconfigure(encoding='utf-8')
    except AttributeError:
        pass # 兼容旧版 Python

HOST = '127.0.0.1'
PORT = 8888

def recv_response(sock):
    lines = []
    buf = b''
    while True:
        data = sock.recv(4096)
        if not data:
            break
        buf += data
        while b'\n' in buf:
            line, buf = buf.split(b'\n', 1)
            # 【修改】统一使用 UTF-8 解码，容错处理去掉多重猜测
            line_str = line.decode('utf-8', errors='replace').rstrip('\r')
            if line_str == '###END###':
                return '\n'.join(lines)
            lines.append(line_str)
    return '\n'.join(lines)

def send_cmd(sock, cmd):
    # 【修改】强制使用 UTF-8 编码发送，不再尝试 GBK
    data = cmd.encode('utf-8')
    sock.sendall(data + b'\n')
    resp = recv_response(sock)
    print(resp)
    print('-' * 50)

def main():
    with socket.create_connection((HOST, PORT)) as s:
        print("已连接服务器，输入命令（QUIT 退出）")
        print("示例：PING / REGADMIN|我的银行|admin|123456 / LOGIN|1|123456")
        print('-' * 50)
        while True:
            try:
                cmd = input('> ').strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not cmd:
                continue
            send_cmd(s, cmd)
            if cmd.upper() == 'QUIT':
                break

if __name__ == '__main__':
    main()
