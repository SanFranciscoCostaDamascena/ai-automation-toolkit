"""Essential phrases and locale metadata.

These are small, reviewable phrase packs, not a claim of complete
translation. Every pack is marked for native-speaker review before it is
used in a safety-critical interface. Sign-language support is described
as a local service requirement; this module does not invent signs.
"""

from __future__ import annotations


_PHRASES = {
    "pt": {
        "name": "Portuguese", "direction": "ltr",
        "hello": "Olá", "thank_you": "Obrigado",
        "please_wait": "Aguarde um momento, por favor",
        "need_help": "Preciso de ajuda", "stop": "Pare",
        "yes": "Sim", "no": "Não",
        "responsible_called": "Chamei a pessoa responsável",
        "safe_stop": "Parei com segurança",
        "accessibility_help": "Posso ajudar com acessibilidade?",
    },
    "en": {
        "name": "English", "direction": "ltr",
        "hello": "Hello", "thank_you": "Thank you",
        "please_wait": "Please wait a moment",
        "need_help": "I need help", "stop": "Stop",
        "yes": "Yes", "no": "No",
        "responsible_called": "I called the responsible person",
        "safe_stop": "I stopped safely",
        "accessibility_help": "Can I help with accessibility?",
    },
    "es": {
        "name": "Spanish", "direction": "ltr",
        "hello": "Hola", "thank_you": "Gracias",
        "please_wait": "Espere un momento, por favor",
        "need_help": "Necesito ayuda", "stop": "Alto",
        "yes": "Sí", "no": "No",
        "responsible_called": "Llamé a la persona responsable",
        "safe_stop": "Me detuve de forma segura",
        "accessibility_help": "¿Puedo ayudar con accesibilidad?",
    },
    "fr": {
        "name": "French", "direction": "ltr",
        "hello": "Bonjour", "thank_you": "Merci",
        "please_wait": "Veuillez patienter un instant",
        "need_help": "J’ai besoin d’aide", "stop": "Arrêtez",
        "yes": "Oui", "no": "Non",
        "responsible_called": "J’ai appelé la personne responsable",
        "safe_stop": "Je me suis arrêté en sécurité",
        "accessibility_help": "Puis-je aider pour l’accessibilité ?",
    },
    "de": {
        "name": "German", "direction": "ltr",
        "hello": "Hallo", "thank_you": "Danke",
        "please_wait": "Bitte warten Sie einen Moment",
        "need_help": "Ich brauche Hilfe", "stop": "Stopp",
        "yes": "Ja", "no": "Nein",
        "responsible_called": "Ich habe die verantwortliche Person gerufen",
        "safe_stop": "Ich habe sicher angehalten",
        "accessibility_help": "Kann ich bei Barrierefreiheit helfen?",
    },
    "it": {
        "name": "Italian", "direction": "ltr",
        "hello": "Ciao", "thank_you": "Grazie",
        "please_wait": "Attenda un momento, per favore",
        "need_help": "Ho bisogno di aiuto", "stop": "Fermati",
        "yes": "Sì", "no": "No",
        "responsible_called": "Ho chiamato la persona responsabile",
        "safe_stop": "Mi sono fermato in sicurezza",
        "accessibility_help": "Posso aiutare con l’accessibilità?",
    },
    "ar": {
        "name": "Arabic", "direction": "rtl",
        "hello": "مرحبًا", "thank_you": "شكرًا",
        "please_wait": "يرجى الانتظار لحظة",
        "need_help": "أحتاج إلى مساعدة", "stop": "توقف",
        "yes": "نعم", "no": "لا",
        "responsible_called": "اتصلت بالشخص المسؤول",
        "safe_stop": "توقفت بأمان",
        "accessibility_help": "هل يمكنني المساعدة في إمكانية الوصول؟",
    },
    "zh": {
        "name": "Mandarin Chinese", "direction": "ltr",
        "hello": "你好", "thank_you": "谢谢",
        "please_wait": "请稍等一下",
        "need_help": "我需要帮助", "stop": "停止",
        "yes": "是", "no": "否",
        "responsible_called": "我已联系负责人",
        "safe_stop": "我已安全停止",
        "accessibility_help": "我可以提供无障碍帮助吗？",
    },
    "hi": {
        "name": "Hindi", "direction": "ltr",
        "hello": "नमस्ते", "thank_you": "धन्यवाद",
        "please_wait": "कृपया एक क्षण प्रतीक्षा करें",
        "need_help": "मुझे मदद चाहिए", "stop": "रुकिए",
        "yes": "हाँ", "no": "नहीं",
        "responsible_called": "मैंने जिम्मेदार व्यक्ति को बुलाया है",
        "safe_stop": "मैं सुरक्षित रूप से रुक गया हूँ",
        "accessibility_help": "क्या मैं सुगम्यता में मदद कर सकता हूँ?",
    },
    "ja": {
        "name": "Japanese", "direction": "ltr",
        "hello": "こんにちは", "thank_you": "ありがとうございます",
        "please_wait": "少しお待ちください",
        "need_help": "助けが必要です", "stop": "止まってください",
        "yes": "はい", "no": "いいえ",
        "responsible_called": "責任者に連絡しました",
        "safe_stop": "安全に停止しました",
        "accessibility_help": "アクセシビリティのお手伝いをしましょうか？",
    },
}

_ALIASES = {
    "portuguese": "pt", "português": "pt", "english": "en",
    "spanish": "es", "español": "es", "french": "fr", "français": "fr",
    "german": "de", "deutsch": "de", "italian": "it", "italiano": "it",
    "arabic": "ar", "mandarin": "zh", "chinese": "zh", "hindi": "hi",
    "japanese": "ja",
}


def essential_phrase_pack(language: str) -> dict:
    """Return essential phrases for one supported language code/name."""
    key = str(language or "").strip().lower()
    code = _ALIASES.get(key, key)
    if code not in _PHRASES:
        return {
            "ok": False,
            "escalate": True,
            "language": language,
            "supported": sorted(_PHRASES),
            "reason": "phrase pack not available yet; use a qualified translator and local sign-language service",
        }
    pack = dict(_PHRASES[code])
    return {
        "ok": True,
        "escalate": False,
        "code": code,
        "language": pack.pop("name"),
        "direction": pack.pop("direction"),
        "phrases": pack,
        "review_status": "native_speaker_review_required_before_safety_critical_use",
        "sign_language": "use the local sign language and qualified interpreters; never invent signs",
        "fallback": "show text, voice and pictograms together; confirm understanding",
    }


def locale_format_plan(language: str, country: str = "") -> dict:
    """Describe locale checks without pretending one format fits a country."""
    pack = essential_phrase_pack(language)
    return {
        "ok": pack["ok"],
        "escalate": not pack["ok"],
        "language": language,
        "country": country,
        "direction": pack.get("direction", "unknown"),
        "checks": [
            "confirm date order, time zone and calendar with local users",
            "confirm decimal separator, currency and number grouping",
            "confirm address, phone and measurement conventions",
            "test right-to-left layout when the language requires it",
            "test local sign language, captions, voice and plain language",
            "have native speakers review safety and consent phrases",
        ],
        "rule": "country and language are confirmed locally; never infer law or custom from language alone",
    }
