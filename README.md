# مكتبة survey_collector_mcp للغة APL

مكتبة survey_collector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `survey_collector`.

## التثبيت

```
عمار مكتبة تحميل survey_collector_mcp
```

أو من داخل مشروعك:

```apl
استورد survey_collector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `survey_collector`، فلازم تكون متسطبة:

```
pip install survey-collector-mcp
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 30، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سورفي_كوليكتور_إعداد_سيتينجس` | `survey_collector.config.Settings` | دالة |
| `سورفي_كوليكتور_تولس_سورفي_HITL_كلينت` | `survey_collector.tools.survey.HITLClient` | دالة |
| `سورفي_كوليكتور_تولس_سورفي_HITL_كلينت_سيند_اند_انتظار_ريبلي` | `survey_collector.tools.survey.HITLClient.send_and_wait_reply` | دالة |
| `سورفي_كوليكتور_تولس_سورفي_سورفي_كوليكتور` | `survey_collector.tools.survey.SurveyCollector` | دالة |
| `سورفي_كوليكتور_تولس_سورفي_سورفي_كوليكتور_كوليكت` | `survey_collector.tools.survey.SurveyCollector.collect` | دالة |
| `سورفي_كوليكتور_تولس_سورفي_سيند_سورفي_ميساج` | `survey_collector.tools.survey.send_survey_message` | دالة |
| `سورفي_كوليكتور_تولس_سورفي_كوليكت_سورفي` | `survey_collector.tools.survey.collect_survey` | دالة |
| `سورفي_كوليكتور_تولس_سوماري_جينيرات_سوماري` | `survey_collector.tools.summary.generate_summary` | دالة |
| `سورفي_كوليكتور_تولس_سوماري_سوماري_جينيراتور` | `survey_collector.tools.summary.SummaryGenerator` | دالة |
| `سورفي_كوليكتور_تولس_سوماري_سوماري_جينيراتور_جينيرات` | `survey_collector.tools.summary.SummaryGenerator.generate` | دالة |
| `سورفي_كوليكتور_تولس_كريتيريا_كريتيريا_يفالواتور` | `survey_collector.tools.criteria.CriteriaEvaluator` | دالة |
| `سورفي_كوليكتور_تولس_كريتيريا_كريتيريا_يفالواتور_جلب_بيندينج_ميمبيرس` | `survey_collector.tools.criteria.CriteriaEvaluator.get_pending_members` | دالة |
| `سورفي_كوليكتور_تولس_كريتيريا_كريتيريا_يفالواتور_يفالوات` | `survey_collector.tools.criteria.CriteriaEvaluator.evaluate` | دالة |
| `سورفي_كوليكتور_تولس_كريتيريا_يفالوات_كريتيريا` | `survey_collector.tools.criteria.evaluate_criteria` | دالة |
| `سورفي_كوليكتور_تولس_لم_جينيرات_فولو_وب_كويستيون` | `survey_collector.tools.llm.generate_follow_up_question` | دالة |
| `سورفي_كوليكتور_تولس_لم_فورمات_ريبليس_فور_ديسبلي` | `survey_collector.tools.llm.format_replies_for_display` | دالة |
| `سورفي_كوليكتور_سيرفير_تشيك_كريتيريا` | `survey_collector.server.check_criteria` | دالة |
| `سورفي_كوليكتور_سيرفير_جينيرات_سوماري_ريبورت` | `survey_collector.server.generate_summary_report` | دالة |
| `سورفي_كوليكتور_سيرفير_سيند_اند_كوليكت_ريبليس` | `survey_collector.server.send_and_collect_replies` | دالة |
| `سورفي_كوليكتور_سيرفير_كوليكت_سورفي_معلومات` | `survey_collector.server.collect_survey_info` | دالة |
| `سورفي_كوليكتور_سيرفير_مين` | `survey_collector.server.main` | دالة |
| `سورفي_كوليكتور_موديلس_HITL_ريبلي` | `survey_collector.models.HITLReply` | دالة |
| `سورفي_كوليكتور_موديلس_HITL_ريسبونس` | `survey_collector.models.HITLResponse` | دالة |
| `سورفي_كوليكتور_موديلس_HITL_ريكويست` | `survey_collector.models.HITLRequest` | دالة |
| `سورفي_كوليكتور_موديلس_راوند_نتيجة` | `survey_collector.models.RoundResult` | دالة |
| `سورفي_كوليكتور_موديلس_ريبلي` | `survey_collector.models.Reply` | دالة |
| `سورفي_كوليكتور_موديلس_سورفي_إعداد` | `survey_collector.models.SurveyConfig` | دالة |
| `سورفي_كوليكتور_موديلس_سورفي_ستاتوس` | `survey_collector.models.SurveyStatus` | دالة |
| `سورفي_كوليكتور_موديلس_سورفي_نتيجة` | `survey_collector.models.SurveyResult` | دالة |
| `سورفي_كوليكتور_موديلس_كريتيريا_نوع` | `survey_collector.models.CriteriaType` | دالة |
| `سورفي_كوليكتور_موديلس_سورفي_ستاتوس_MAX_راوندس` | `survey_collector.models.SurveyStatus.MAX_ROUNDS` | ثابت |
| `سورفي_كوليكتور_موديلس_سورفي_ستاتوس_سوكسيس` | `survey_collector.models.SurveyStatus.SUCCESS` | ثابت |
| `سورفي_كوليكتور_موديلس_سورفي_ستاتوس_كانسيليد` | `survey_collector.models.SurveyStatus.CANCELLED` | ثابت |
| `سورفي_كوليكتور_موديلس_سورفي_ستاتوس_مهلة` | `survey_collector.models.SurveyStatus.TIMEOUT` | ثابت |
| `سورفي_كوليكتور_موديلس_كريتيريا_نوع_ALL_ريبليد` | `survey_collector.models.CriteriaType.ALL_REPLIED` | ثابت |
| `سورفي_كوليكتور_موديلس_كريتيريا_نوع_كوستوم` | `survey_collector.models.CriteriaType.CUSTOM` | ثابت |
| `سورفي_كوليكتور_موديلس_كريتيريا_نوع_كيورد_MATCH` | `survey_collector.models.CriteriaType.KEYWORD_MATCH` | ثابت |
| `سورفي_كوليكتور_موديلس_كريتيريا_نوع_ماجوريتي_AGREE` | `survey_collector.models.CriteriaType.MAJORITY_AGREE` | ثابت |
| `سورفي_كوليكتور_موديلس_كريتيريا_نوع_ماجوريتي_ريبليد` | `survey_collector.models.CriteriaType.MAJORITY_REPLIED` | ثابت |
