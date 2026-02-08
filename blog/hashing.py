from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


class Hash:
    def hash_pwd(password: str) -> str:
        return pwd_context.hash(password)
    
    def verify(hashed_pwd, plain_pwd):
        return pwd_context.verify(plain_pwd, hashed_pwd)
