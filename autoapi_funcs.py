"""مولّد تلقائياً — مكتبة autoapi لـ APL.

مكتبة autoapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية autoapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOAPI_FUNCS = {
    "مكتبة_دوكومينتيرس_اوتوبي_اتريبوت_دوكومينتير": "autoapi.documenters.AutoapiAttributeDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_اتريبوت_دوكومينتير_أضف_ديريكتيف_هيدير": "autoapi.documenters.AutoapiAttributeDocumenter.add_directive_header",
    "مكتبة_دوكومينتيرس_اوتوبي_اتريبوت_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiAttributeDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_استثناء_دوكومينتير": "autoapi.documenters.AutoapiExceptionDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_استثناء_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiExceptionDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_بروبيرتي_دوكومينتير": "autoapi.documenters.AutoapiPropertyDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_بروبيرتي_دوكومينتير_أضف_ديريكتيف_هيدير": "autoapi.documenters.AutoapiPropertyDocumenter.add_directive_header",
    "مكتبة_دوكومينتيرس_اوتوبي_بروبيرتي_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiPropertyDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_بيانات_دوكومينتير": "autoapi.documenters.AutoapiDataDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_بيانات_دوكومينتير_أضف_ديريكتيف_هيدير": "autoapi.documenters.AutoapiDataDocumenter.add_directive_header",
    "مكتبة_دوكومينتيرس_اوتوبي_بيانات_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiDataDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير": "autoapi.documenters.AutoapiDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير_بروسيس_دوك": "autoapi.documenters.AutoapiDocumenter.process_doc",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير_جلب_اتر": "autoapi.documenters.AutoapiDocumenter.get_attr",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير_جلب_دوك": "autoapi.documenters.AutoapiDocumenter.get_doc",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير_جلب_ريل_مودنام": "autoapi.documenters.AutoapiDocumenter.get_real_modname",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير_جلب_وبجيكت_ميمبيرس": "autoapi.documenters.AutoapiDocumenter.get_object_members",
    "مكتبة_دوكومينتيرس_اوتوبي_دوكومينتير_يمبورت_وبجيكت": "autoapi.documenters.AutoapiDocumenter.import_object",
    "مكتبة_دوكومينتيرس_اوتوبي_فونكتيون_دوكومينتير": "autoapi.documenters.AutoapiFunctionDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_فونكتيون_دوكومينتير_أضف_ديريكتيف_هيدير": "autoapi.documenters.AutoapiFunctionDocumenter.add_directive_header",
    "مكتبة_دوكومينتيرس_اوتوبي_فونكتيون_دوكومينتير_فورمات_ارجس": "autoapi.documenters.AutoapiFunctionDocumenter.format_args",
    "مكتبة_دوكومينتيرس_اوتوبي_فونكتيون_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiFunctionDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_كلاس_دوكومينتير": "autoapi.documenters.AutoapiClassDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_كلاس_دوكومينتير_أضف_ديريكتيف_هيدير": "autoapi.documenters.AutoapiClassDocumenter.add_directive_header",
    "مكتبة_دوكومينتيرس_اوتوبي_كلاس_دوكومينتير_فورمات_ارجس": "autoapi.documenters.AutoapiClassDocumenter.format_args",
    "مكتبة_دوكومينتيرس_اوتوبي_كلاس_دوكومينتير_فورمات_سيجناتور": "autoapi.documenters.AutoapiClassDocumenter.format_signature",
    "مكتبة_دوكومينتيرس_اوتوبي_كلاس_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiClassDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_مزخرف_دوكومينتير": "autoapi.documenters.AutoapiDecoratorDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_مزخرف_دوكومينتير_فورمات_ارجس": "autoapi.documenters.AutoapiDecoratorDocumenter.format_args",
    "مكتبة_دوكومينتيرس_اوتوبي_مزخرف_دوكومينتير_فورمات_سيجناتور": "autoapi.documenters.AutoapiDecoratorDocumenter.format_signature",
    "مكتبة_دوكومينتيرس_اوتوبي_مودول_دوكومينتير": "autoapi.documenters.AutoapiModuleDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_ميثود_دوكومينتير": "autoapi.documenters.AutoapiMethodDocumenter",
    "مكتبة_دوكومينتيرس_اوتوبي_ميثود_دوكومينتير_أضف_ديريكتيف_هيدير": "autoapi.documenters.AutoapiMethodDocumenter.add_directive_header",
    "مكتبة_دوكومينتيرس_اوتوبي_ميثود_دوكومينتير_فورمات_ارجس": "autoapi.documenters.AutoapiMethodDocumenter.format_args",
    "مكتبة_دوكومينتيرس_اوتوبي_ميثود_دوكومينتير_كان_دوكومينت_ميمبير": "autoapi.documenters.AutoapiMethodDocumenter.can_document_member",
    "مكتبة_دوكومينتيرس_اوتوبي_ميثود_دوكومينتير_يمبورت_وبجيكت": "autoapi.documenters.AutoapiMethodDocumenter.import_object",
    "مكتبة_ديريكتيفيس_اوتوبي_سوماري": "autoapi.directives.AutoapiSummary",
    "مكتبة_ديريكتيفيس_اوتوبي_سوماري_جلب_عناصر": "autoapi.directives.AutoapiSummary.get_items",
    "مكتبة_ديريكتيفيس_نيستيد_بارس": "autoapi.directives.NestedParse",
    "مكتبة_ديريكتيفيس_نيستيد_بارس_شغّل": "autoapi.directives.NestedParse.run",
    "مكتبة_يكستينسيون_بويلد_فينيشيد": "autoapi.extension.build_finished",
    "مكتبة_يكستينسيون_دوكتري_اقرأ": "autoapi.extension.doctree_read",
    "مكتبة_يكستينسيون_ساورك_اقرأ": "autoapi.extension.source_read",
    "مكتبة_يكستينسيون_سيتوب": "autoapi.extension.setup",
    "مكتبة_يكستينسيون_شغّل_اوتوبي": "autoapi.extension.run_autoapi",
    "مكتبة_يكستينسيون_فيوكود_جد": "autoapi.extension.viewcode_find",
    "مكتبة_يكستينسيون_فيوكود_فولو_يمبورتيد": "autoapi.extension.viewcode_follow_imported",
    "مكتبة_ينهيريتانك_دياجرامس_اوتوبي_ينهيريتانك_دياجرام": "autoapi.inheritance_diagrams.AutoapiInheritanceDiagram",
    "مكتبة_ينهيريتانك_دياجرامس_اوتوبي_ينهيريتانك_دياجرام_شغّل": "autoapi.inheritance_diagrams.AutoapiInheritanceDiagram.run",
}

AUTOAPI_CONSTS = {
    "مكتبة_سيتينجس_API_ROOT": "autoapi.settings.API_ROOT",
    "مكتبة_سيتينجس_SITE_ROOT": "autoapi.settings.SITE_ROOT",
    "مكتبة_سيتينجس_تيمبلات_DIR": "autoapi.settings.TEMPLATE_DIR",
    "مكتبة_يكستينسيون_API_ROOT": "autoapi.extension.API_ROOT",
}

IMPORT_MODULES = ['autoapi', 'autoapi.directives', 'autoapi.documenters', 'autoapi.extension', 'autoapi.inheritance_diagrams', 'autoapi.settings']
IMPORT_CHECK = r"(?<![\w.])(?:autoapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOAPI_HELP = [
    "# autoapi - مكتبة autoapi للغة APL",
]

_AUTOAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _autoapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOAPI_CONSTS:
        return AUTOAPI_CONSTS[word]
    if word in AUTOAPI_FUNCS:
        return AUTOAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOAPI_TOKEN.sub(_autoapi_replace, text)
