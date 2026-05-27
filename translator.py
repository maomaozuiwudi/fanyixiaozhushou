import re
import requests
import urllib3
urllib3.disable_warnings()
from glossary import lookup as glossary_lookup

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
})


def _detect_lang(text):
    has_cjk = bool(re.search(r'[一-鿿]', text))
    has_alpha = bool(re.search(r'[a-zA-Z]{2,}', text))
    if has_alpha:
        return "en"
    if has_cjk:
        return "zh-CN"
    return "en"


TO_LANG = {"zh": "zh-CN", "en": "en", "ja": "ja", "ko": "ko"}


def translate(text, from_lang="auto", to_lang="zh"):
    src = _detect_lang(text) if from_lang == "auto" else from_lang
    dst = TO_LANG.get(to_lang, to_lang)

    g = glossary_lookup(text)
    if g:
        return {"source": text, "target": g, "error": 0, "cached": True}

    try:
        return _translate_popcat(text, src, dst)
    except Exception:
        try:
            return _translate_mymemory(text, src, dst)
        except Exception:
            return {"source": text, "target": text, "error": -1}


def _translate_popcat(text, src, dst):
    params = {"to": dst, "text": text}
    resp = session.get("https://api.popcat.xyz/translate", params=params, timeout=10, verify=False)
    data = resp.json()
    tgt = data.get("translated", text)
    return {"source": text, "target": tgt, "error": 0}


def _translate_mymemory(text, src, dst):
    params = {"q": text, "langpair": f"{src}|{dst}"}
    resp = session.get("https://api.mymemory.translated.net/get", params=params, timeout=10, verify=False)
    data = resp.json()
    if data.get("responseStatus") != 200:
        raise Exception("quota")
    return {"source": text, "target": data["responseData"]["translatedText"], "error": 0}


if __name__ == "__main__":
    import sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    for t in ["hello world", "Machine learning", "Good morning", "人工智能"]:
        r = translate(t)
        print(f"{t} -> {r['target']}")
