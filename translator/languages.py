"""Supported language names and MyMemory-compatible language codes."""
LANGUAGES = {
    "Auto-detect":"autodetect","Arabic":"ar","Bengali":"bn","Chinese (Simplified)":"zh-CN","Chinese (Traditional)":"zh-TW",
    "Dutch":"nl","English":"en","French":"fr","German":"de","Greek":"el","Gujarati":"gu","Hindi":"hi","Indonesian":"id",
    "Italian":"it","Japanese":"ja","Kannada":"kn","Korean":"ko","Malayalam":"ml","Marathi":"mr","Nepali":"ne","Persian":"fa",
    "Polish":"pl","Portuguese":"pt","Punjabi":"pa","Russian":"ru","Spanish":"es","Swahili":"sw","Tamil":"ta","Telugu":"te",
    "Thai":"th","Turkish":"tr","Urdu":"ur","Vietnamese":"vi",
}
LANGUAGE_NAMES = {code:name for name,code in LANGUAGES.items()}
