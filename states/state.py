from aiogram.fsm.state import State, StatesGroup


class LeadState(StatesGroup):
    savol_1 = State()   # Daromad bor/yo'q
    savol_2 = State()   # Vaqt
    savol_3 = State()   # Maqsad


class PaymentState(StatesGroup):
    chek_kutish = State()   # Chek rasmi kutilmoqda