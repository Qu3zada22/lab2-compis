from SimpleLangParser import SimpleLangParser
from SimpleLangVisitor import SimpleLangVisitor
from custom_types import IntType, FloatType, StringType, BoolType

class TypeCheckVisitor(SimpleLangVisitor):

  def visitMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
        return FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()
    else:
        raise TypeError("Unsupported operand types for * or /: {} and {}".format(left_type, right_type))

  def visitAddSub(self, ctx: SimpleLangParser.AddSubContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
        return FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()
    else:
        raise TypeError("Unsupported operand types for + or -: {} and {}".format(left_type, right_type))

  def visitMod(self, ctx: SimpleLangParser.ModContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    # Conflicto de tipo #1: el modulo solo esta definido entre enteros.
    # Ni floats ni strings ni bools son operandos validos para "%".
    if isinstance(left_type, IntType) and isinstance(right_type, IntType):
        return IntType()
    else:
        raise TypeError(
            "Unsupported operand types for %: {} and {} (both operands must be int)".format(left_type, right_type)
        )

  def visitCompare(self, ctx: SimpleLangParser.CompareContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))
    op = ctx.op.text

    if op in ('==', '!='):
        # Conflicto de tipo #2: la igualdad solo tiene sentido entre valores
        # de la misma "categoria" (numero con numero, string con string, bool con bool).
        if self.is_valid_equality(left_type, right_type):
            return BoolType()
        else:
            raise TypeError("Unsupported operand types for {}: {} and {}".format(op, left_type, right_type))
    else:
        # Conflicto de tipo #3: los operadores de orden (<, >, <=, >=) solo
        # estan definidos para tipos numericos; no hay un orden natural para
        # strings ni booleanos en este lenguaje.
        if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
            return BoolType()
        else:
            raise TypeError(
                "Unsupported operand types for {}: {} and {} (ordering only defined for numeric types)".format(
                    op, left_type, right_type
                )
            )

  def is_valid_equality(self, left_type, right_type):
    numeric = isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType))
    same_string = isinstance(left_type, StringType) and isinstance(right_type, StringType)
    same_bool = isinstance(left_type, BoolType) and isinstance(right_type, BoolType)
    return numeric or same_string or same_bool

  def visitInt(self, ctx: SimpleLangParser.IntContext):
    return IntType()

  def visitFloat(self, ctx: SimpleLangParser.FloatContext):
    return FloatType()

  def visitString(self, ctx: SimpleLangParser.StringContext):
    return StringType()

  def visitBool(self, ctx: SimpleLangParser.BoolContext):
    return BoolType()

  def visitParens(self, ctx: SimpleLangParser.ParensContext):
    return self.visit(ctx.expr())
