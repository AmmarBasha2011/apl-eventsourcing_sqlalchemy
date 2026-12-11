"""مولّد تلقائياً — مكتبة eventsourcing_sqlalchemy لـ APL.

مكتبة eventsourcing_sqlalchemy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eventsourcing_sqlalchemy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVENTSOURCING_SQLALCHEMY_FUNCS = {
    "يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور": "eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore",
    "يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ترانساكتيون": "eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.transaction",
    "يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_جلب_كونيكتيون": "eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.get_connection",
    "يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ديفين_ريكورد_كلاس": "eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.define_record_class",
    "يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ضبط_سكوبيد_سيسيون": "eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.set_scoped_session",
    "يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ينيت_سقليت_وال_نمط": "eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.init_sqlite_wal_mode",
    "يفينتساورسينج_سقلالتشيمي_داتاستور_ترانساكتيون": "eventsourcing_sqlalchemy.datastore.Transaction",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير": "eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_أدرج_يفينتس": "eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.insert_events",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_أقصى_نوتيفيكاتيون_يد": "eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.max_notification_id",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_سوبسكريب": "eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.subscribe",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_سيليكت_نوتيفيكاتيونس": "eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.select_notifications",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_اجريجات_ريكوردير": "eventsourcing_sqlalchemy.recorders.SQLAlchemyAggregateRecorder",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_اجريجات_ريكوردير_أدرج_يفينتس": "eventsourcing_sqlalchemy.recorders.SQLAlchemyAggregateRecorder.insert_events",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_اجريجات_ريكوردير_سيليكت_يفينتس": "eventsourcing_sqlalchemy.recorders.SQLAlchemyAggregateRecorder.select_events",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_بروسيس_ريكوردير": "eventsourcing_sqlalchemy.recorders.SQLAlchemyProcessRecorder",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير": "eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير_أدرج_تراكينج": "eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder.insert_tracking",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير_أقصى_تراكينج_يد": "eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder.max_tracking_id",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير_إنشاء_تابل": "eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder.create_table",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير": "eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_إنشاء_تابل": "eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.create_table",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_ترانساكتيون": "eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.transaction",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_تشيك_يدينتيفير_طول": "eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.check_identifier_length",
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_سوبسكريبتيون": "eventsourcing_sqlalchemy.recorders.SQLAlchemySubscription",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_ابليكاتيون_ريكوردير": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.application_recorder",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_اجريجات_ريكوردير": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.aggregate_recorder",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_بروسيس_ريكوردير": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.process_recorder",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_تراكينج_ريكوردير": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.tracking_recorder",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_ينف_إنشاء_تابل": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.env_create_table",
    "يفينتساورسينج_سقلالتشيمي_موديلس_ستوريد_يفينت_ريكورد": "eventsourcing_sqlalchemy.models.StoredEventRecord",
    "يفينتساورسينج_سقلالتشيمي_موديلس_سنابشوت_ريكورد": "eventsourcing_sqlalchemy.models.SnapshotRecord",
    "يفينتساورسينج_سقلالتشيمي_موديلس_نوتيفيكاتيون_تراكينج_ريكورد": "eventsourcing_sqlalchemy.models.NotificationTrackingRecord",
    "يفينتساورسينج_سقلالتشيمي_موديلس_يفينت_ريكورد": "eventsourcing_sqlalchemy.models.EventRecord",
}

EVENTSOURCING_SQLALCHEMY_CONSTS = {
    "يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_بوستجريس_MAX_يدينتيفير_LEN": "eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.POSTGRES_MAX_IDENTIFIER_LEN",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_إنشاء_TABLE": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.CREATE_TABLE",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_URL": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_URL",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_اوتوفلوش": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_AUTOFLUSH",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_ستشيما": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_SCHEMA",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_سكوبيد_سيسيون_TOPIC": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_SCOPED_SESSION_TOPIC",
    "يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_كونيكتيون_كريتور_TOPIC": "eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_CONNECTION_CREATOR_TOPIC",
}

IMPORT_MODULES = ['eventsourcing_sqlalchemy', 'eventsourcing_sqlalchemy.datastore', 'eventsourcing_sqlalchemy.factory', 'eventsourcing_sqlalchemy.models', 'eventsourcing_sqlalchemy.recorders']
IMPORT_CHECK = r"(?<![\w.])(?:eventsourcing_sqlalchemy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVENTSOURCING_SQLALCHEMY_HELP = [
    "# eventsourcing_sqlalchemy - مكتبة eventsourcing_sqlalchemy للغة APL",
]

_EVENTSOURCING_SQLALCHEMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eventsourcing_sqlalchemy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVENTSOURCING_SQLALCHEMY_CONSTS:
        return EVENTSOURCING_SQLALCHEMY_CONSTS[word]
    if word in EVENTSOURCING_SQLALCHEMY_FUNCS:
        return EVENTSOURCING_SQLALCHEMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVENTSOURCING_SQLALCHEMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVENTSOURCING_SQLALCHEMY_TOKEN.sub(_eventsourcing_sqlalchemy_replace, text)
