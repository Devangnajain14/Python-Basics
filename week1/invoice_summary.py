invoices = [
    {'id': 1042, 'customer': 'Acme', 'amount': 1249.5, 'paid': False},
    {'id': 1043, 'customer': 'Beta', 'amount': 310.0, 'paid': True},
    {'id': 1044, 'customer': 'Acme', 'amount': 90.5, 'paid': False},
    {'id': 1045, 'customer': 'Cyan', 'amount': 75.0, 'paid': False},
]


def total_amount(items):
    '''Return the sum of all invoice amounts.'''
    total = 0.0
    for inv in items:
        total += inv['amount']
    return total


def unpaid(items):
    '''Return only the invoices that are not paid.'''
    result = []
    for inv in items:
        if not inv['paid']:
            result.append(inv)
    return result


def totals_by_customer(items):
    '''Return a dict of total amount per customer.'''
    totals = {}
    for inv in items:
        customer = inv['customer']
        totals[customer] = totals.get(customer, 0) + inv['amount']
    return totals


def print_report(items):
    '''Print one line per invoice.'''
    print('Invoice report')
    print('-' * 34)
    for inv in items:
        inv_id = inv['id']
        customer = inv['customer']
        amount = inv['amount']
        status = 'paid' if inv['paid'] else 'UNPAID'
        print(f'{inv_id}  {customer:<8} {amount:>9.2f}  {status}')


print_report(invoices)
print('Total:', total_amount(invoices))                      # 1725.0
print('Unpaid total:', total_amount(unpaid(invoices)))        # 1415.0
print('By customer:', totals_by_customer(invoices))
