from poetree_error import PoetreeError
class Poem:
    def __init__(self):
        self.title = ""
        self.form = None #means free
        self.theme = None
        self.mood = None #means calm
        self.stanzas = []  #each one is a lsit of strings
        self.current = None #stanza being written or none

    def set_once(self, field, value, line):
        if getattr(self, field) is not None:
            raise PoetreeError(f"only one {field} allowed", line)
        setattr(self, field, value)

    def lines(self):
        return [text for stanza in self.stanzas for text in stanza]