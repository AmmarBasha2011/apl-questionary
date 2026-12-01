# مكتبة questionary للغة APL

أسئلة تفاعلية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `questionary`.

## التثبيت

```
عمار مكتبة تحميل questionary
```

أو من داخل مشروعك:

```apl
استورد questionary
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `questionary`، فلازم تكون متسطبة:

```
pip install questionary
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 46، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كويستشنري_برومبتس_اوتوكومبليت_اوتوكومبليت` | `questionary.prompts.autocomplete.autocomplete` | دالة |
| `كويستشنري_برومبتس_اوتوكومبليت_كلمة_كومبليتير` | `questionary.prompts.autocomplete.WordCompleter` | دالة |
| `كويستشنري_برومبتس_اوتوكومبليت_كلمة_كومبليتير_جلب_كومبليتيونس` | `questionary.prompts.autocomplete.WordCompleter.get_completions` | دالة |
| `كويستشنري_برومبتس_باسورد_باسورد` | `questionary.prompts.password.password` | دالة |
| `كويستشنري_برومبتس_برومبت_حسب_اسم` | `questionary.prompts.prompt_by_name` | دالة |
| `كويستشنري_برومبتس_بريس_أي_مفتاح_إلى_كونتينوي_بريس_أي_مفتاح_إلى_كونتينوي` | `questionary.prompts.press_any_key_to_continue.press_any_key_to_continue` | دالة |
| `كويستشنري_برومبتس_تشيكبوكس_تشيكبوكس` | `questionary.prompts.checkbox.checkbox` | دالة |
| `كويستشنري_برومبتس_راوسيليكت_راوسيليكت` | `questionary.prompts.rawselect.rawselect` | دالة |
| `كويستشنري_برومبتس_سيليكت_سيليكت` | `questionary.prompts.select.select` | دالة |
| `كويستشنري_برومبتس_كومون_إنشاء_ينكويرير_لياوت` | `questionary.prompts.common.create_inquirer_layout` | دالة |
| `كويستشنري_برومبتس_كومون_برينت_فورماتيد_نص` | `questionary.prompts.common.print_formatted_text` | دالة |
| `كويستشنري_برومبتس_كومون_بويلد_فاليداتور` | `questionary.prompts.common.build_validator` | دالة |
| `كويستشنري_برومبتس_كومون_تشويك` | `questionary.prompts.common.Choice` | دالة |
| `كويستشنري_برومبتس_كومون_تشويك_بويلد` | `questionary.prompts.common.Choice.build` | دالة |
| `كويستشنري_برومبتس_كومون_تشويك_جلب_شورتكوت_تيتل` | `questionary.prompts.common.Choice.get_shortcut_title` | دالة |
| `كويستشنري_برومبتس_كومون_سيباراتور` | `questionary.prompts.common.Separator` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول` | `questionary.prompts.common.InquirerControl` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_أضف_سيرتش_تشاراكتير` | `questionary.prompts.common.InquirerControl.add_search_character` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_احذف_سيرتش_تشاراكتير` | `questionary.prompts.common.InquirerControl.remove_search_character` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_جلب_بوينتيد_عند` | `questionary.prompts.common.InquirerControl.get_pointed_at` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_جلب_سيرتش_نص_توكينس` | `questionary.prompts.common.InquirerControl.get_search_string_tokens` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_جلب_سيليكتيد_قيم` | `questionary.prompts.common.InquirerControl.get_selected_values` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_سيليكت_التالي` | `questionary.prompts.common.InquirerControl.select_next` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_سيليكت_بريفياوس` | `questionary.prompts.common.InquirerControl.select_previous` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_هل_سيليكتيون_ا_سيباراتور` | `questionary.prompts.common.InquirerControl.is_selection_a_separator` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_هل_سيليكتيون_ديسابليد` | `questionary.prompts.common.InquirerControl.is_selection_disabled` | دالة |
| `كويستشنري_برومبتس_كومون_ينكويرير_كونترول_هل_سيليكتيون_فاليد` | `questionary.prompts.common.InquirerControl.is_selection_valid` | دالة |
| `كويستشنري_برومبتس_كونفيرم_كونفيرم` | `questionary.prompts.confirm.confirm` | دالة |
| `كويستشنري_برومبتس_مسار_جريت_UX_مسار_كومبليتير` | `questionary.prompts.path.GreatUXPathCompleter` | دالة |
| `كويستشنري_برومبتس_مسار_جريت_UX_مسار_كومبليتير_جلب_كومبليتيونس` | `questionary.prompts.path.GreatUXPathCompleter.get_completions` | دالة |
| `كويستشنري_برومبتس_مسار_مسار` | `questionary.prompts.path.path` | دالة |
| `كويستشنري_برومبتس_نص_نص` | `questionary.prompts.text.text` | دالة |
| `كويستشنري_ستيليس_ميرج_ستيليس_افتراضي` | `questionary.styles.merge_styles_default` | دالة |
| `كويستشنري_كويستيون_كويستيون` | `questionary.question.Question` | دالة |
| `كويستشنري_كويستيون_كويستيون_اسك` | `questionary.question.Question.ask` | دالة |
| `كويستشنري_كويستيون_كويستيون_اسك_اسينك` | `questionary.question.Question.ask_async` | دالة |
| `كويستشنري_كويستيون_كويستيون_سكيب_يف` | `questionary.question.Question.skip_if` | دالة |
| `كويستشنري_كويستيون_كويستيون_ونساف_اسك` | `questionary.question.Question.unsafe_ask` | دالة |
| `كويستشنري_كويستيون_كويستيون_ونساف_اسك_اسينك` | `questionary.question.Question.unsafe_ask_async` | دالة |
| `كويستشنري_وتيلس_ارجومينتس_من` | `questionary.utils.arguments_of` | دالة |
| `كويستشنري_وتيلس_افتراضي_قيم_من` | `questionary.utils.default_values_of` | دالة |
| `كويستشنري_وتيلس_ريكويريد_ارجومينتس` | `questionary.utils.required_arguments` | دالة |
| `كويستشنري_وتيلس_فعّل_برومبت_تولكيت_اسينك_نمط` | `questionary.utils.activate_prompt_toolkit_async_mode` | دالة |
| `كويستشنري_وتيلس_ميسينج_ارجومينتس` | `questionary.utils.missing_arguments` | دالة |
| `كويستشنري_وتيلس_هل_برومبت_تولكيت_3` | `questionary.utils.is_prompt_toolkit_3` | دالة |
| `كويستشنري_وتيلس_وسيد_كوارجس` | `questionary.utils.used_kwargs` | دالة |
| `كويستشنري_برومبتس_اوتوكومبليت_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.autocomplete.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_باسورد_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.password.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_تشيكبوكس_افتراضي_سيليكتيد_بوينتير` | `questionary.prompts.checkbox.DEFAULT_SELECTED_POINTER` | ثابت |
| `كويستشنري_برومبتس_تشيكبوكس_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.checkbox.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_تشيكبوكس_ينفاليد_INPUT` | `questionary.prompts.checkbox.INVALID_INPUT` | ثابت |
| `كويستشنري_برومبتس_راوسيليكت_افتراضي_سيليكتيد_بوينتير` | `questionary.prompts.rawselect.DEFAULT_SELECTED_POINTER` | ثابت |
| `كويستشنري_برومبتس_راوسيليكت_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.rawselect.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_سيليكت_افتراضي_سيليكتيد_بوينتير` | `questionary.prompts.select.DEFAULT_SELECTED_POINTER` | ثابت |
| `كويستشنري_برومبتس_سيليكت_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.select.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_كومون_افتراضي_سيليكتيد_بوينتير` | `questionary.prompts.common.DEFAULT_SELECTED_POINTER` | ثابت |
| `كويستشنري_برومبتس_كومون_ينديكاتور_سيليكتيد` | `questionary.prompts.common.INDICATOR_SELECTED` | ثابت |
| `كويستشنري_برومبتس_كومون_ينديكاتور_ونسيليكتيد` | `questionary.prompts.common.INDICATOR_UNSELECTED` | ثابت |
| `كويستشنري_برومبتس_كومون_ينفاليد_INPUT` | `questionary.prompts.common.INVALID_INPUT` | ثابت |
| `كويستشنري_برومبتس_كونفيرم_NO` | `questionary.prompts.confirm.NO` | ثابت |
| `كويستشنري_برومبتس_كونفيرم_NO_OR_YES` | `questionary.prompts.confirm.NO_OR_YES` | ثابت |
| `كويستشنري_برومبتس_كونفيرم_YES` | `questionary.prompts.confirm.YES` | ثابت |
| `كويستشنري_برومبتس_كونفيرم_YES_OR_NO` | `questionary.prompts.confirm.YES_OR_NO` | ثابت |
| `كويستشنري_برومبتس_كونفيرم_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.confirm.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_مسار_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.path.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_نص_افتراضي_كويستيون_بريفيكس` | `questionary.prompts.text.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_برومبتس_نص_ينستروكتيون_مولتيلين` | `questionary.prompts.text.INSTRUCTION_MULTILINE` | ثابت |
| `كويستشنري_كونستانتس_NO` | `questionary.constants.NO` | ثابت |
| `كويستشنري_كونستانتس_NO_OR_YES` | `questionary.constants.NO_OR_YES` | ثابت |
| `كويستشنري_كونستانتس_YES` | `questionary.constants.YES` | ثابت |
| `كويستشنري_كونستانتس_YES_OR_NO` | `questionary.constants.YES_OR_NO` | ثابت |
| `كويستشنري_كونستانتس_افتراضي_KBI_ميساج` | `questionary.constants.DEFAULT_KBI_MESSAGE` | ثابت |
| `كويستشنري_كونستانتس_افتراضي_سيليكتيد_بوينتير` | `questionary.constants.DEFAULT_SELECTED_POINTER` | ثابت |
| `كويستشنري_كونستانتس_افتراضي_كويستيون_بريفيكس` | `questionary.constants.DEFAULT_QUESTION_PREFIX` | ثابت |
| `كويستشنري_كونستانتس_ينديكاتور_سيليكتيد` | `questionary.constants.INDICATOR_SELECTED` | ثابت |
| `كويستشنري_كونستانتس_ينديكاتور_ونسيليكتيد` | `questionary.constants.INDICATOR_UNSELECTED` | ثابت |
| `كويستشنري_كونستانتس_ينستروكتيون_مولتيلين` | `questionary.constants.INSTRUCTION_MULTILINE` | ثابت |
| `كويستشنري_كونستانتس_ينفاليد_INPUT` | `questionary.constants.INVALID_INPUT` | ثابت |
| `كويستشنري_كويستيون_افتراضي_KBI_ميساج` | `questionary.question.DEFAULT_KBI_MESSAGE` | ثابت |
| `كويستشنري_وتيلس_اكتيفاتيد_ASYNC_MODE` | `questionary.utils.ACTIVATED_ASYNC_MODE` | ثابت |
