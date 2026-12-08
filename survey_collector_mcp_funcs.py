"""مولّد تلقائياً — مكتبة survey_collector_mcp لـ APL.

مكتبة survey_collector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية survey_collector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SURVEY_COLLECTOR_MCP_FUNCS = {
    "سورفي_كوليكتور_إعداد_سيتينجس": "survey_collector.config.Settings",
    "سورفي_كوليكتور_تولس_سورفي_HITL_كلينت": "survey_collector.tools.survey.HITLClient",
    "سورفي_كوليكتور_تولس_سورفي_HITL_كلينت_سيند_اند_انتظار_ريبلي": "survey_collector.tools.survey.HITLClient.send_and_wait_reply",
    "سورفي_كوليكتور_تولس_سورفي_سورفي_كوليكتور": "survey_collector.tools.survey.SurveyCollector",
    "سورفي_كوليكتور_تولس_سورفي_سورفي_كوليكتور_كوليكت": "survey_collector.tools.survey.SurveyCollector.collect",
    "سورفي_كوليكتور_تولس_سورفي_سيند_سورفي_ميساج": "survey_collector.tools.survey.send_survey_message",
    "سورفي_كوليكتور_تولس_سورفي_كوليكت_سورفي": "survey_collector.tools.survey.collect_survey",
    "سورفي_كوليكتور_تولس_سوماري_جينيرات_سوماري": "survey_collector.tools.summary.generate_summary",
    "سورفي_كوليكتور_تولس_سوماري_سوماري_جينيراتور": "survey_collector.tools.summary.SummaryGenerator",
    "سورفي_كوليكتور_تولس_سوماري_سوماري_جينيراتور_جينيرات": "survey_collector.tools.summary.SummaryGenerator.generate",
    "سورفي_كوليكتور_تولس_كريتيريا_كريتيريا_يفالواتور": "survey_collector.tools.criteria.CriteriaEvaluator",
    "سورفي_كوليكتور_تولس_كريتيريا_كريتيريا_يفالواتور_جلب_بيندينج_ميمبيرس": "survey_collector.tools.criteria.CriteriaEvaluator.get_pending_members",
    "سورفي_كوليكتور_تولس_كريتيريا_كريتيريا_يفالواتور_يفالوات": "survey_collector.tools.criteria.CriteriaEvaluator.evaluate",
    "سورفي_كوليكتور_تولس_كريتيريا_يفالوات_كريتيريا": "survey_collector.tools.criteria.evaluate_criteria",
    "سورفي_كوليكتور_تولس_لم_جينيرات_فولو_وب_كويستيون": "survey_collector.tools.llm.generate_follow_up_question",
    "سورفي_كوليكتور_تولس_لم_فورمات_ريبليس_فور_ديسبلي": "survey_collector.tools.llm.format_replies_for_display",
    "سورفي_كوليكتور_سيرفير_تشيك_كريتيريا": "survey_collector.server.check_criteria",
    "سورفي_كوليكتور_سيرفير_جينيرات_سوماري_ريبورت": "survey_collector.server.generate_summary_report",
    "سورفي_كوليكتور_سيرفير_سيند_اند_كوليكت_ريبليس": "survey_collector.server.send_and_collect_replies",
    "سورفي_كوليكتور_سيرفير_كوليكت_سورفي_معلومات": "survey_collector.server.collect_survey_info",
    "سورفي_كوليكتور_سيرفير_مين": "survey_collector.server.main",
    "سورفي_كوليكتور_موديلس_HITL_ريبلي": "survey_collector.models.HITLReply",
    "سورفي_كوليكتور_موديلس_HITL_ريسبونس": "survey_collector.models.HITLResponse",
    "سورفي_كوليكتور_موديلس_HITL_ريكويست": "survey_collector.models.HITLRequest",
    "سورفي_كوليكتور_موديلس_راوند_نتيجة": "survey_collector.models.RoundResult",
    "سورفي_كوليكتور_موديلس_ريبلي": "survey_collector.models.Reply",
    "سورفي_كوليكتور_موديلس_سورفي_إعداد": "survey_collector.models.SurveyConfig",
    "سورفي_كوليكتور_موديلس_سورفي_ستاتوس": "survey_collector.models.SurveyStatus",
    "سورفي_كوليكتور_موديلس_سورفي_نتيجة": "survey_collector.models.SurveyResult",
    "سورفي_كوليكتور_موديلس_كريتيريا_نوع": "survey_collector.models.CriteriaType",
}

SURVEY_COLLECTOR_MCP_CONSTS = {
    "سورفي_كوليكتور_موديلس_سورفي_ستاتوس_MAX_راوندس": "survey_collector.models.SurveyStatus.MAX_ROUNDS",
    "سورفي_كوليكتور_موديلس_سورفي_ستاتوس_سوكسيس": "survey_collector.models.SurveyStatus.SUCCESS",
    "سورفي_كوليكتور_موديلس_سورفي_ستاتوس_كانسيليد": "survey_collector.models.SurveyStatus.CANCELLED",
    "سورفي_كوليكتور_موديلس_سورفي_ستاتوس_مهلة": "survey_collector.models.SurveyStatus.TIMEOUT",
    "سورفي_كوليكتور_موديلس_كريتيريا_نوع_ALL_ريبليد": "survey_collector.models.CriteriaType.ALL_REPLIED",
    "سورفي_كوليكتور_موديلس_كريتيريا_نوع_كوستوم": "survey_collector.models.CriteriaType.CUSTOM",
    "سورفي_كوليكتور_موديلس_كريتيريا_نوع_كيورد_MATCH": "survey_collector.models.CriteriaType.KEYWORD_MATCH",
    "سورفي_كوليكتور_موديلس_كريتيريا_نوع_ماجوريتي_AGREE": "survey_collector.models.CriteriaType.MAJORITY_AGREE",
    "سورفي_كوليكتور_موديلس_كريتيريا_نوع_ماجوريتي_ريبليد": "survey_collector.models.CriteriaType.MAJORITY_REPLIED",
}

IMPORT_MODULES = ['survey_collector', 'survey_collector.config', 'survey_collector.models', 'survey_collector.server', 'survey_collector.tools.criteria', 'survey_collector.tools.llm', 'survey_collector.tools.summary', 'survey_collector.tools.survey']
IMPORT_CHECK = r"(?<![\w.])(?:survey_collector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SURVEY_COLLECTOR_MCP_HELP = [
    "# survey_collector_mcp - مكتبة survey_collector للغة APL",
]

_SURVEY_COLLECTOR_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _survey_collector_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SURVEY_COLLECTOR_MCP_CONSTS:
        return SURVEY_COLLECTOR_MCP_CONSTS[word]
    if word in SURVEY_COLLECTOR_MCP_FUNCS:
        return SURVEY_COLLECTOR_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SURVEY_COLLECTOR_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SURVEY_COLLECTOR_MCP_TOKEN.sub(_survey_collector_mcp_replace, text)
