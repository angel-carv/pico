import subprocess

for i in range(1,40):
    payload = b"A" * i 
    result = subprocess.run(
        ["./vuln"],
        input=payload,
        capture_output=True
    )
    print(i, f",{"A" * i}->", result.returncode, result.stdout.decode().strip()[:40])