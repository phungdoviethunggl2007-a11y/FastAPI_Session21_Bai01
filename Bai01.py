import bcrypt

def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


password = "Rikkei@123"

hashed_password = hash_password(password)

print("Hashed Password:")
print(hashed_password)

print("Kiểm tra mật khẩu đúng:")
print(verify_password("Rikkei@123", hashed_password))

print("Kiểm tra mật khẩu sai:")
print(verify_password("Rikkei@456", hashed_password))