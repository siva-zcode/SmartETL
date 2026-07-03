RULES = {

    "Email": {
        "required": True,
        "pattern": r"^[\w\.-]+@[\w\.-]+\.\w+$"
    },

    "Phone": {
        "required": True,
        "length": 10
    },

    "Amount": {
        "required": True,
        "minimum": 0
    }

}