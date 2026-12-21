from fastapi import FastAPI
from app.core.exception_handlers import ExceptionHandlers
from app.routers.accountRouter import router as account_router
from app.routers.assignmentRouter import router as assignment_router
from app.routers.transactionRouter import router as transaction_router
from app.routers.userRouter import router as user_router

app = FastAPI()
ExceptionHandlers().register(app)
app.include_router(user_router, prefix='/api/v1')
app.include_router(assignment_router, prefix='/api/v1')
app.include_router(account_router, prefix='/api/v1')
app.include_router(transaction_router, prefix='/api/v1')

@app.get("/")
def main():
    return {"message": "Hello World"}
