from poetree_error import PoetreeError
from lexer.tokens_placeholder import Token, TokenType as T



class Parser:
    """ converts tokens into AST. """

    def __init__(self, tokens):
        """stores the tokens """
        self.tokens = tokens 
        self.pos = 0

    def _current(self):
        """Returns the current token"""
        return self.tokens[self.pos]

    def _advance(self):
        """Moves to the next token"""
        token = self._current()

        if token.type != T.END_OF_FILE:
            self.pos +=1 

        return token

    def _check(self, kind):
        """checks the current token type.
            :- kind expected token type
            :- return true if matched"""
        return self._current().type == kind 

    def _match(self, *kinds):
        """Consumes a matching token.
            :- accepted token types
            :- returns True if matched"""
        if self._current().type in kinds:
            self._advance()
            return True 

        return False

    def _expect(self, kind, message):
        """ Requires a token.
        :- Expected token type
        :- message Error message 
        :- return consumed token 
        :- throws poetreeError if the token does not match 
        """
        if self._check(kind):
            return self._advance()

        raise PoetreeError(message, self._current().line)

    def _peek(self):
        """allows to see the next token without changing the current location.
        :- Next token or EOF"""
        return self.tokens[min(self.pos + 1, len(self.tokens) - 1)]