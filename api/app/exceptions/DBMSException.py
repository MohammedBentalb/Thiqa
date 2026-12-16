class DBMSException(Exception):
    status_code: int = 500
    code : str = 'DBMS_ERROR'
    message : str = 'Unexpected error'
    
    def __init__(self, message: str | None = None, details: dict | None = None):
        self.message = message or self.message
        self.details = details or {}
        super().__init__(self.message)
    