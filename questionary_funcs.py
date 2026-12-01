"""مولّد تلقائياً — مكتبة questionary لـ APL.

أسئلة تفاعلية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية questionary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUESTIONARY_FUNCS = {
    "كويستشنري_برومبتس_اوتوكومبليت_اوتوكومبليت": "questionary.prompts.autocomplete.autocomplete",
    "كويستشنري_برومبتس_اوتوكومبليت_كلمة_كومبليتير": "questionary.prompts.autocomplete.WordCompleter",
    "كويستشنري_برومبتس_اوتوكومبليت_كلمة_كومبليتير_جلب_كومبليتيونس": "questionary.prompts.autocomplete.WordCompleter.get_completions",
    "كويستشنري_برومبتس_باسورد_باسورد": "questionary.prompts.password.password",
    "كويستشنري_برومبتس_برومبت_حسب_اسم": "questionary.prompts.prompt_by_name",
    "كويستشنري_برومبتس_بريس_أي_مفتاح_إلى_كونتينوي_بريس_أي_مفتاح_إلى_كونتينوي": "questionary.prompts.press_any_key_to_continue.press_any_key_to_continue",
    "كويستشنري_برومبتس_تشيكبوكس_تشيكبوكس": "questionary.prompts.checkbox.checkbox",
    "كويستشنري_برومبتس_راوسيليكت_راوسيليكت": "questionary.prompts.rawselect.rawselect",
    "كويستشنري_برومبتس_سيليكت_سيليكت": "questionary.prompts.select.select",
    "كويستشنري_برومبتس_كومون_إنشاء_ينكويرير_لياوت": "questionary.prompts.common.create_inquirer_layout",
    "كويستشنري_برومبتس_كومون_برينت_فورماتيد_نص": "questionary.prompts.common.print_formatted_text",
    "كويستشنري_برومبتس_كومون_بويلد_فاليداتور": "questionary.prompts.common.build_validator",
    "كويستشنري_برومبتس_كومون_تشويك": "questionary.prompts.common.Choice",
    "كويستشنري_برومبتس_كومون_تشويك_بويلد": "questionary.prompts.common.Choice.build",
    "كويستشنري_برومبتس_كومون_تشويك_جلب_شورتكوت_تيتل": "questionary.prompts.common.Choice.get_shortcut_title",
    "كويستشنري_برومبتس_كومون_سيباراتور": "questionary.prompts.common.Separator",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول": "questionary.prompts.common.InquirerControl",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_أضف_سيرتش_تشاراكتير": "questionary.prompts.common.InquirerControl.add_search_character",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_احذف_سيرتش_تشاراكتير": "questionary.prompts.common.InquirerControl.remove_search_character",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_جلب_بوينتيد_عند": "questionary.prompts.common.InquirerControl.get_pointed_at",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_جلب_سيرتش_نص_توكينس": "questionary.prompts.common.InquirerControl.get_search_string_tokens",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_جلب_سيليكتيد_قيم": "questionary.prompts.common.InquirerControl.get_selected_values",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_سيليكت_التالي": "questionary.prompts.common.InquirerControl.select_next",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_سيليكت_بريفياوس": "questionary.prompts.common.InquirerControl.select_previous",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_هل_سيليكتيون_ا_سيباراتور": "questionary.prompts.common.InquirerControl.is_selection_a_separator",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_هل_سيليكتيون_ديسابليد": "questionary.prompts.common.InquirerControl.is_selection_disabled",
    "كويستشنري_برومبتس_كومون_ينكويرير_كونترول_هل_سيليكتيون_فاليد": "questionary.prompts.common.InquirerControl.is_selection_valid",
    "كويستشنري_برومبتس_كونفيرم_كونفيرم": "questionary.prompts.confirm.confirm",
    "كويستشنري_برومبتس_مسار_جريت_UX_مسار_كومبليتير": "questionary.prompts.path.GreatUXPathCompleter",
    "كويستشنري_برومبتس_مسار_جريت_UX_مسار_كومبليتير_جلب_كومبليتيونس": "questionary.prompts.path.GreatUXPathCompleter.get_completions",
    "كويستشنري_برومبتس_مسار_مسار": "questionary.prompts.path.path",
    "كويستشنري_برومبتس_نص_نص": "questionary.prompts.text.text",
    "كويستشنري_ستيليس_ميرج_ستيليس_افتراضي": "questionary.styles.merge_styles_default",
    "كويستشنري_كويستيون_كويستيون": "questionary.question.Question",
    "كويستشنري_كويستيون_كويستيون_اسك": "questionary.question.Question.ask",
    "كويستشنري_كويستيون_كويستيون_اسك_اسينك": "questionary.question.Question.ask_async",
    "كويستشنري_كويستيون_كويستيون_سكيب_يف": "questionary.question.Question.skip_if",
    "كويستشنري_كويستيون_كويستيون_ونساف_اسك": "questionary.question.Question.unsafe_ask",
    "كويستشنري_كويستيون_كويستيون_ونساف_اسك_اسينك": "questionary.question.Question.unsafe_ask_async",
    "كويستشنري_وتيلس_ارجومينتس_من": "questionary.utils.arguments_of",
    "كويستشنري_وتيلس_افتراضي_قيم_من": "questionary.utils.default_values_of",
    "كويستشنري_وتيلس_ريكويريد_ارجومينتس": "questionary.utils.required_arguments",
    "كويستشنري_وتيلس_فعّل_برومبت_تولكيت_اسينك_نمط": "questionary.utils.activate_prompt_toolkit_async_mode",
    "كويستشنري_وتيلس_ميسينج_ارجومينتس": "questionary.utils.missing_arguments",
    "كويستشنري_وتيلس_هل_برومبت_تولكيت_3": "questionary.utils.is_prompt_toolkit_3",
    "كويستشنري_وتيلس_وسيد_كوارجس": "questionary.utils.used_kwargs",
}

QUESTIONARY_CONSTS = {
    "كويستشنري_برومبتس_اوتوكومبليت_افتراضي_كويستيون_بريفيكس": "questionary.prompts.autocomplete.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_باسورد_افتراضي_كويستيون_بريفيكس": "questionary.prompts.password.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_تشيكبوكس_افتراضي_سيليكتيد_بوينتير": "questionary.prompts.checkbox.DEFAULT_SELECTED_POINTER",
    "كويستشنري_برومبتس_تشيكبوكس_افتراضي_كويستيون_بريفيكس": "questionary.prompts.checkbox.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_تشيكبوكس_ينفاليد_INPUT": "questionary.prompts.checkbox.INVALID_INPUT",
    "كويستشنري_برومبتس_راوسيليكت_افتراضي_سيليكتيد_بوينتير": "questionary.prompts.rawselect.DEFAULT_SELECTED_POINTER",
    "كويستشنري_برومبتس_راوسيليكت_افتراضي_كويستيون_بريفيكس": "questionary.prompts.rawselect.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_سيليكت_افتراضي_سيليكتيد_بوينتير": "questionary.prompts.select.DEFAULT_SELECTED_POINTER",
    "كويستشنري_برومبتس_سيليكت_افتراضي_كويستيون_بريفيكس": "questionary.prompts.select.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_كومون_افتراضي_سيليكتيد_بوينتير": "questionary.prompts.common.DEFAULT_SELECTED_POINTER",
    "كويستشنري_برومبتس_كومون_ينديكاتور_سيليكتيد": "questionary.prompts.common.INDICATOR_SELECTED",
    "كويستشنري_برومبتس_كومون_ينديكاتور_ونسيليكتيد": "questionary.prompts.common.INDICATOR_UNSELECTED",
    "كويستشنري_برومبتس_كومون_ينفاليد_INPUT": "questionary.prompts.common.INVALID_INPUT",
    "كويستشنري_برومبتس_كونفيرم_NO": "questionary.prompts.confirm.NO",
    "كويستشنري_برومبتس_كونفيرم_NO_OR_YES": "questionary.prompts.confirm.NO_OR_YES",
    "كويستشنري_برومبتس_كونفيرم_YES": "questionary.prompts.confirm.YES",
    "كويستشنري_برومبتس_كونفيرم_YES_OR_NO": "questionary.prompts.confirm.YES_OR_NO",
    "كويستشنري_برومبتس_كونفيرم_افتراضي_كويستيون_بريفيكس": "questionary.prompts.confirm.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_مسار_افتراضي_كويستيون_بريفيكس": "questionary.prompts.path.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_نص_افتراضي_كويستيون_بريفيكس": "questionary.prompts.text.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_برومبتس_نص_ينستروكتيون_مولتيلين": "questionary.prompts.text.INSTRUCTION_MULTILINE",
    "كويستشنري_كونستانتس_NO": "questionary.constants.NO",
    "كويستشنري_كونستانتس_NO_OR_YES": "questionary.constants.NO_OR_YES",
    "كويستشنري_كونستانتس_YES": "questionary.constants.YES",
    "كويستشنري_كونستانتس_YES_OR_NO": "questionary.constants.YES_OR_NO",
    "كويستشنري_كونستانتس_افتراضي_KBI_ميساج": "questionary.constants.DEFAULT_KBI_MESSAGE",
    "كويستشنري_كونستانتس_افتراضي_سيليكتيد_بوينتير": "questionary.constants.DEFAULT_SELECTED_POINTER",
    "كويستشنري_كونستانتس_افتراضي_كويستيون_بريفيكس": "questionary.constants.DEFAULT_QUESTION_PREFIX",
    "كويستشنري_كونستانتس_ينديكاتور_سيليكتيد": "questionary.constants.INDICATOR_SELECTED",
    "كويستشنري_كونستانتس_ينديكاتور_ونسيليكتيد": "questionary.constants.INDICATOR_UNSELECTED",
    "كويستشنري_كونستانتس_ينستروكتيون_مولتيلين": "questionary.constants.INSTRUCTION_MULTILINE",
    "كويستشنري_كونستانتس_ينفاليد_INPUT": "questionary.constants.INVALID_INPUT",
    "كويستشنري_كويستيون_افتراضي_KBI_ميساج": "questionary.question.DEFAULT_KBI_MESSAGE",
    "كويستشنري_وتيلس_اكتيفاتيد_ASYNC_MODE": "questionary.utils.ACTIVATED_ASYNC_MODE",
}

IMPORT_MODULES = ['questionary', 'questionary.constants', 'questionary.form', 'questionary.prompt', 'questionary.prompts', 'questionary.prompts.autocomplete', 'questionary.prompts.checkbox', 'questionary.prompts.common', 'questionary.prompts.confirm', 'questionary.prompts.password', 'questionary.prompts.path', 'questionary.prompts.press_any_key_to_continue', 'questionary.prompts.rawselect', 'questionary.prompts.select', 'questionary.prompts.text', 'questionary.question', 'questionary.styles', 'questionary.utils']
IMPORT_CHECK = r"(?<![\w.])(?:questionary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUESTIONARY_HELP = [
    "# questionary - أسئلة تفاعلية",
]

_QUESTIONARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _questionary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUESTIONARY_CONSTS:
        return QUESTIONARY_CONSTS[word]
    if word in QUESTIONARY_FUNCS:
        return QUESTIONARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUESTIONARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUESTIONARY_TOKEN.sub(_questionary_replace, text)
