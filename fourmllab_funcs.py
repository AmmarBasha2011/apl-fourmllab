"""مولّد تلقائياً — مكتبة fourmllab لـ APL.

مكتبة fourmllab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fourmllab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOURMLLAB_FUNCS = {
    "فاورملاب_ن_نيورال_نيتورك": "fourmllab.nn.NeuralNetwork",
    "فاورملاب_ن_نيورال_نيتورك_باكوارد": "fourmllab.nn.NeuralNetwork.backward",
    "فاورملاب_ن_نيورال_نيتورك_ترين": "fourmllab.nn.NeuralNetwork.train",
    "فاورملاب_ن_نيورال_نيتورك_سيجمويد": "fourmllab.nn.NeuralNetwork.sigmoid",
    "فاورملاب_ن_نيورال_نيتورك_سيجمويد_بريم": "fourmllab.nn.NeuralNetwork.sigmoid_prime",
    "فاورملاب_ن_نيورال_نيتورك_فوروارد": "fourmllab.nn.NeuralNetwork.forward",
}

FOURMLLAB_CONSTS = {
}

IMPORT_MODULES = ['fourmllab', 'fourmllab.nn']
IMPORT_CHECK = r"(?<![\w.])(?:fourmllab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOURMLLAB_HELP = [
    "# fourmllab - مكتبة fourmllab للغة APL",
]

_FOURMLLAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fourmllab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOURMLLAB_CONSTS:
        return FOURMLLAB_CONSTS[word]
    if word in FOURMLLAB_FUNCS:
        return FOURMLLAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOURMLLAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOURMLLAB_TOKEN.sub(_fourmllab_replace, text)
