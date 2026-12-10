import subprocess as subp
import sys

def release_build():
    pass

def debug_build():
    exec_result = subp.run(["odin", "build", "./src", "-out:hard-time", "-o:none", "-debug", "-vet", "-vet-tabs", "-strict-style"])
    if exec_result.returncode != 0:
        print(f"\n^ BUILD ERROR ^\n")
        print(exec_result.stdout, exec_result.stderr)
        return

def run():
    exec_result = subp.run(["odin", "run", "./src"])
    if exec_result.returncode != 0:
        print(f"\n^ BUILD ERROR ^\n")
        print(exec_result.stdout, exec_result.stderr)
        return

def main():
    if len(sys.argv) == 1:
        debug_build()
        return
    match sys.argv[1]:
        case "debug":
            debug_build()
        case "release":
            release_build()
        case "run":
            run()
        case _:
            debug_build()

main()