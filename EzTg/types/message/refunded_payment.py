from ..base import TelegramObject


class RefundedPayment(TelegramObject):
    """This object contains basic information about a refunded payment.

    Attributes
    ----------
    currency: `str`
        Three-letter ISO 4217 currency code, or `XTR` for payments in Telegram Stars.
    total_amount: `int`
        Total refunded price in the smallest units of the currency.
    invoice_payload: `str`
        Bot-specified invoice payload.
    telegram_payment_charge_id: `str`
        Telegram payment identifier.
    provider_payment_charge_id: `str`
        Optional. Provider payment identifier.
    """

    def __init__(self, data):
        self.currency = data["currency"]
        self.total_amount = data["total_amount"]
        self.invoice_payload = data["invoice_payload"]
        self.telegram_payment_charge_id = data["telegram_payment_charge_id"]
        self.provider_payment_charge_id = data.get("provider_payment_charge_id")
