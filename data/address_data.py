VALID_ADDRESS = {
    "fullname": "Siddharth Xavier",
    "address1": "Alexanderplatz 1",
    "address2": "Apartment 5",
    "city": "Berlin",
    "state": "Berlin",
    "zipcode": "10178",
    "country": "Germany"
}

INVALID_ADDRESSES = [

    {
        "fullname": "",
        "address1": "",
        "city": "",
        "state": "",
        "zipcode": "",
        "country": ""
    },

    {
        "fullname": "123456789",
        "address1": "@@@###",
        "city": "!!!!!",
        "state": "###",
        "zipcode": "ABCDE",
        "country": "12345"
    },

    {
        "fullname": "A",
        "address1": "B",
        "city": "C",
        "state": "D",
        "zipcode": "1",
        "country": "E"
    }
]