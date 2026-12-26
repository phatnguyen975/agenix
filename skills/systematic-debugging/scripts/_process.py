"""Bound the lifetime of a probe and its attached child processes."""

import os
import signal
import subprocess
import sys
import time
from threading import Event
from typing import cast

if sys.platform == "win32":
    import ctypes as ct
    from ctypes.wintypes import BOOL, DWORD, HANDLE

    kernel = ct.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.argtypes = [ct.c_void_p, ct.c_wchar_p]
    kernel.CreateJobObjectW.restype = HANDLE
    kernel.OpenProcess.argtypes = [DWORD, BOOL, DWORD]
    kernel.OpenProcess.restype = HANDLE
    kernel.AssignProcessToJobObject.argtypes = [HANDLE, HANDLE]
    kernel.AssignProcessToJobObject.restype = BOOL
    kernel.TerminateJobObject.argtypes = [HANDLE, DWORD]
    kernel.TerminateJobObject.restype = BOOL
    kernel.CloseHandle.argtypes = [HANDLE]
    kernel.CloseHandle.restype = BOOL

    class WindowsJob:
        def __init__(self) -> None:
            self.handle: HANDLE = HANDLE(
                cast(int | None, kernel.CreateJobObjectW(None, None))
            )
            if not self.handle:
                raise ct.WinError(ct.get_last_error())

        def attach(self, pid: int) -> None:
            # The job needs only PROCESS_SET_QUOTA and PROCESS_TERMINATE.
            process = HANDLE(
                cast(int | None, kernel.OpenProcess(0x0100 | 0x0001, False, pid))
            )
            if not process:
                raise ct.WinError(ct.get_last_error())
            try:
                if not kernel.AssignProcessToJobObject(self.handle, process):
                    raise ct.WinError(ct.get_last_error())
            finally:
                if not kernel.CloseHandle(process):
                    raise ct.WinError(ct.get_last_error())

        def terminate(self) -> None:
            if not kernel.TerminateJobObject(self.handle, 1):
                raise ct.WinError(ct.get_last_error())

        def close(self) -> None:
            if not kernel.CloseHandle(self.handle):
                raise ct.WinError(ct.get_last_error())

    ProcessGroup = WindowsJob
else:

    class PosixGroup:
        def __init__(self) -> None:
            self.pid: int | None = None

        def attach(self, pid: int) -> None:
            self.pid = pid

        def terminate(self) -> None:
            if self.pid is not None:
                os.killpg(self.pid, signal.SIGKILL)

        def close(self) -> None:
            pass

    ProcessGroup = PosixGroup


def run_probe(
    command: str | list[str],
    cwd: str | None,
    timeout: float | None,
    *,
    stdout: int = subprocess.DEVNULL,
    env: dict[str, str] | None = None,
    cancel: Event | None = None,
) -> int | None:
    """Return the exit code or None on timeout or cancellation. Propagate launch errors."""
    if cancel is not None and cancel.is_set():
        return None
    group = ProcessGroup()
    try:
        proc = subprocess.Popen(
            command,
            cwd=cwd,
            env=env,
            stdout=stdout,
            stderr=subprocess.STDOUT,
            start_new_session=sys.platform != "win32",
        )
        try:
            try:
                group.attach(proc.pid)
            except OSError:
                # A short-lived command can exit before job assignment.
                if (code := proc.poll()) is not None:
                    return code
                raise
            deadline = (
                time.monotonic() + timeout if timeout is not None else float("inf")
            )
            while cancel is None or not cancel.is_set():
                remaining = deadline - time.monotonic()
                try:
                    return proc.wait(timeout=max(0.0, min(0.2, remaining)))
                except subprocess.TimeoutExpired:
                    if time.monotonic() >= deadline:
                        break
            return None
        finally:
            if proc.poll() is None:
                try:
                    group.terminate()
                finally:
                    proc.kill()
                    _ = proc.wait(timeout=5)
    finally:
        group.close()
