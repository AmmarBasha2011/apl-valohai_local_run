"""مولّد تلقائياً — مكتبة valohai_local_run لـ APL.

مكتبة valohai_local_run للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية valohai_local_run، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALOHAI_LOCAL_RUN_FUNCS = {
    "فالوهي_لوكال_شغّل_تي_تي_سباون": "valohai_local_run.tee.tee_spawn",
    "فالوهي_لوكال_شغّل_دونلود_دونلود_ورل": "valohai_local_run.download.download_url",
    "فالوهي_لوكال_شغّل_كلي_أضف_ستيب_ارجومينتس": "valohai_local_run.cli.add_step_arguments",
    "فالوهي_لوكال_شغّل_كلي_جلب_ارجومينت_بارسير": "valohai_local_run.cli.get_argument_parser",
    "فالوهي_لوكال_شغّل_كلي_ريسولف_كوميت_اند_إعداد": "valohai_local_run.cli.resolve_commit_and_config",
    "فالوهي_لوكال_شغّل_كلي_كلي": "valohai_local_run.cli.cli",
    "فالوهي_لوكال_شغّل_وتيلس_جلب_عشوائي_نص": "valohai_local_run.utils.get_random_string",
    "فالوهي_لوكال_شغّل_وتيلس_طابق_بريفيكس": "valohai_local_run.utils.match_prefix",
    "فالوهي_لوكال_شغّل_وتيلس_طابق_ستيب": "valohai_local_run.utils.match_step",
    "فالوهي_لوكال_شغّل_وتيلس_ينسور_ماكيديرس": "valohai_local_run.utils.ensure_makedirs",
    "فالوهي_لوكال_شغّل_يكسكس_باد_وساج": "valohai_local_run.excs.BadUsage",
    "فالوهي_لوكال_شغّل_يكسيكوتور_بويلد_فولوم_بارامس": "valohai_local_run.executor.build_volume_params",
    "فالوهي_لوكال_شغّل_يكسيكوتور_بويلد_ينف_بارامس": "valohai_local_run.executor.build_env_params",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور": "valohai_local_run.executor.LocalExecutor",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_اكتب_ميتاداتا_ملف": "valohai_local_run.executor.LocalExecutor.write_metadata_file",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_بريبار": "valohai_local_run.executor.LocalExecutor.prepare",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_برينت_ريبورت": "valohai_local_run.executor.LocalExecutor.print_report",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_بويلد_دوكير_كوماند": "valohai_local_run.executor.LocalExecutor.build_docker_command",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_بويلد_فولوم_بارامس": "valohai_local_run.executor.LocalExecutor.build_volume_params",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_جلب_ميتاداتا_بلوب": "valohai_local_run.executor.LocalExecutor.get_metadata_blob",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_كلون_ريبو": "valohai_local_run.executor.LocalExecutor.clone_repo",
    "فالوهي_لوكال_شغّل_يكسيكوتور_لوكال_يكسيكوتور_يكسيكوت": "valohai_local_run.executor.LocalExecutor.execute",
    "فالوهي_لوكال_شغّل_ينبوتس_بريبار_ينبوتس": "valohai_local_run.inputs.prepare_inputs",
}

VALOHAI_LOCAL_RUN_CONSTS = {
    "فالوهي_لوكال_شغّل_كلي_افتراضي_اوتبوت_ROOT": "valohai_local_run.cli.DEFAULT_OUTPUT_ROOT",
    "فالوهي_لوكال_شغّل_كومبات_PY3": "valohai_local_run.compat.PY3",
    "فالوهي_لوكال_شغّل_كونستس_افتراضي_اوتبوت_ROOT": "valohai_local_run.consts.DEFAULT_OUTPUT_ROOT",
    "فالوهي_لوكال_شغّل_كونستس_ستداوت_LOG_NAME": "valohai_local_run.consts.STDOUT_LOG_NAME",
    "فالوهي_لوكال_شغّل_كونستس_ستدير_LOG_NAME": "valohai_local_run.consts.STDERR_LOG_NAME",
    "فالوهي_لوكال_شغّل_كونستس_يكسيكوتيون_ميتاداتا_JSON_NAME": "valohai_local_run.consts.EXECUTION_METADATA_JSON_NAME",
    "فالوهي_لوكال_شغّل_يكسيكوتور_ستداوت_LOG_NAME": "valohai_local_run.executor.STDOUT_LOG_NAME",
    "فالوهي_لوكال_شغّل_يكسيكوتور_ستدير_LOG_NAME": "valohai_local_run.executor.STDERR_LOG_NAME",
    "فالوهي_لوكال_شغّل_يكسيكوتور_يكسيكوتيون_ميتاداتا_JSON_NAME": "valohai_local_run.executor.EXECUTION_METADATA_JSON_NAME",
}

IMPORT_MODULES = ['valohai_local_run', 'valohai_local_run.cli', 'valohai_local_run.compat', 'valohai_local_run.consts', 'valohai_local_run.download', 'valohai_local_run.excs', 'valohai_local_run.executor', 'valohai_local_run.inputs', 'valohai_local_run.tee', 'valohai_local_run.utils']
IMPORT_CHECK = r"(?<![\w.])(?:valohai_local_run)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALOHAI_LOCAL_RUN_HELP = [
    "# valohai_local_run - مكتبة valohai_local_run للغة APL",
]

_VALOHAI_LOCAL_RUN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _valohai_local_run_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALOHAI_LOCAL_RUN_CONSTS:
        return VALOHAI_LOCAL_RUN_CONSTS[word]
    if word in VALOHAI_LOCAL_RUN_FUNCS:
        return VALOHAI_LOCAL_RUN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALOHAI_LOCAL_RUN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALOHAI_LOCAL_RUN_TOKEN.sub(_valohai_local_run_replace, text)
