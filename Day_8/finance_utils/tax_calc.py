# Tax helper module inside finance_utils package

def add_gst(amount, rate=0.18):
    gst = amount * rate
    return round(amount + gst, 2)


def split_bill(total, people):
    if people <= 0:
        return total
    return round(total / people, 2)
