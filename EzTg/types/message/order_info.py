from ..base import TelegramObject, parse
from .shipping_address import ShippingAddress


class OrderInfo(TelegramObject):
    """This object represents information about an order.
    
    Attributes
    ----------
    name: `str`
        Optional. User name.
    phone_number: `str`
        Optional. User's phone number.
    email: `str`
        Optional. User email.
    shipping_address: `ShippingAddress`
        Optional. User shipping address.
    """

    def __init__(self, data):
        self.name = data.get("name")
        self.phone_number = data.get("phone_number")
        self.email = data.get("email")
        self.shipping_address = parse(data, "shipping_address", ShippingAddress)
