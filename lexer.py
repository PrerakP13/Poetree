##Turns Poetree source into tokens

##Lexer reads the program 1 char at a time from left to right and at each position looks
##at the currentchar to decide what kind of tokenh starts there, reads the whoile token then moves on.
##both whitespace and comments dont make a token
import string

from .poetree_error import PoetreeError
from .tokens_placeholder import Token, TokenType as T

##These are the reserved words and the token type each one produces
##The keywords are case sensitive
##If we want to rename one of the keywords this is the only place we have to chnage it
KEYWORDS = {
    "poem": T.POEM, "form": T.FORM, "theme": T.THEME, "mood": T.MOOD,
    "stanza": T.STANZA, "line": T.LINE, "recite": T.RECITE, "check": T.CHECK,
    "haiku": T.HAIKU, "couplet": T.COUPLET, "limerick": T.LIMERICK,
    "sonnet": T.SONNET, "free": T.FREE,
    "calm": T.CALM, "loud": T.LOUD, "quiet": T.QUIET,
    "let": T.LET, "speak": T.SPEAK, "when": T.WHEN, "otherwise": T.OTHERWISE,
    "refrain": T.REFRAIN, "while": T.WHILE, "verse": T.VERSE, "echo": T.ECHO,
    "and": T.AND, "or": T.OR, "not": T.NOT,
    "inspire": T.INSPIRE, "silent": T.SILENT,
}
##Operators and punctuation and there token types
## 2 char operators are listed and tried first
SYMBOLS = {
    "<=": T.LESS_EQUAL, ">=": T.GREATER_EQUAL,
    "==": T.EQUAL_EQUAL, "!=": T.BANG_EQUAL,
    "+": T.PLUS, "-": T.MINUS, "*": T.STAR, "/": T.SLASH, "%": T.PERCENT,
    "=": T.EQUALS, "<": T.LESS, ">": T.GREATER,
    "(": T.LPAREN, ")": T.RPAREN, "{": T.LBRACE, "}": T.RBRACE,
    "[": T.LBRACKET, "]": T.RBRACKET, ",": T.COMMA, ";": T.SEMICOLON,
}
##lists the characters that are allowed in each part of a word
LETTERS = set(string.ascii_letters)
DIGITS = set(string.digits)
WORD_CHARS = LETTERS | DIGITS | {"_"}
##Sometimes pdfs and docs insert invisible whitespaces that arent actually considered spaces which would mean 
## normally a lexer wouldnt pick on them being different so this makes it so that the lexer treats them as sapces 
## so that if we ever copy code from anther document it will still work
INVISIBLE = {"​", "‌", "‍", "⁠", "﻿"}


class Lexer:

    def __init__(self, source: str) -> None:
        self.src = source
        self.pos = 0
        self.line = 1

    def tokenize(self) -> list[Token]:
        tokens: list[Token] = []
        while self.pos < len(self.src):
            c = self.src[self.pos]
            if c == "\n":
                self.line += 1
                self.pos += 1
            elif c.isspace() or c in INVISIBLE:
                self.pos += 1
            elif self.src.startswith("//", self.pos):
                end = self.src.find("\n", self.pos)
                self.pos = len(self.src) if end == -1 else end
            elif c in DIGITS:
                tokens.append(Token(T.INTEGER, self._take(DIGITS), self.line))
            elif c in LETTERS:
                word = self._take(WORD_CHARS)
                kind = KEYWORDS.get(word, T.IDENTIFIER)
                tokens.append(Token(kind, word, self.line))
            elif c == '"':
                tokens.append(self._read_string())
            else:
                tokens.append(self._read_symbol())
        tokens.append(Token(T.END_OF_FILE, "", self.line))
        return tokens

    def _take(self, allowed: set[str]) -> str:
        start = self.pos
        while self.pos < len(self.src) and self.src[self.pos] in allowed:
            self.pos += 1
        return self.src[start:self.pos]

    def _read_string(self) -> Token:
        end = self.pos + 1
        while end < len(self.src) and self.src[end] not in '"\n':
            end += 1
        if end == len(self.src) or self.src[end] == "\n":
            raise PoetreeError("String is missing its closing quote", self.line)
        text = self.src[self.pos + 1:end]
        self.pos = end + 1
        return Token(T.STRING, text, self.line)

    def _read_symbol(self) -> Token:
        for size in (2, 1):
            text = self.src[self.pos:self.pos + size]
            if text in SYMBOLS:
                self.pos += size
                return Token(SYMBOLS[text], text, self.line)
        c = self.src[self.pos]
        hint = " (did you mean '!='?)" if c == "!" else ""
        raise PoetreeError(f"Unexpected character '{c}'{hint}", self.line)