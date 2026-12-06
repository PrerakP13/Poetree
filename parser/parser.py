from poetree_error import PoetreeError
from lexer.tokens_placeholder import Token, TokenType as T


class Parser:
    """Converts tokens into an AST."""

    def __init__(self, tokens):
        """Stores the tokens from the lexer."""
        self.tokens = tokens
        self.pos = 0

    def _current(self):
        """Returns the current token."""
        return self.tokens[self.pos]

    def _advance(self):
        """Moves to the next token and returns the previous one."""
        token = self._current()

        if token.type != T.END_OF_FILE:
            self.pos += 1

        return token

    def _check(self, kind):
        """Checks if the current token matches the expected type."""
        return self._current().type == kind

    def _match(self, *kinds):
        """Consumes a matching token and returns True if matched."""
        if self._current().type in kinds:
            self._advance()
            return True

        return False

    def _expect(self, kind, message):
        """Consumes the expected token or raises an error if it does not match."""
        if self._check(kind):
            return self._advance()

        raise PoetreeError(message, self._current().line)

    def _peek(self):
        """Allows us to see the next token without changing the current location."""
        return self.tokens[min(self.pos + 1, len(self.tokens) - 1)]

    def parse(self):
        """Parses a complete poem."""

        start = self._expect(T.POEM, "Expected poem")
        title = self._expect(T.STRING, "Expected poem title")
        body = self._block()
        self._expect(T.END_OF_FILE, "Expected end of file")

        poem = ("PoemNode", title.text, body, start.line)
        return ("ProgramNode", poem, start.line)

    def _block(self):
        """Parses statements between braces."""
        start = self._expect(T.LBRACE, "Expected '{'")
        statements = []

        while not self._check(T.RBRACE) and not self._check(T.END_OF_FILE):
            statements.append(self._statement())

        self._expect(T.RBRACE, "Expected '}'")
        return ("BlockNode", statements, start.line)

    def _statement(self):
        """Identifies the statement type."""
        if self._check(T.SPEAK):
            return self._speak()
        if self._check(T.LET):
            return self._variable_decl()
        if self._check(T.IDENTIFIER) and self._peek().type == T.EQUALS:
            return self._assignment()
        if self._check(T.WHEN):
            return self._if_stmt()
        if self._check(T.REFRAIN):
            return self._while_stmt()
        if self._check(T.VERSE):
            return self._function_decl()
        if self._check(T.ECHO):
            return self._return_stmt()
        if self._check(T.FORM):
            return self._form()
        if self._check(T.THEME):
            return self._theme()
        if self._check(T.MOOD):
            return self._mood()
        if self._check(T.STANZA):
            return self._stanza()
        if self._check(T.LINE):
            return self._line()
        if self._check(T.RECITE):
            return self._recite()
        if self._check(T.CHECK):
            return self._check_poem()

        # An expression can also be a statement.
        start = self._current()
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("ExpressionStmtNode", value, start.line)

    def _speak(self):
        """Parses a speak statement."""
        start = self._expect(T.SPEAK, "Expected speak")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("SpeakNode", value, start.line)

    def _variable_decl(self):
        """Parses a variable declaration."""
        start = self._expect(T.LET, "Expected let")
        name = self._expect(T.IDENTIFIER, "Expected variable name")
        self._expect(T.EQUALS, "Expected '='")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("VariableDeclNode", name.text, value, start.line)

    def _assignment(self):
        """Parses a variable assignment."""
        name = self._expect(T.IDENTIFIER, "Expected variable name")
        self._expect(T.EQUALS, "Expected '='")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("AssignmentNode", name.text, value, name.line)

    def _if_stmt(self):
        """Parses when and otherwise."""
        start = self._expect(T.WHEN, "Expected when")
        condition = self._expression()
        body = self._block()
        branches = [(condition, body)]
        fallback = None

        # Store each otherwise when branch.
        while self._match(T.OTHERWISE):
            if self._match(T.WHEN):
                condition = self._expression()
                body = self._block()
                branches.append((condition, body))
            else:
                fallback = self._block()
                break

        return ("IfNode", branches, fallback, start.line)
    def _while_stmt(self):
        """Parses a refrain while loop."""
        start = self._expect(T.REFRAIN, "Expected refrain")
        self._expect(T.WHILE, "Expected while")
        condition = self._expression()
        body = self._block()
        return ("WhileNode", condition, body, start.line)

    def _function_decl(self):
        """Parses a function declaration."""
        start = self._expect(T.VERSE, "Expected verse")
        name = self._expect(T.IDENTIFIER, "Expected function name")
        self._expect(T.LPAREN, "Expected '('")
        params = []

        if not self._check(T.RPAREN):
            params.append(self._expect(T.IDENTIFIER, "Expected parameter").text)
            while self._match(T.COMMA):
                params.append(self._expect(T.IDENTIFIER, "Expected parameter").text)

        self._expect(T.RPAREN, "Expected ')'")
        body = self._block()
        return ("FunctionDeclNode", name.text, params, body, start.line)

    def _return_stmt(self):
        """Parses an echo statement."""
        start = self._expect(T.ECHO, "Expected echo")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("ReturnNode", value, start.line)

    def _form(self):
        """Parses the poem form."""
        start = self._expect(T.FORM, "Expected form")
        if self._current().type not in (T.HAIKU, T.COUPLET, T.LIMERICK, T.SONNET, T.FREE):
            raise PoetreeError("Expected a valid poem form", self._current().line)
        form = self._advance()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("FormNode", form.text, start.line)

    def _theme(self):
        """Parses the poem theme."""
        start = self._expect(T.THEME, "Expected theme")
        theme = self._expect(T.IDENTIFIER, "Expected theme name")
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("ThemeNode", theme.text, start.line)

    def _mood(self):
        """Parses the poem mood."""
        start = self._expect(T.MOOD, "Expected mood")
        if self._current().type not in (T.CALM, T.LOUD, T.QUIET):
            raise PoetreeError("Expected a valid mood", self._current().line)
        mood = self._advance()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("MoodNode", mood.text, start.line)

    def _stanza(self):
        """Parses a stanza."""
        start = self._expect(T.STANZA, "Expected stanza")
        body = self._block()
        return ("StanzaNode", body, start.line)

    def _line(self):
        """Parses a poem line."""
        start = self._expect(T.LINE, "Expected line")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("LineNode", value, start.line)

    def _recite(self):
        """Parses a recite statement."""
        start = self._expect(T.RECITE, "Expected recite")
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("ReciteNode", start.line)

    def _check_poem(self):
        """Parses a poem check statement."""
        start = self._expect(T.CHECK, "Expected check")
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ("CheckNode", start.line)

    # Expressions go from lowest to highest precedence.
    def _expression(self):
        """Starts parsing an expression."""
        return self._logical_or()

    def _logical_or(self):
        """Parses or."""
        left = self._logical_and()
        while self._check(T.OR):
            op = self._advance()
            right = self._logical_and()
            left = ("BinaryOpNode", left, op.text, right, op.line)
        return left

    def _logical_and(self):
        """Parses and."""
        left = self._equality()
        while self._check(T.AND):
            op = self._advance()
            right = self._equality()
            left = ("BinaryOpNode", left, op.text, right, op.line)
        return left

    def _equality(self):
        """Parses == and !=."""
        left = self._comparison()
        while self._current().type in (T.EQUAL_EQUAL, T.BANG_EQUAL):
            op = self._advance()
            right = self._comparison()
            left = ("BinaryOpNode", left, op.text, right, op.line)
        return left

    def _comparison(self):
        """Parses comparison operators."""
        left = self._term()
        while self._current().type in (T.LESS, T.LESS_EQUAL, T.GREATER, T.GREATER_EQUAL):
            op = self._advance()
            right = self._term()
            left = ("BinaryOpNode", left, op.text, right, op.line)
        return left

    def _term(self):
        """Parses addition and subtraction."""
        left = self._factor()
        while self._current().type in (T.PLUS, T.MINUS):
            op = self._advance()
            right = self._factor()
            left = ("BinaryOpNode", left, op.text, right, op.line)
        return left

    def _factor(self):
        """Parses multiplication, division and modulus."""
        left = self._unary()
        while self._current().type in (T.STAR, T.SLASH, T.PERCENT):
            op = self._advance()
            right = self._unary()
            left = ("BinaryOpNode", left, op.text, right, op.line)
        return left

    def _unary(self):
        """Parses unary minus and not."""
        if self._current().type in (T.MINUS, T.NOT):
            op = self._advance()
            value = self._unary()
            return ("UnaryOpNode", op.text, value, op.line)
        return self._postfix()

    def _postfix(self):
        """Parses character indexing."""
        value = self._primary()
        while self._check(T.LBRACKET):
            start = self._advance()
            index = self._expression()
            self._expect(T.RBRACKET, "Expected ']'")
            value = ("CharAccessNode", value, index, start.line)
        return value

    def _primary(self):
        """Parses values, function calls and parentheses. Raises an error if no value matches."""
        token = self._current()

        if self._match(T.INTEGER):
            try:
                value = int(token.text)
            except ValueError:
                raise PoetreeError("Invalid integer", token.line) from None
            return ("IntegerNode", value, token.line)

        if self._match(T.STRING):
            return ("StringNode", token.text, token.line)

        if self._match(T.INSPIRE):
            return ("BooleanNode", True, token.line)

        if self._match(T.SILENT):
            return ("BooleanNode", False, token.line)

        if self._match(T.IDENTIFIER):
            # A name followed by '(' is a function call.
            if self._match(T.LPAREN):
                args = []
                if not self._check(T.RPAREN):
                    args.append(self._expression())
                    while self._match(T.COMMA):
                        args.append(self._expression())
                self._expect(T.RPAREN, "Expected ')'")
                return ("FunctionCallNode", token.text, args, token.line)
            return ("VariableNode", token.text, token.line)

        if self._match(T.LPAREN):
            value = self._expression()
            self._expect(T.RPAREN, "Expected ')'")
            return value

        raise PoetreeError("Expected a value", token.line)

