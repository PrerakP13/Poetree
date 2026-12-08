from poetree_error import PoetreeError

class Poem:

    """The poem being written while the program runs."""
    def __init__(self):
        self.title = ""
        self.form = None
        self.theme = None
        self.mood = None
        self.stanzas = []
        self.current_stanza = None

    
    def set_once(self, field, value, line):
        """Set form/theme/mood, but only once per poem."""
        if getattr(self, field) is not None:
            raise PoetreeError(f"only one {field} allowed", line)
        setattr(self, field, value)

    def lines(self):
        """Every line of the poem, in order, across all stanzas."""
        return [text for stanza in self.stanzas for text in stanza]