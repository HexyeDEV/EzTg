from ..base import TelegramObject, parse, parse_list
from ..chat.chat import Chat
from ..location import Location
from .animation import Animation
from .audio import Audio
from .contact import Contact
from .dice import Dice
from .document import Document
from .game import Game
from .giveaway import Giveaway, GiveawayWinners
from .invoice import Invoice
from .link_preview_options import LinkPreviewOptions
from .message_origin import MessageOrigin
from .photosize import PhotoSize
from .poll import Poll
from .sticker import Sticker
from .story import Story
from .venue import Venue
from .video import Video
from .videonote import VideoNote
from .voice import Voice

class ExternalReplyInfo(TelegramObject):
    """This object contains information about a message that is being replied to, which may come from another chat or forum topic.
    
    Attributes:
    -----------
    origin: `MessageOrigin`
        Origin of the message replied to by the given message.
    chat: `Chat`
        Optional. Chat the original message belongs to. Available only if the chat is a supergroup or a channel.
    message_id: `int`
        Optional. Unique message identifier inside the original chat. Available only if the original chat is a supergroup or a channel.
    link_preview_options: `LinkPreviewOptions`
        Optional. Options used for link preview generation for the original message, if it is a text message.
    animation: `Animation`
        Optional. Message is an animation, information about the animation.
    audio: `Audio`
        Optional. Message is an audio file, information about the file
    document: `Document`
        Optional. Message is a general file, information about the file
    photo: `array of PhotoSize`
        Optional. Message is a photo, available sizes of the photo.
    sticker: `Sticker`
        Optional. Message is a sticker, information about the sticker.
    story: `Story`
        Optional. Message is a forwarded story
    video: `Video`
        Optional. Message is a video, information about the video.
    video_note: `VideoNote`
        Optional. Message is a video note, information about the video message.
    voice: `Voice`
        Optional. Message is a voice message, information about the file.
    has_media_spoiler: `bool`
        Optional. True, if the message media is covered by a spoiler animation.
    contact: `Contact`
        Optional. Message is a shared contact, information about the contact.
    dice: `Dice`
        Optional. Message is a dice with random value from 1 to 6.
    game: `Game`
        Optional. Message is a game, information about the game.
    giveaway: `Giveaway`
        Optional. Message is a scheduled giveaway, information about the giveaway.
    giveaway_winners: `GiveawayWinners`
        Optional. A giveaway with public winners was completed.
    invoice: `Invoice`
        Optional. Message is an invoice for a payment, information about the invoice.
    location: `Location`
        Optional. Message is a shared location, information about the location
    poll: `Poll`
        Optional. Message is a native poll, information about the poll.
    venue: `Venue`
        Optional. Message is a venue, information about the venue.
    paid_media: `dict`
        Optional. Message contains paid media; raw `PaidMediaInfo` (no dedicated class yet).
    checklist: `dict`
        Optional. Message is a checklist; raw dict (no dedicated class yet).
    """
    
    def __init__(self, data):
        self.origin = MessageOrigin(data["origin"])
        self.chat = parse(data, "chat", Chat)
        self.message_id = data.get("message_id")
        self.link_preview_options = parse(data, "link_preview_options", LinkPreviewOptions)
        self.animation = parse(data, "animation", Animation)
        self.audio = parse(data, "audio", Audio)
        self.document = parse(data, "document", Document)
        self.paid_media = data.get("paid_media")  # not modelled yet
        self.photo = parse_list(data, "photo", PhotoSize)
        self.sticker = parse(data, "sticker", Sticker)
        self.story = parse(data, "story", Story)
        self.video = parse(data, "video", Video)
        self.video_note = parse(data, "video_note", VideoNote)
        self.voice = parse(data, "voice", Voice)
        self.has_media_spoiler = data.get("has_media_spoiler")
        self.checklist = data.get("checklist")  # not modelled yet
        self.contact = parse(data, "contact", Contact)
        self.dice = parse(data, "dice", Dice)
        self.game = parse(data, "game", Game)
        self.giveaway = parse(data, "giveaway", Giveaway)
        self.giveaway_winners = parse(data, "giveaway_winners", GiveawayWinners)
        self.invoice = parse(data, "invoice", Invoice)
        self.location = parse(data, "location", Location)
        self.poll = parse(data, "poll", Poll)
        self.venue = parse(data, "venue", Venue)
