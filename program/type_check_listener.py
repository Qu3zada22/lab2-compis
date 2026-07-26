from SimpleLangListener import SimpleLangListener
from SimpleLangParser import SimpleLangParser
from custom_types import IntType, FloatType, StringType, BoolType

class TypeCheckListener(SimpleLangListener):

  def __init__(self):
    self.errors = []
    self.types = {}

  def enterMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    pass

  def exitMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    if not self.is_valid_arithmetic_operation(left_type, right_type):
      self.errors.append(f"Unsupported operand types for * or /: {left_type} and {right_type}")
    self.types[ctx] = FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()

  def enterAddSub(self, ctx: SimpleLangParser.AddSubContext):
    pass

  def exitAddSub(self, ctx: SimpleLangParser.AddSubContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    if not self.is_valid_arithmetic_operation(left_type, right_type):
      self.errors.append(f"Unsupported operand types for + or -: {left_type} and {right_type}")
    self.types[ctx] = FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()

  def enterMod(self, ctx: SimpleLangParser.ModContext):
    pass

  def exitMod(self, ctx: SimpleLangParser.ModContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    # Conflicto de tipo #1: el modulo solo esta definido entre enteros.
    if not (isinstance(left_type, IntType) and isinstance(right_type, IntType)):
      self.errors.append(
        f"Unsupported operand types for %: {left_type} and {right_type} (both operands must be int)"
      )
    self.types[ctx] = IntType()

  def enterCompare(self, ctx: SimpleLangParser.CompareContext):
    pass

  def exitCompare(self, ctx: SimpleLangParser.CompareContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    op = ctx.op.text

    if op in ('==', '!='):
      # Conflicto de tipo #2: la igualdad solo tiene sentido entre valores
      # de la misma "categoria" (numero con numero, string con string, bool con bool).
      if not self.is_valid_equality(left_type, right_type):
        self.errors.append(f"Unsupported operand types for {op}: {left_type} and {right_type}")
    else:
      # Conflicto de tipo #3: los operadores de orden (<, >, <=, >=) solo
      # estan definidos para tipos numericos.
      if not (isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType))):
        self.errors.append(
          f"Unsupported operand types for {op}: {left_type} and {right_type} (ordering only defined for numeric types)"
        )
    self.types[ctx] = BoolType()

  def enterInt(self, ctx: SimpleLangParser.IntContext):
    self.types[ctx] = IntType()

  def enterFloat(self, ctx: SimpleLangParser.FloatContext):
    self.types[ctx] = FloatType()

  def enterString(self, ctx: SimpleLangParser.StringContext):
    self.types[ctx] = StringType()

  def enterBool(self, ctx: SimpleLangParser.BoolContext):
    self.types[ctx] = BoolType()

  def enterParens(self, ctx: SimpleLangParser.ParensContext):
    pass

  def exitParens(self, ctx: SimpleLangParser.ParensContext):
    self.types[ctx] = self.types[ctx.expr()]

  def is_valid_arithmetic_operation(self, left_type, right_type):
    if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
      return True
    return False

  def is_valid_equality(self, left_type, right_type):
    numeric = isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType))
    same_string = isinstance(left_type, StringType) and isinstance(right_type, StringType)
    same_bool = isinstance(left_type, BoolType) and isinstance(right_type, BoolType)
    return numeric or same_string or same_bool
