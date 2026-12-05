class ReturnSignal(Exception):
    """Raised by echo; FunctionCallNode catches it. The value is args[0]."""