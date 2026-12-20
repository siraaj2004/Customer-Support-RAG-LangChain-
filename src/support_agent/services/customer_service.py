_customers = {}


def get_customer(customer_id):
    return _customers.get(customer_id)


def update_customer(customer_id, data):
    _customers[customer_id] = dict(data)
    return dict(_customers[customer_id])
