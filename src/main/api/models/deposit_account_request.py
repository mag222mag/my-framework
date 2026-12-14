from src.main.api.models.base_model import BaseModel


class DepositAccountRequest(BaseModel):
    amount: float
    accountId: int

