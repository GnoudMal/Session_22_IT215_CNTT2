import bcrypt


def hash_password(plain_password: str) -> str:
    salt = bcrypt.gensalt()

    hash_pass = bcrypt.hashpw(plain_password.encode("utf-8"), salt)

    return hash_pass.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(

        plain_password.encode("utf-8"), hashed_password.encode("utf-8")
    )


# print(f"test 1: {hash_password("!Ducdeptrai")}")

# print(
#     f"test 2: {verify_password("!Ducdeptraitopserver","$2b$12$1HtVPdrAjpDQ8xZqnUPDw.uhuXc0KZjTxswvIKMAFmhrFU2cn4zd6")}"
# )
