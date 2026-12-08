from dataclasses import dataclass

from AST.node import Node

# How each mood changes the printed lines, calm or no mood
STYLES = {"loud": str.upper, "quiet": str.lower}


@dataclass
class ReciteNode(Node):
    line: int

    def evaluate(self, environment):
        poem = environment.poem
        style = STYLES.get(poem.mood, str)
        heading = poem.title
        if poem.theme is not None:
            heading += f" (theme: {poem.theme})"
        print(heading)
        for stanza in poem.stanzas:
            print()
            for text in stanza:
                print(style(text))