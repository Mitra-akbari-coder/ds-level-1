class Customer:
    def __init__(self, name, email, phone):
        self.name = name
        errors = []

        if self.is_valid_email(email):
            self.email = email
        else:
            errors.append("ایمیل معتبر نیست")

        if self.is_valid_phone_number(phone):
            self.phone_number = phone
        else:
            errors.append("شماره تلفن معتبر نیست")

        if errors:
            raise ValueError(self.name + " : " + " / ".join(errors))

    def is_valid_email(self, email: str):
        if "@" not in email:
            return False

        parts = email.split("@")
        if len(parts) != 2:
            return False

        local = parts[0]
        domain = parts[1]

        if len(local) == 0:
            return False

        first = local[0]
        if not ('a' <= first <= 'z' or 'A' <= first <= 'Z' or '0' <= first <= '9' or first == '_'):
            return False

        if domain[-4:] == ".com" or domain[-4:] == ".org" or domain[-4:] == ".net":
            return True

        return False

    def is_valid_phone_number(self, phone: str):

        allowed = "0123456789+-"
        digit_count = 0

        for ch in phone:
            if ch not in allowed:
                return False

            if '0' <= ch <= '9':
                digit_count += 1

        if digit_count < 10:
            return False

        return True

    def __str__(self):
        return self.name + " " + self.email + " " + self.phone_number




try:
    name = input("Please enter customer name: ")
    email = input("Please enter customer email: ")
    phone = input("Please enter customer phone number: ")

    customer = Customer(name, email, phone)
    print(customer)

except ValueError as e:
    print(e)
