VALID_LOGIN = {
    "username": "bob@example.com",
    "password": "10203040"
}

INVALID_LOGINS = [
    {
        "username": "",
        "password": "",
        "reason": "Both empty"
    },
    {
        "username": "bob@example.com",
        "password": "",
        "reason": "Empty password"
    },
    {
        "username": "",
        "password": "10203040",
        "reason": "Empty username"
    },
    {
        "username": "wrong@email.com",
        "password": "10203040",
        "reason": "Wrong username"
    },
    {
        "username": "bob@example.com",
        "password": "wrongpassword",
        "reason": "Wrong password"
    }
]