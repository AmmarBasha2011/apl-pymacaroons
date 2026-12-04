"""مولّد تلقائياً — مكتبة pymacaroons لـ APL.

مكتبة pymacaroons للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymacaroons، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMACAROONS_FUNCS = {
    "بيماكارونس_بينديرس_أساس_بيندير_أساس_بيندير": "pymacaroons.binders.base_binder.BaseBinder",
    "بيماكارونس_بينديرس_أساس_بيندير_أساس_بيندير_بيند": "pymacaroons.binders.base_binder.BaseBinder.bind",
    "بيماكارونس_بينديرس_أساس_بيندير_أساس_بيندير_بيند_سيجناتور": "pymacaroons.binders.base_binder.BaseBinder.bind_signature",
    "بيماكارونس_بينديرس_هاش_سيجناتوريس_بيندير_هاش_سيجناتوريس_بيندير": "pymacaroons.binders.hash_signatures_binder.HashSignaturesBinder",
    "بيماكارونس_بينديرس_هاش_سيجناتوريس_بيندير_هاش_سيجناتوريس_بيندير_بيند_سيجناتور": "pymacaroons.binders.hash_signatures_binder.HashSignaturesBinder.bind_signature",
    "بيماكارونس_سيرياليزيرس_أساس_سيرياليزير_أساس_سيرياليزير": "pymacaroons.serializers.base_serializer.BaseSerializer",
    "بيماكارونس_سيرياليزيرس_أساس_سيرياليزير_أساس_سيرياليزير_ديسيرياليز": "pymacaroons.serializers.base_serializer.BaseSerializer.deserialize",
    "بيماكارونس_سيرياليزيرس_أساس_سيرياليزير_أساس_سيرياليزير_سيرياليز": "pymacaroons.serializers.base_serializer.BaseSerializer.serialize",
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_باكيت_V_2": "pymacaroons.serializers.binary_serializer.PacketV2",
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_بيناري_سيرياليزير": "pymacaroons.serializers.binary_serializer.BinarySerializer",
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_بيناري_سيرياليزير_ديسيرياليز": "pymacaroons.serializers.binary_serializer.BinarySerializer.deserialize",
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_بيناري_سيرياليزير_ديسيرياليز_راو": "pymacaroons.serializers.binary_serializer.BinarySerializer.deserialize_raw",
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_بيناري_سيرياليزير_سيرياليز": "pymacaroons.serializers.binary_serializer.BinarySerializer.serialize",
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_بيناري_سيرياليزير_سيرياليز_راو": "pymacaroons.serializers.binary_serializer.BinarySerializer.serialize_raw",
    "بيماكارونس_سيرياليزيرس_جسون_سيرياليزير_جسون_سيرياليزير": "pymacaroons.serializers.json_serializer.JsonSerializer",
    "بيماكارونس_سيرياليزيرس_جسون_سيرياليزير_جسون_سيرياليزير_ديسيرياليز": "pymacaroons.serializers.json_serializer.JsonSerializer.deserialize",
    "بيماكارونس_سيرياليزيرس_جسون_سيرياليزير_جسون_سيرياليزير_سيرياليز": "pymacaroons.serializers.json_serializer.JsonSerializer.serialize",
    "بيماكارونس_فيريفير_فيريفير": "pymacaroons.verifier.Verifier",
    "بيماكارونس_فيريفير_فيريفير_ساتيسفي_جينيرال": "pymacaroons.verifier.Verifier.satisfy_general",
    "بيماكارونس_فيريفير_فيريفير_ساتيسفي_يكساكت": "pymacaroons.verifier.Verifier.satisfy_exact",
    "بيماكارونس_فيريفير_فيريفير_فيريفي": "pymacaroons.verifier.Verifier.verify",
    "بيماكارونس_فيريفير_فيريفير_فيريفي_ديستشارج": "pymacaroons.verifier.Verifier.verify_discharge",
    "بيماكارونس_فيريفير_فيريفير_فيريفي_يكساكت": "pymacaroons.verifier.Verifier.verify_exact",
    "بيماكارونس_فيلد_ينكريبتورس_أساس_فيلد_ينكريبتور_أساس_فيلد_ينكريبتور": "pymacaroons.field_encryptors.base_field_encryptor.BaseFieldEncryptor",
    "بيماكارونس_فيلد_ينكريبتورس_أساس_فيلد_ينكريبتور_أساس_فيلد_ينكريبتور_ديكريبت": "pymacaroons.field_encryptors.base_field_encryptor.BaseFieldEncryptor.decrypt",
    "بيماكارونس_فيلد_ينكريبتورس_أساس_فيلد_ينكريبتور_أساس_فيلد_ينكريبتور_ينكريبت": "pymacaroons.field_encryptors.base_field_encryptor.BaseFieldEncryptor.encrypt",
    "بيماكارونس_فيلد_ينكريبتورس_سيكريت_بوكس_ينكريبتور_سيكريت_بوكس_ينكريبتور": "pymacaroons.field_encryptors.secret_box_encryptor.SecretBoxEncryptor",
    "بيماكارونس_فيلد_ينكريبتورس_سيكريت_بوكس_ينكريبتور_سيكريت_بوكس_ينكريبتور_ديكريبت": "pymacaroons.field_encryptors.secret_box_encryptor.SecretBoxEncryptor.decrypt",
    "بيماكارونس_فيلد_ينكريبتورس_سيكريت_بوكس_ينكريبتور_سيكريت_بوكس_ينكريبتور_ينكريبت": "pymacaroons.field_encryptors.secret_box_encryptor.SecretBoxEncryptor.encrypt",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_أول_بارتي_أساس_أول_بارتي_كافيت_ديليجات": "pymacaroons.caveat_delegates.base_first_party.BaseFirstPartyCaveatDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_أول_بارتي_أساس_أول_بارتي_كافيت_ديليجات_أضف_أول_بارتي_كافيت": "pymacaroons.caveat_delegates.base_first_party.BaseFirstPartyCaveatDelegate.add_first_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_أول_بارتي_أساس_أول_بارتي_كافيت_فيريفير_ديليجات": "pymacaroons.caveat_delegates.base_first_party.BaseFirstPartyCaveatVerifierDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_أول_بارتي_أساس_أول_بارتي_كافيت_فيريفير_ديليجات_حدّث_سيجناتور": "pymacaroons.caveat_delegates.base_first_party.BaseFirstPartyCaveatVerifierDelegate.update_signature",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_أول_بارتي_أساس_أول_بارتي_كافيت_فيريفير_ديليجات_فيريفي_أول_بارتي_كافيت": "pymacaroons.caveat_delegates.base_first_party.BaseFirstPartyCaveatVerifierDelegate.verify_first_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_ثيرد_بارتي_أساس_ثيرد_بارتي_كافيت_ديليجات": "pymacaroons.caveat_delegates.base_third_party.BaseThirdPartyCaveatDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_ثيرد_بارتي_أساس_ثيرد_بارتي_كافيت_ديليجات_أضف_ثيرد_بارتي_كافيت": "pymacaroons.caveat_delegates.base_third_party.BaseThirdPartyCaveatDelegate.add_third_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_ثيرد_بارتي_أساس_ثيرد_بارتي_كافيت_فيريفير_ديليجات": "pymacaroons.caveat_delegates.base_third_party.BaseThirdPartyCaveatVerifierDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_ثيرد_بارتي_أساس_ثيرد_بارتي_كافيت_فيريفير_ديليجات_حدّث_سيجناتور": "pymacaroons.caveat_delegates.base_third_party.BaseThirdPartyCaveatVerifierDelegate.update_signature",
    "بيماكارونس_كافيت_ديليجاتيس_أساس_ثيرد_بارتي_أساس_ثيرد_بارتي_كافيت_فيريفير_ديليجات_فيريفي_ثيرد_بارتي_كافيت": "pymacaroons.caveat_delegates.base_third_party.BaseThirdPartyCaveatVerifierDelegate.verify_third_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_أول_بارتي_أول_بارتي_كافيت_ديليجات": "pymacaroons.caveat_delegates.first_party.FirstPartyCaveatDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_أول_بارتي_أول_بارتي_كافيت_ديليجات_أضف_أول_بارتي_كافيت": "pymacaroons.caveat_delegates.first_party.FirstPartyCaveatDelegate.add_first_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_أول_بارتي_أول_بارتي_كافيت_فيريفير_ديليجات": "pymacaroons.caveat_delegates.first_party.FirstPartyCaveatVerifierDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_أول_بارتي_أول_بارتي_كافيت_فيريفير_ديليجات_حدّث_سيجناتور": "pymacaroons.caveat_delegates.first_party.FirstPartyCaveatVerifierDelegate.update_signature",
    "بيماكارونس_كافيت_ديليجاتيس_أول_بارتي_أول_بارتي_كافيت_فيريفير_ديليجات_فيريفي_أول_بارتي_كافيت": "pymacaroons.caveat_delegates.first_party.FirstPartyCaveatVerifierDelegate.verify_first_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_ثيرد_بارتي_ثيرد_بارتي_كافيت_ديليجات": "pymacaroons.caveat_delegates.third_party.ThirdPartyCaveatDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_ثيرد_بارتي_ثيرد_بارتي_كافيت_ديليجات_أضف_ثيرد_بارتي_كافيت": "pymacaroons.caveat_delegates.third_party.ThirdPartyCaveatDelegate.add_third_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_ثيرد_بارتي_ثيرد_بارتي_كافيت_فيريفير_ديليجات": "pymacaroons.caveat_delegates.third_party.ThirdPartyCaveatVerifierDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_ثيرد_بارتي_ثيرد_بارتي_كافيت_فيريفير_ديليجات_حدّث_سيجناتور": "pymacaroons.caveat_delegates.third_party.ThirdPartyCaveatVerifierDelegate.update_signature",
    "بيماكارونس_كافيت_ديليجاتيس_ثيرد_بارتي_ثيرد_بارتي_كافيت_فيريفير_ديليجات_فيريفي_ثيرد_بارتي_كافيت": "pymacaroons.caveat_delegates.third_party.ThirdPartyCaveatVerifierDelegate.verify_third_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_ينكريبتيد_أول_بارتي_ينكريبتيد_أول_بارتي_كافيت_ديليجات": "pymacaroons.caveat_delegates.encrypted_first_party.EncryptedFirstPartyCaveatDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_ينكريبتيد_أول_بارتي_ينكريبتيد_أول_بارتي_كافيت_ديليجات_أضف_أول_بارتي_كافيت": "pymacaroons.caveat_delegates.encrypted_first_party.EncryptedFirstPartyCaveatDelegate.add_first_party_caveat",
    "بيماكارونس_كافيت_ديليجاتيس_ينكريبتيد_أول_بارتي_ينكريبتيد_أول_بارتي_كافيت_فيريفير_ديليجات": "pymacaroons.caveat_delegates.encrypted_first_party.EncryptedFirstPartyCaveatVerifierDelegate",
    "بيماكارونس_كافيت_ديليجاتيس_ينكريبتيد_أول_بارتي_ينكريبتيد_أول_بارتي_كافيت_فيريفير_ديليجات_فيريفي_أول_بارتي_كافيت": "pymacaroons.caveat_delegates.encrypted_first_party.EncryptedFirstPartyCaveatVerifierDelegate.verify_first_party_caveat",
    "بيماكارونس_كافيت_كافيت": "pymacaroons.caveat.Caveat",
    "بيماكارونس_كافيت_كافيت_أول_بارتي": "pymacaroons.caveat.Caveat.first_party",
    "بيماكارونس_كافيت_كافيت_إلى_قاموس": "pymacaroons.caveat.Caveat.to_dict",
    "بيماكارونس_كافيت_كافيت_ثيرد_بارتي": "pymacaroons.caveat.Caveat.third_party",
    "بيماكارونس_ماكارون_ماكارون": "pymacaroons.macaroon.Macaroon",
    "بيماكارونس_ماكارون_ماكارون_أضف_أول_بارتي_كافيت": "pymacaroons.macaroon.Macaroon.add_first_party_caveat",
    "بيماكارونس_ماكارون_ماكارون_أضف_ثيرد_بارتي_كافيت": "pymacaroons.macaroon.Macaroon.add_third_party_caveat",
    "بيماكارونس_ماكارون_ماكارون_أول_بارتي_كافيتس": "pymacaroons.macaroon.Macaroon.first_party_caveats",
    "بيماكارونس_ماكارون_ماكارون_انسخ": "pymacaroons.macaroon.Macaroon.copy",
    "بيماكارونس_ماكارون_ماكارون_بريبار_فور_ريكويست": "pymacaroons.macaroon.Macaroon.prepare_for_request",
    "بيماكارونس_ماكارون_ماكارون_ثيرد_بارتي_كافيتس": "pymacaroons.macaroon.Macaroon.third_party_caveats",
    "بيماكارونس_ماكارون_ماكارون_ديسيرياليز": "pymacaroons.macaroon.Macaroon.deserialize",
    "بيماكارونس_ماكارون_ماكارون_سيرياليز": "pymacaroons.macaroon.Macaroon.serialize",
    "بيماكارونس_ماكارون_ماكارون_ينسبيكت": "pymacaroons.macaroon.Macaroon.inspect",
    "بيماكارونس_وتيلس_أضف_أساس_64_بادينج": "pymacaroons.utils.add_base64_padding",
    "بيماكارونس_وتيلس_إنشاء_ينيتيال_سيجناتور": "pymacaroons.utils.create_initial_signature",
    "بيماكارونس_وتيلس_ترونكات_ور_حشو": "pymacaroons.utils.truncate_or_pad",
    "بيماكارونس_وتيلس_جينيرات_ديريفيد_مفتاح": "pymacaroons.utils.generate_derived_key",
    "بيماكارونس_وتيلس_راو_ب_64_ديكود": "pymacaroons.utils.raw_b64decode",
    "بيماكارونس_وتيلس_راو_ورلساف_ب_64_ديكود": "pymacaroons.utils.raw_urlsafe_b64decode",
    "بيماكارونس_وتيلس_راو_ورلساف_ب_64_ينكود": "pymacaroons.utils.raw_urlsafe_b64encode",
    "بيماكارونس_وتيلس_سيجن_أول_بارتي_كافيت": "pymacaroons.utils.sign_first_party_caveat",
    "بيماكارونس_وتيلس_سيجن_ثيرد_بارتي_كافيت": "pymacaroons.utils.sign_third_party_caveat",
    "بيماكارونس_وتيلس_كونفيرت_إلى_بايتات": "pymacaroons.utils.convert_to_bytes",
    "بيماكارونس_وتيلس_كونفيرت_إلى_نص": "pymacaroons.utils.convert_to_string",
    "بيماكارونس_وتيلس_هماك_ديجيست": "pymacaroons.utils.hmac_digest",
    "بيماكارونس_وتيلس_هماك_كونكات": "pymacaroons.utils.hmac_concat",
    "بيماكارونس_وتيلس_هماك_هيكس": "pymacaroons.utils.hmac_hex",
    "بيماكارونس_وتيلس_يكوالس": "pymacaroons.utils.equals",
    "بيماكارونس_يكسيبتيونس_ماكارون_استثناء": "pymacaroons.exceptions.MacaroonException",
    "بيماكارونس_يكسيبتيونس_ماكارون_ديسيرياليزاتيون_استثناء": "pymacaroons.exceptions.MacaroonDeserializationException",
    "بيماكارونس_يكسيبتيونس_ماكارون_سيرياليزاتيون_استثناء": "pymacaroons.exceptions.MacaroonSerializationException",
    "بيماكارونس_يكسيبتيونس_ماكارون_فيريفيكاتيون_فيليد_استثناء": "pymacaroons.exceptions.MacaroonVerificationFailedException",
    "بيماكارونس_يكسيبتيونس_ماكارون_ونميت_كافيت_استثناء": "pymacaroons.exceptions.MacaroonUnmetCaveatException",
    "بيماكارونس_يكسيبتيونس_ماكارون_ينفاليد_سيجناتور_استثناء": "pymacaroons.exceptions.MacaroonInvalidSignatureException",
    "بيماكارونس_يكسيبتيونس_ماكارون_ينيت_استثناء": "pymacaroons.exceptions.MacaroonInitException",
}

PYMACAROONS_CONSTS = {
    "بيماكارونس_سيرياليزيرس_بيناري_سيرياليزير_بيناري_سيرياليزير_باكيت_بريفيكس_طول": "pymacaroons.serializers.binary_serializer.BinarySerializer.PACKET_PREFIX_LENGTH",
    "بيماكارونس_ماكارون_V1": "pymacaroons.MACAROON_V1",
    "بيماكارونس_ماكارون_V2": "pymacaroons.MACAROON_V2",
    "بيماكارونس_ماكارون_ماكارون_V1": "pymacaroons.macaroon.MACAROON_V1",
    "بيماكارونس_ماكارون_ماكارون_V2": "pymacaroons.macaroon.MACAROON_V2",
}

IMPORT_MODULES = ['pymacaroons', 'pymacaroons.binders.base_binder', 'pymacaroons.binders.hash_signatures_binder', 'pymacaroons.caveat', 'pymacaroons.caveat_delegates.base_first_party', 'pymacaroons.caveat_delegates.base_third_party', 'pymacaroons.caveat_delegates.encrypted_first_party', 'pymacaroons.caveat_delegates.first_party', 'pymacaroons.caveat_delegates.third_party', 'pymacaroons.exceptions', 'pymacaroons.field_encryptors.base_field_encryptor', 'pymacaroons.field_encryptors.secret_box_encryptor', 'pymacaroons.macaroon', 'pymacaroons.serializers.base_serializer', 'pymacaroons.serializers.binary_serializer', 'pymacaroons.serializers.json_serializer', 'pymacaroons.utils', 'pymacaroons.verifier']
IMPORT_CHECK = r"(?<![\w.])(?:pymacaroons)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMACAROONS_HELP = [
    "# pymacaroons - مكتبة pymacaroons للغة APL",
]

_PYMACAROONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymacaroons_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMACAROONS_CONSTS:
        return PYMACAROONS_CONSTS[word]
    if word in PYMACAROONS_FUNCS:
        return PYMACAROONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMACAROONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMACAROONS_TOKEN.sub(_pymacaroons_replace, text)
