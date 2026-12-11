from AST.statements.expression_stmt_node import ExpressionStmtNode
from AST.statements.function_decl_node import FunctionDeclNode
from AST.statements.if_node import IfNode
from AST.statements.return_node import ReturnNode
from AST.statements.variable_decl_node import VariableDeclNode
from poetree_error import PoetreeError
from AST.poetry.mood_node import MoodNode
from AST.poetry.line_node import LineNode
from AST.poetry.theme_node import ThemeNode
from AST.poetry.stanza_node import StanzaNode
from AST.poetry.form_node import FormNode

from lexer.token import Token
from lexer.token import TokenType as T

from AST.statements.program_node import ProgramNode
from AST.statements.poem_node import PoemNode
from AST.statements.block_node import BlockNode
from AST.statements.speak_node import SpeakNode
from AST.statements.assignment_node import AssignmentNode
from AST.expressions.integer_node import IntegerNode
from AST.expressions.string_node import StringNode
from AST.expressions.boolean_node import BooleanNode
from AST.expressions.variable_node import VariableNode
from AST.expressions.binary_op_node import BinaryOpNode
from AST.expressions.unary_op_node import UnaryOpNode
from AST.expressions.char_access_node import CharAccessNode
from AST.expressions.function_call_node import FunctionCallNode
from AST.statements.while_node import WhileNode
from AST.poetry.line_node import LineNode
from AST.poetry.recite_node import ReciteNode
from AST.poetry.check_node import CheckNode
from AST.poetry.form_node import FormNode
from AST.statements.return_node import ReturnNode


