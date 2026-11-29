# Buffer Overflow 0 — CTF Writeup

**Flag:** `academy{ov3rfl0ws_ar3nt_that_bad_eb3cbdf1}`
**Target:** `nc xebec.cylabacademy.net 19529`
**Category:** Binary exploitation / stack buffer overflow
**Date solved:** 2026-11-29

## TL;DR
Overflowed a 16-byte stack buffer to corrupt the return address, crashing the
program on return. The author wired a SIGSEGV handler that prints the flag on
crash — so **triggering any crash = win**. Winning input: 20+ bytes of junk.

## The vulnerability
```c
void vuln(char *input){
  char buf2[16];        // 16-byte buffer
  strcpy(buf2, input);  // NO bounds check -> overflow
}
```
`strcpy` copies until it hits a null byte, with no idea how big `buf2` is.
Input longer than 16 bytes spills past the buffer into adjacent stack data.

## Why it leaks the flag (the trap)
```c
void sigsegv_handler(int sig){ printf("%s\n", flag); fflush(stdout); exit(1); }
...
signal(SIGSEGV, sigsegv_handler);  // on segfault, run handler instead of dying
```
- Normally a segfault kills the program (default SIGSEGV = terminate, rc -11).
- Here `signal()` overrides that: on crash, the handler prints the global `flag[]`.
- So the exploit = **cause a crash**, not aim it. Intro-level.

## Stack layout (why offset 20)
