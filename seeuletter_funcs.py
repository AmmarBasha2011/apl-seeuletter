"""مولّد تلقائياً — مكتبة seeuletter لـ APL.

مكتبة seeuletter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seeuletter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEEULETTER_FUNCS = {
    "سيوليتير_ابي_ريكويستور_API_ريكويستور": "seeuletter.api_requestor.APIRequestor",
    "سيوليتير_ابي_ريكويستور_API_ريكويستور_بارس_ريسبونس": "seeuletter.api_requestor.APIRequestor.parse_response",
    "سيوليتير_ابي_ريكويستور_API_ريكويستور_ريكويست": "seeuletter.api_requestor.APIRequestor.request",
    "سيوليتير_خطأ_API_خطأ": "seeuletter.error.APIError",
    "سيوليتير_خطأ_API_كونيكتيون_خطأ": "seeuletter.error.APIConnectionError",
    "سيوليتير_خطأ_اوثينتيكاتيون_خطأ": "seeuletter.error.AuthenticationError",
    "سيوليتير_خطأ_سيوليتير_خطأ": "seeuletter.error.SeeuletterError",
    "سيوليتير_خطأ_ينفاليد_ريكويست_خطأ": "seeuletter.error.InvalidRequestError",
    "سيوليتير_ريساورك_API_ريساورك": "seeuletter.resource.APIResource",
    "سيوليتير_ريساورك_API_ريساورك_ريتريف": "seeuletter.resource.APIResource.retrieve",
    "سيوليتير_ريساورك_اكاونت": "seeuletter.resource.Account",
    "سيوليتير_ريساورك_اكاونت_إنشاء": "seeuletter.resource.Account.create",
    "سيوليتير_ريساورك_اكاونت_حدّث_يميل": "seeuletter.resource.Account.updateEmail",
    "سيوليتير_ريساورك_بوستكارد": "seeuletter.resource.Postcard",
    "سيوليتير_ريساورك_بوستكارد_إنشاء": "seeuletter.resource.Postcard.create",
    "سيوليتير_ريساورك_سيوليتير_فورمات": "seeuletter.resource.seeuletter_format",
    "سيوليتير_ريساورك_سيوليتير_وبجيكت": "seeuletter.resource.SeeuletterObject",
    "سيوليتير_ريساورك_سيوليتير_وبجيكت_كونستروكت_فروم": "seeuletter.resource.SeeuletterObject.construct_from",
    "سيوليتير_ريساورك_كريتيبل_API_ريساورك": "seeuletter.resource.CreateableAPIResource",
    "سيوليتير_ريساورك_كريتيبل_API_ريساورك_إنشاء": "seeuletter.resource.CreateableAPIResource.create",
    "سيوليتير_ريساورك_ليتير": "seeuletter.resource.Letter",
    "سيوليتير_ريساورك_ليتير_إنشاء": "seeuletter.resource.Letter.create",
    "سيوليتير_ريساورك_ليتير_إنشاء_يليكترونيك": "seeuletter.resource.Letter.createElectronic",
    "سيوليتير_ريساورك_ليستابل_API_ريساورك": "seeuletter.resource.ListableAPIResource",
    "سيوليتير_ريساورك_ليستابل_API_ريساورك_قائمة": "seeuletter.resource.ListableAPIResource.list",
    "سيوليتير_ريساورك_وبداتابل_API_ريساورك": "seeuletter.resource.UpdatableAPIResource",
    "سيوليتير_ريساورك_وبداتابل_API_ريساورك_حدّث": "seeuletter.resource.UpdatableAPIResource.update",
    "سيوليتير_ريساورك_ينفويك": "seeuletter.resource.Invoice",
}

SEEULETTER_CONSTS = {
    "سيوليتير_ابي_ريكويستور_فيرسيون": "seeuletter.api_requestor.VERSION",
    "سيوليتير_فيرسيون": "seeuletter.VERSION",
    "سيوليتير_فيرسيون_فيرسيون": "seeuletter.version.VERSION",
}

IMPORT_MODULES = ['seeuletter', 'seeuletter.api_requestor', 'seeuletter.error', 'seeuletter.resource', 'seeuletter.version']
IMPORT_CHECK = r"(?<![\w.])(?:seeuletter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEEULETTER_HELP = [
    "# seeuletter - مكتبة seeuletter للغة APL",
]

_SEEULETTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seeuletter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEEULETTER_CONSTS:
        return SEEULETTER_CONSTS[word]
    if word in SEEULETTER_FUNCS:
        return SEEULETTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEEULETTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEEULETTER_TOKEN.sub(_seeuletter_replace, text)