class Parser:
    """
    Converts tokens into an AST.
    """

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def _current(self):
        return self.tokens[self.pos]

    def _advance(self):
        token = self._current()

        if token.type != T.END_OF_FILE:
            self.pos += 1

        return token

    def _check(self, kind):
        return self._current().type == kind

    def _match(self, *kinds):

        if self._current().type in kinds:
            self._advance()
            return True

        return False

    def _expect(self, kind, message):

        if self._check(kind):
            return self._advance()

        raise PoetreeError(
            message,
            self._current().line
        )

    def _function_decl(self):
        """
        Parses a verse declaration.
        """

        start = self._expect(
            T.VERSE,
            "Expected verse"
        )

        name = self._expect(
            T.IDENTIFIER,
            "Expected function name"
        )

        self._expect(
            T.LPAREN,
            "Expected '('"
        )

        params = []

        if not self._check(T.RPAREN):

            param = self._expect(
                T.IDENTIFIER,
                "Expected parameter"
            )

            params.append(param.text)

            while self._match(T.COMMA):
                param = self._expect(
                    T.IDENTIFIER,
                    "Expected parameter"
                )

                params.append(param.text)

        self._expect(
            T.RPAREN,
            "Expected ')'"
        )

        body = self._block()

        return FunctionDeclNode(
            name.text,
            params,
            body,
            start.line
        )

    def _return_stmt(self):
        """
        Parses an echo statement.
        """

        start = self._expect(
            T.ECHO,
            "Expected echo"
        )

        value = self._expression()

        self._expect(
            T.SEMICOLON,
            "Expected ';' after statement"
        )

        return ReturnNode(
            value,
            start.line
        )


    def _assignment(self):

        name = self._expect(
            T.IDENTIFIER,
            "Expected variable name"
        )

        self._expect(
            T.EQUALS,
            "Expected '='"
        )

        value = self._expression()

        self._expect(
            T.SEMICOLON,
            "Expected ';' after statement"
        )

        return AssignmentNode(
            name.text,
            value,
            name.line
        )

    def _peek(self):

        return self.tokens[
            min(
                self.pos + 1,
                len(self.tokens) - 1
            )
        ]

    def _while_stmt(self):

        start = self._expect(
            T.REFRAIN,
            "Expected refrain"
        )

        self._expect(
            T.WHILE,
            "Expected while"
        )

        condition = self._expression()

        body = self._block()

        return WhileNode(
            condition,
            body,
            start.line
        )
    

    # ==================================================
    # PROGRAM
    # ==================================================

    def parse(self):

        start = self._expect(
            T.POEM,
            "Expected poem"
        )

        title = self._expect(
            T.STRING,
            "Expected poem title"
        )

        body = self._block()

        self._expect(
            T.END_OF_FILE,
            "Expected end of file"
        )

        poem = PoemNode(
            title.text,
            body,
            start.line
        )

        return ProgramNode(
            poem,
            start.line
        )

    def _variable_decl(self):

        start = self._expect(
            T.LET,
            "Expected let"
        )

        name = self._expect(
            T.IDENTIFIER,
            "Expected variable name"
        )

        self._expect(
            T.EQUALS,
            "Expected '='"
        )

        value = self._expression()

        self._expect(
            T.SEMICOLON,
            "Expected ';' after statement"
        )

        return VariableDeclNode(
            name.text,
            value,
            start.line
        )

    # ==================================================
    # BLOCK
    # ==================================================

    def _block(self):

        start = self._expect(
            T.LBRACE,
            "Expected '{'"
        )

        statements = []

        while (
            not self._check(T.RBRACE)
            and
            not self._check(T.END_OF_FILE)
        ):

            statements.append(
                self._statement()
            )

        self._expect(
            T.RBRACE,
            "Expected '}'"
        )

        return BlockNode(
            statements,
            start.line
        )

    # ==================================================
    # STATEMENTS
    # ==================================================

    def _statement(self):

        if self._check(T.SPEAK):
            return self._speak()

        if self._check(T.LET):
            return self._variable_decl()

        if (
                self._check(T.IDENTIFIER)
                and
                self._peek().type == T.EQUALS
        ):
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



        value = self._expression()

        self._expect(
            T.SEMICOLON,
            "Expected ';' after statement"
        )

        return ExpressionStmtNode(
            value,
            self._current().line
        )


    def _speak(self):

        start = self._expect(
            T.SPEAK,
            "Expected speak"
        )

        value = self._expression()

        self._expect(
            T.SEMICOLON,
            "Expected ';'"
        )

        return SpeakNode(
            value,
            start.line
        )
    def _theme(self):
        """Parses a theme statement"""

        start = self._expect(T.THEME, "Expected theme")
        name = self._expect(T.IDENTIFIER, "Expected theme name ")
        self._expect(T.SEMICOLON,"Expected ';'")

        return ThemeNode(name.text, start.line)


    def _if_stmt(self):

        start = self._expect(
            T.WHEN,
            "Expected when"
        )

        condition = self._expression()

        body = self._block()

        branches = [
            (condition, body)
        ]

        fallback = None

        while self._match(T.OTHERWISE):

            if self._match(T.WHEN):

                condition = self._expression()

                body = self._block()

                branches.append(
                    (condition, body)
                )

            else:

                fallback = self._block()

                break

        return IfNode(
            branches,
            fallback,
            start.line
        )
    
    def _return_stmt(self):
        """Parses an echo statement."""
        start = self._expect(T.ECHO, "Expected echo")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';' after statement")
        return ReturnNode(value, start.line)


    def _mood(self):
        """Parses a mood statement"""

        start = self._expect(T.MOOD, "Expected mood")

        if self._current().type not in (T.CALM, T.LOUD, T.QUIET):
            raise PoetreeError("Expected calm, loud or quiet", self._current().line)

        mood = self._advance()
        self._expect(T.SEMICOLON, "Expected ';'")

        return MoodNode(mood.text, start.line)

    def _line(self):
        """Parses a line statement"""

        start = self._expect(T.LINE, "Expected line")
        value = self._expression()
        self._expect(T.SEMICOLON, "Expected ';'")

        return LineNode(value, start.line)

    def _stanza(self):
        """Parses a stanza"""

        start = self._expect(T.STANZA, "Expected a stanza")
        body = self._block()

        return StanzaNode(body, start.line)
    
    def _recite(self):
        """Parses a recite statement"""

        start = self._expect(T.RECITE, "Expected recite")
        self._expect(T.SEMICOLON, "Expected ';'")

        return ReciteNode(start.line)

    def _form(self):
        """Parses a form statement"""

        start = self._expect(T.FORM, "Expected form")

        if self._current().type not in (
            T.HAIKU, T.COUPLET, T.LIMERICK, T.SONNET, T.FREE
        ):
            raise PoetreeError("Expected a valid poem form", self._current().line)

        form = self._advance()
        self._expect(T.SEMICOLON, "Expected ';'")

        return FormNode(form.text, start.line)


    def _check_poem(self):
        """Parses a check statement"""

        start = self._expect(T.CHECK, "Expected check")
        self._expect(T.SEMICOLON, "Expected ';'")

        return CheckNode(start.line)

    def _form(self):
        """Parses a form statement"""

        start = self._expect(T.FORM, "Expected form")

        if self._current().type not in (T.HAIKU, T.COUPLET, T.LIMERICK,
                                        T.SONNET, T.FREE):
            raise PoetreeError("Expected haiku, couplet, limerick, sonnet "
                               "or free", self._current().line)

        form = self._advance()
        self._expect(T.SEMICOLON, "Expected ';'")

        return FormNode(form.text, start.line)

    def _recite(self):
        """Parses a recite statement"""

        start = self._expect(T.RECITE, "Expected recite")
        self._expect(T.SEMICOLON, "Expected ';'")

        return ReciteNode(start.line)

    def _check_poem(self):
        """Parses a check statement"""

        start = self._expect(T.CHECK, "Expected check")
        self._expect(T.SEMICOLON, "Expected ';'")

        return CheckNode(start.line)


    # ==================================================
    # EXPRESSIONS
    # ==================================================

    def _expression(self):
        return self._logical_or()

    def _logical_or(self):

        left = self._logical_and()

        while self._check(T.OR):

            op = self._advance()

            right = self._logical_and()

            left = BinaryOpNode(
                left,
                op,
                right
            )

        return left

    def _logical_and(self):

        left = self._equality()

        while self._check(T.AND):

            op = self._advance()

            right = self._equality()

            left = BinaryOpNode(
                left,
                op,
                right
            )

        return left

    def _equality(self):

        left = self._comparison()

        while self._current().type in (
            T.EQUAL_EQUAL,
            T.BANG_EQUAL
        ):

            op = self._advance()

            right = self._comparison()

            left = BinaryOpNode(
                left,
                op,
                right
            )

        return left

    def _comparison(self):

        left = self._term()

        while self._current().type in (
            T.LESS,
            T.LESS_EQUAL,
            T.GREATER,
            T.GREATER_EQUAL
        ):

            op = self._advance()

            right = self._term()

            left = BinaryOpNode(
                left,
                op,
                right
            )

        return left

    def _term(self):

        left = self._factor()

        while self._current().type in (
            T.PLUS,
            T.MINUS
        ):

            op = self._advance()

            right = self._factor()

            left = BinaryOpNode(
                left,
                op,
                right
            )

        return left

    def _factor(self):

        left = self._unary()

        while self._current().type in (
            T.STAR,
            T.SLASH,
            T.PERCENT
        ):

            op = self._advance()

            right = self._unary()

            left = BinaryOpNode(
                left,
                op,
                right
            )

        return left

    def _unary(self):

        if self._current().type in (
            T.MINUS,
            T.NOT
        ):

            op = self._advance()

            value = self._unary()

            return UnaryOpNode(
                op,
                value
            )

        return self._postfix()

    def _postfix(self):

        value = self._primary()

        while self._check(T.LBRACKET):

            start = self._advance()

            index = self._expression()

            self._expect(
                T.RBRACKET,
                "Expected ']'"
            )

            value = CharAccessNode(
                value,
                index,
                start.line
            )

        return value

    def _primary(self):

        token = self._current()

        if self._match(T.INTEGER):
            return IntegerNode(
                int(token.text)
            )

        if self._match(T.STRING):
            return StringNode(
                token.text
            )

        if self._match(T.INSPIRE):
            return BooleanNode(True)

        if self._match(T.SILENT):
            return BooleanNode(False)

        if self._match(T.IDENTIFIER):

            if self._match(T.LPAREN):

                args = []

                if not self._check(T.RPAREN):

                    args.append(
                        self._expression()
                    )

                    while self._match(T.COMMA):
                        args.append(
                            self._expression()
                        )

                self._expect(
                    T.RPAREN,
                    "Expected ')'"
                )

                return FunctionCallNode(
                    token,
                    args
                )

            return VariableNode(
                token
            )

        if self._match(T.LPAREN):

            value = self._expression()

            self._expect(
                T.RPAREN,
                "Expected ')'"
            )

            return value

        

        raise PoetreeError(
            "Expected a value",
            token.line
        )