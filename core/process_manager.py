import os
import signal

def kill_process(pid):
    try:
        os.kill(pid, signal.SIGTERM)
        return True
    except Exception as e:
        return str(e)

def force_kill_process(pid):
    try:
        os.kill(pid, signal.SIGKILL)
        return True
    except Exception as e:
        return str(e)

def suspend_process(pid):
    try:
        os.kill(pid, signal.SIGSTOP)
        return True
    except Exception as e:
        return str(e)

def resume_process(pid):
    try:
        os.kill(pid, signal.SIGCONT)
        return True
    except Exception as e:
        return str(e)