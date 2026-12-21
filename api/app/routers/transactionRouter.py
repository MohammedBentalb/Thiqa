from fastapi import APIRouter
from app.dependencies.services.get_transaction_service import TransactionServiceDep
from app.schemas.transactionSchemas import DepositCreate, DepositRead, WithdrawalCreate, WithdrawalRead

router = APIRouter(prefix='/transactions', tags=['transactions'])


@router.post('/deposits', response_model=DepositRead, status_code=201, summary='Deposit money into an account')
def create_deposit(body: DepositCreate, service: TransactionServiceDep):
    return service.create_deposit(body)


@router.post('/withdrawals', response_model=WithdrawalRead, status_code=201, summary='Withdraw money from an account')
def create_withdrawal(body: WithdrawalCreate, service: TransactionServiceDep):
    return service.create_withdrawal(body)
