Last updated: 2026-12-11

# مكتبة eventsourcing_sqlalchemy للغة APL

مكتبة eventsourcing_sqlalchemy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `eventsourcing_sqlalchemy`.

## التثبيت

```
عمار مكتبة تحميل eventsourcing_sqlalchemy
```

أو من داخل مشروعك:

```apl
استورد eventsourcing_sqlalchemy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `eventsourcing_sqlalchemy`، فلازم تكون متسطبة:

```
pip install eventsourcing-sqlalchemy
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 35، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور` | `eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore` | دالة |
| `يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ترانساكتيون` | `eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.transaction` | دالة |
| `يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_جلب_كونيكتيون` | `eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.get_connection` | دالة |
| `يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ديفين_ريكورد_كلاس` | `eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.define_record_class` | دالة |
| `يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ضبط_سكوبيد_سيسيون` | `eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.set_scoped_session` | دالة |
| `يفينتساورسينج_سقلالتشيمي_داتاستور_SQL_التشيمي_داتاستور_ينيت_سقليت_وال_نمط` | `eventsourcing_sqlalchemy.datastore.SQLAlchemyDatastore.init_sqlite_wal_mode` | دالة |
| `يفينتساورسينج_سقلالتشيمي_داتاستور_ترانساكتيون` | `eventsourcing_sqlalchemy.datastore.Transaction` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_أدرج_يفينتس` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.insert_events` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_أقصى_نوتيفيكاتيون_يد` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.max_notification_id` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_سوبسكريب` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.subscribe` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ابليكاتيون_ريكوردير_سيليكت_نوتيفيكاتيونس` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyApplicationRecorder.select_notifications` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_اجريجات_ريكوردير` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyAggregateRecorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_اجريجات_ريكوردير_أدرج_يفينتس` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyAggregateRecorder.insert_events` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_اجريجات_ريكوردير_سيليكت_يفينتس` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyAggregateRecorder.select_events` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_بروسيس_ريكوردير` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyProcessRecorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير_أدرج_تراكينج` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder.insert_tracking` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير_أقصى_تراكينج_يد` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder.max_tracking_id` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_تراكينج_ريكوردير_إنشاء_تابل` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyTrackingRecorder.create_table` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_إنشاء_تابل` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.create_table` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_ترانساكتيون` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.transaction` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_تشيك_يدينتيفير_طول` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.check_identifier_length` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_سوبسكريبتيون` | `eventsourcing_sqlalchemy.recorders.SQLAlchemySubscription` | دالة |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory` | دالة |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_ابليكاتيون_ريكوردير` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.application_recorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_اجريجات_ريكوردير` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.aggregate_recorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_بروسيس_ريكوردير` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.process_recorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_تراكينج_ريكوردير` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.tracking_recorder` | دالة |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_ينف_إنشاء_تابل` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.env_create_table` | دالة |
| `يفينتساورسينج_سقلالتشيمي_موديلس_ستوريد_يفينت_ريكورد` | `eventsourcing_sqlalchemy.models.StoredEventRecord` | دالة |
| `يفينتساورسينج_سقلالتشيمي_موديلس_سنابشوت_ريكورد` | `eventsourcing_sqlalchemy.models.SnapshotRecord` | دالة |
| `يفينتساورسينج_سقلالتشيمي_موديلس_نوتيفيكاتيون_تراكينج_ريكورد` | `eventsourcing_sqlalchemy.models.NotificationTrackingRecord` | دالة |
| `يفينتساورسينج_سقلالتشيمي_موديلس_يفينت_ريكورد` | `eventsourcing_sqlalchemy.models.EventRecord` | دالة |
| `يفينتساورسينج_سقلالتشيمي_ريكورديرس_SQL_التشيمي_ريكوردير_بوستجريس_MAX_يدينتيفير_LEN` | `eventsourcing_sqlalchemy.recorders.SQLAlchemyRecorder.POSTGRES_MAX_IDENTIFIER_LEN` | ثابت |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_إنشاء_TABLE` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.CREATE_TABLE` | ثابت |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_URL` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_URL` | ثابت |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_اوتوفلوش` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_AUTOFLUSH` | ثابت |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_ستشيما` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_SCHEMA` | ثابت |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_سكوبيد_سيسيون_TOPIC` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_SCOPED_SESSION_TOPIC` | ثابت |
| `يفينتساورسينج_سقلالتشيمي_فاكتوري_SQL_التشيمي_فاكتوري_سقلالتشيمي_كونيكتيون_كريتور_TOPIC` | `eventsourcing_sqlalchemy.factory.SQLAlchemyFactory.SQLALCHEMY_CONNECTION_CREATOR_TOPIC` | ثابت |
