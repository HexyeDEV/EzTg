from ..base import TelegramObject, parse
from .order_info import OrderInfo


class SuccessfulPayment(TelegramObject):
    """This object contains basic information about a successful payment.
    
    Attributes
    ----------
    currency: `str`
        Three-letter ISO 4217 currency code.
    total_amount: `int`
        Total price in the smallest units of the currency (integer, not float/double). For example, for a price of US$ 1.45 pass amount = 145. See the exp parameter in currencies.json, it shows the number of digits past the decimal point for each currency (2 for the majority of currencies).
    invoice_payload: `str`
        Bot specified invoice payload.
    shipping_option_id: `str`
        Optional. Identifier of the shipping option chosen by the user.
    order_info: `OrderInfo`
        Optional. Order info provided by the user.
    telegram_payment_charge_id: `str`
        Telegram payment identifier.
    provider_payment_charge_id: `str`
        Provider payment identifier.
    subscription_expiration_date: `int`
        Optional. Expiration date of the subscription, in Unix time; for recurring payments only.
    is_recurring: `bool`
        Optional. True, if the payment is a recurring payment for a subscription.
    is_first_recurring: `bool`
        Optional. True, if the payment is the first payment for a subscription.
    """

    def __init__(self, data):
        self.currency = data["currency"]
        self.total_amount = data["total_amount"]
        self.invoice_payload = data["invoice_payload"]
        self.subscription_expiration_date = data.get("subscription_expiration_date")
        self.is_recurring = data.get("is_recurring")
        self.is_first_recurring = data.get("is_first_recurring")
        self.shipping_option_id = data.get("shipping_option_id")
        self.order_info = parse(data, "order_info", OrderInfo)
        self.telegram_payment_charge_id = data["telegram_payment_charge_id"]
        self.provider_payment_charge_id = data["provider_payment_charge_id"]
