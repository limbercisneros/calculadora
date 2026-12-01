import ast
import operator
from decimal import Decimal, InvalidOperation


_BINARY_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


class ExpressionEvaluationError(ValueError):
    """Error lanzado cuando la expresión matemática no es válida o falla al evaluarse."""


def _eval_node(node: ast.AST) -> Decimal:
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return Decimal(str(node.value))

    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return _UNARY_OPS[type(node.op)](_eval_node(node.operand))

    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if type(node.op) in (ast.Div, ast.Mod) and right == 0:
            raise ExpressionEvaluationError('No se puede dividir entre cero.')
        return _BINARY_OPS[type(node.op)](left, right)

    raise ExpressionEvaluationError('Operación no permitida.')


def _format_decimal(value: Decimal) -> str:
    normalized = value.normalize()
    if normalized == normalized.to_integral():
        return str(normalized.quantize(Decimal('1')))
    return format(normalized, 'f').rstrip('0').rstrip('.')


def evaluate_expression(expression: str) -> str:
    """Evalúa de forma segura una expresión aritmética básica usando AST y Decimal."""
    cleaned = expression.strip()
    if not cleaned:
        raise ExpressionEvaluationError('La expresión está vacía.')

    try:
        tree = ast.parse(cleaned, mode='eval')
        result = _eval_node(tree)
    except ExpressionEvaluationError:
        raise
    except (SyntaxError, InvalidOperation, ArithmeticError, ValueError) as exc:
        raise ExpressionEvaluationError('Expresión inválida.') from exc

    return _format_decimal(result)
