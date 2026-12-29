"""Embed the Windows icon during packaging. The Blood window host loads group 1."""
import ctypes as c
import struct
from pathlib import Path
from ctypes import wintypes as w

kernel = c.WinDLL("kernel32", use_last_error=True)
begin = kernel.BeginUpdateResourceW
begin.argtypes = [w.LPCWSTR, w.BOOL]
begin.restype = w.HANDLE
update = kernel.UpdateResourceW
update.argtypes = [w.HANDLE, c.c_void_p, c.c_void_p, w.WORD, c.c_void_p, w.DWORD]
end = kernel.EndUpdateResourceW
end.argtypes = [w.HANDLE, w.BOOL]
sizes = (16, 20, 24, 32, 40, 48, 64, 128, 256)
group = struct.pack("<HHH", 0, 1, len(sizes))
target = Path(__file__).resolve().parents[1] / "VelaBlood.exe"
handle = begin(str(target), False)
if not handle:
    raise c.WinError(c.get_last_error())
try:
    for i, size in enumerate(sizes, 1):
        data = Path(__file__).with_name(f"{size}.png").read_bytes()
        if struct.unpack_from(">II", data, 16) != (size, size):
            raise ValueError(f"Invalid icon size {size}")
        group += struct.pack("<BBBBHHIH", size % 256, size % 256, 0, 0, 1, 32, len(data), i)
        if not update(handle, 3, i, 0, data, len(data)):
            raise c.WinError(c.get_last_error())
    if not update(handle, 14, 1, 0, group, len(group)):
        raise c.WinError(c.get_last_error())
except BaseException:
    end(handle, True)
    raise
if not end(handle, False):
    raise c.WinError(c.get_last_error())
