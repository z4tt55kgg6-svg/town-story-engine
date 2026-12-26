#!/usr/local/bin/python
"""Minimal `blender -b` launcher on top of the official bpy PyPI module."""
import os, runpy, sys
import bpy

args = sys.argv[1:]
own = args[:args.index("--")] if "--" in args else args
i = 0
while i < len(own):
    a = own[i]
    if a in ("-b", "--background"):
        pass
    elif a == "--factory-startup":
        bpy.ops.wm.read_factory_settings()
    elif a == "--python-expr":
        i += 1
        exec(compile(own[i], "<expr>", "exec"), {"__name__": "__main__"})
    elif a in ("-P", "--python"):
        i += 1
        path = os.path.abspath(own[i])
        code = compile(open(path, encoding="utf8").read(), path, "exec")
        exec(code, {"__name__": "__main__", "__file__": path})
    elif a in ("-v", "--version"):
        print("Blender", bpy.app.version_string)
    else:
        sys.exit("blender launcher: unsupported option %r" % a)
    i += 1
