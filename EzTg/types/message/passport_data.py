from ..base import TelegramObject, parse, parse_list


class PassportFile(TelegramObject):
    """This object represents a file uploaded to Telegram Passport.

    Attributes
    ----------
    file_id: `str`
        Identifier for this file, which can be used to download or reuse the file.
    file_unique_id: `str`
        Unique identifier for this file, same over time and for different bots. Can't be used to download or reuse the file.
    file_size: `int`
        File size in bytes.
    file_date: `int`
        Unix time when the file was uploaded.
    """

    def __init__(self, data):
        self.file_id = data["file_id"]
        self.file_unique_id = data["file_unique_id"]
        self.file_size = data["file_size"]
        self.file_date = data["file_date"]


class EncryptedPassportElement(TelegramObject):
    """Describes documents or other Telegram Passport elements shared with the bot by the user.

    Attributes
    ----------
    type: `str`
        Element type, e.g. `personal_details`, `passport`, `driver_license`, `address`, `phone_number`, `email` ...
    data: `str`
        Optional. Base64-encoded encrypted Telegram Passport element data provided by the user.
    phone_number: `str`
        Optional. User's verified phone number.
    email: `str`
        Optional. User's verified email address.
    files: `list of PassportFile`
        Optional. Encrypted files with documents provided by the user.
    front_side: `PassportFile`
        Optional. Encrypted file with the front side of the document.
    reverse_side: `PassportFile`
        Optional. Encrypted file with the reverse side of the document.
    selfie: `PassportFile`
        Optional. Encrypted file with the selfie of the user holding a document.
    translation: `list of PassportFile`
        Optional. Encrypted files with translated versions of documents provided by the user.
    hash: `str`
        Base64-encoded element hash for using in PassportElementErrorUnspecified.
    """

    def __init__(self, data):
        self.type = data["type"]
        self.data = data.get("data")
        self.phone_number = data.get("phone_number")
        self.email = data.get("email")
        self.files = parse_list(data, "files", PassportFile)
        self.front_side = parse(data, "front_side", PassportFile)
        self.reverse_side = parse(data, "reverse_side", PassportFile)
        self.selfie = parse(data, "selfie", PassportFile)
        self.translation = parse_list(data, "translation", PassportFile)
        self.hash = data["hash"]


class EncryptedCredentials(TelegramObject):
    """Describes data required for decrypting and authenticating EncryptedPassportElement.

    Attributes
    ----------
    data: `str`
        Base64-encoded encrypted JSON-serialized data with unique user's payload, data hashes and secrets.
    hash: `str`
        Base64-encoded data hash for data authentication.
    secret: `str`
        Base64-encoded secret, encrypted with the bot's public RSA key, required for data decryption.
    """

    def __init__(self, data):
        self.data = data["data"]
        self.hash = data["hash"]
        self.secret = data["secret"]


class PassportData(TelegramObject):
    """Describes Telegram Passport data shared with the bot by the user.

    Attributes
    ----------
    data: `list of EncryptedPassportElement`
        Information about the documents and other Telegram Passport elements that was shared with the bot.
    credentials: `EncryptedCredentials`
        Encrypted credentials required to decrypt the data.
    """

    def __init__(self, data):
        self.data = parse_list(data, "data", EncryptedPassportElement)
        self.credentials = EncryptedCredentials(data["credentials"])
