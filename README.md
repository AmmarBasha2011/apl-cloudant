# مكتبة cloudant للغة APL

مكتبة cloudant للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cloudant`.

## التثبيت

```
عمار مكتبة تحميل cloudant
```

أو من داخل مشروعك:

```apl
استورد cloudant
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cloudant`، فلازم تكون متسطبة:

```
pip install cloudant
```

## الكلمات اللي بتضيفها

**183 عنصراً عربياً** (الدوال: 174، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاودانت_ادابتيرس_ريبلي_429_ادابتير` | `cloudant.adapters.Replay429Adapter` | دالة |
| `كلاودانت_خطأ_كلاودانت_ارجومينت_خطأ` | `cloudant.error.CloudantArgumentError` | دالة |
| `كلاودانت_خطأ_كلاودانت_استثناء` | `cloudant.error.CloudantException` | دالة |
| `كلاودانت_خطأ_كلاودانت_داتاباس_استثناء` | `cloudant.error.CloudantDatabaseException` | دالة |
| `كلاودانت_خطأ_كلاودانت_دوكومينت_استثناء` | `cloudant.error.CloudantDocumentException` | دالة |
| `كلاودانت_خطأ_كلاودانت_ديسيجن_دوكومينت_استثناء` | `cloudant.error.CloudantDesignDocumentException` | دالة |
| `كلاودانت_خطأ_كلاودانت_ريبليكاتور_استثناء` | `cloudant.error.CloudantReplicatorException` | دالة |
| `كلاودانت_خطأ_كلاودانت_عرض_استثناء` | `cloudant.error.CloudantViewException` | دالة |
| `كلاودانت_خطأ_كلاودانت_فهرس_استثناء` | `cloudant.error.CloudantIndexException` | دالة |
| `كلاودانت_خطأ_كلاودانت_فيد_استثناء` | `cloudant.error.CloudantFeedException` | دالة |
| `كلاودانت_خطأ_كلاودانت_كلينت_استثناء` | `cloudant.error.CloudantClientException` | دالة |
| `كلاودانت_خطأ_نتيجة_استثناء` | `cloudant.error.ResultException` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس` | `cloudant.database.CouchDatabase` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_إنشاء` | `cloudant.database.CouchDatabase.create` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_إنشاء_دوكومينت` | `cloudant.database.CouchDatabase.create_document` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_إنشاء_كويري_فهرس` | `cloudant.database.CouchDatabase.create_query_index` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_احذف` | `cloudant.database.CouchDatabase.delete` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_احذف_كويري_فهرس` | `cloudant.database.CouchDatabase.delete_query_index` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_بارتيتيونيد_كل_دوكس` | `cloudant.database.CouchDatabase.partitioned_all_docs` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_بولك_دوكس` | `cloudant.database.CouchDatabase.bulk_docs` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_تشانجيس` | `cloudant.database.CouchDatabase.changes` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جديد_دوكومينت` | `cloudant.database.CouchDatabase.new_document` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب` | `cloudant.database.CouchDatabase.get` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_بارتيتيونيد_عرض_نتيجة` | `cloudant.database.CouchDatabase.get_partitioned_view_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_بارتيتيونيد_كويري_نتيجة` | `cloudant.database.CouchDatabase.get_partitioned_query_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_ديسيجن_دوكومينت` | `cloudant.database.CouchDatabase.get_design_document` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_ريفيسيون_حد` | `cloudant.database.CouchDatabase.get_revision_limit` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_سيكوريتي_دوكومينت` | `cloudant.database.CouchDatabase.get_security_document` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_شو_فونكتيون_نتيجة` | `cloudant.database.CouchDatabase.get_show_function_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_عرض_نتيجة` | `cloudant.database.CouchDatabase.get_view_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_قائمة_فونكتيون_نتيجة` | `cloudant.database.CouchDatabase.get_list_function_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_كويري_نتيجة` | `cloudant.database.CouchDatabase.get_query_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_جلب_كويري_ينديكسيس` | `cloudant.database.CouchDatabase.get_query_indexes` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_حدّث_هاندلير_نتيجة` | `cloudant.database.CouchDatabase.update_handler_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_داتاباس_قسّم_ورل` | `cloudant.database.CouchDatabase.database_partition_url` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_دوك_عدد` | `cloudant.database.CouchDatabase.doc_count` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_ديسيجن_دوكومينتس` | `cloudant.database.CouchDatabase.design_documents` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_ريفيسيونس_ديف` | `cloudant.database.CouchDatabase.revisions_diff` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_ضبط_ريفيسيون_حد` | `cloudant.database.CouchDatabase.set_revision_limit` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_عرض_كلينوب` | `cloudant.database.CouchDatabase.view_cleanup` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_قائمة_ديسيجن_دوكومينتس` | `cloudant.database.CouchDatabase.list_design_documents` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_قسّم_ميتاداتا` | `cloudant.database.CouchDatabase.partition_metadata` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_كل_دوكس` | `cloudant.database.CouchDatabase.all_docs` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_كوستوم_نتيجة` | `cloudant.database.CouchDatabase.custom_result` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_مفاتيح` | `cloudant.database.CouchDatabase.keys` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_ميتاداتا` | `cloudant.database.CouchDatabase.metadata` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_ميسينج_ريفيسيونس` | `cloudant.database.CouchDatabase.missing_revisions` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_يكسيستس` | `cloudant.database.CouchDatabase.exists` | دالة |
| `كلاودانت_داتاباس_كاوتش_داتاباس_ينفينيت_تشانجيس` | `cloudant.database.CouchDatabase.infinite_changes` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس` | `cloudant.database.CloudantDatabase` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس_جلب_بارتيتيونيد_سيرتش_نتيجة` | `cloudant.database.CloudantDatabase.get_partitioned_search_result` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس_جلب_سيرتش_نتيجة` | `cloudant.database.CloudantDatabase.get_search_result` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس_سيكوريتي_دوكومينت` | `cloudant.database.CloudantDatabase.security_document` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس_شار_داتاباس` | `cloudant.database.CloudantDatabase.share_database` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس_شاردس` | `cloudant.database.CloudantDatabase.shards` | دالة |
| `كلاودانت_داتاباس_كلاودانت_داتاباس_ونشار_داتاباس` | `cloudant.database.CloudantDatabase.unshare_database` | دالة |
| `كلاودانت_دوكومينت_دوكومينت` | `cloudant.document.Document` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_إنشاء` | `cloudant.document.Document.create` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_احذف` | `cloudant.document.Document.delete` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_احذف_اتاتشمينت` | `cloudant.document.Document.delete_attachment` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_بوت_اتاتشمينت` | `cloudant.document.Document.put_attachment` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_جسون` | `cloudant.document.Document.json` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_جلب_اتاتشمينت` | `cloudant.document.Document.get_attachment` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_حدّث_فيلد` | `cloudant.document.Document.update_field` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_ساف` | `cloudant.document.Document.save` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_فيتش` | `cloudant.document.Document.fetch` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_فيلد_ضبط` | `cloudant.document.Document.field_set` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_قائمة_فيلد_ألحق` | `cloudant.document.Document.list_field_append` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_قائمة_فيلد_احذف` | `cloudant.document.Document.list_field_remove` | دالة |
| `كلاودانت_دوكومينت_دوكومينت_يكسيستس` | `cloudant.document.Document.exists` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت` | `cloudant.design_document.DesignDocument` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_سيرتش_فهرس` | `cloudant.design_document.DesignDocument.add_search_index` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_شو_فونكتيون` | `cloudant.design_document.DesignDocument.add_show_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_عرض` | `cloudant.design_document.DesignDocument.add_view` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_قائمة_فونكتيون` | `cloudant.design_document.DesignDocument.add_list_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_شو_فونكتيون` | `cloudant.design_document.DesignDocument.delete_show_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_عرض` | `cloudant.design_document.DesignDocument.delete_view` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_فهرس` | `cloudant.design_document.DesignDocument.delete_index` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_قائمة_فونكتيون` | `cloudant.design_document.DesignDocument.delete_list_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_شو_فونكتيون` | `cloudant.design_document.DesignDocument.get_show_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_عرض` | `cloudant.design_document.DesignDocument.get_view` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_فهرس` | `cloudant.design_document.DesignDocument.get_index` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_قائمة_فونكتيون` | `cloudant.design_document.DesignDocument.get_list_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_سيرتش_فهرس` | `cloudant.design_document.DesignDocument.update_search_index` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_شو_فونكتيون` | `cloudant.design_document.DesignDocument.update_show_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_عرض` | `cloudant.design_document.DesignDocument.update_view` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_قائمة_فونكتيون` | `cloudant.design_document.DesignDocument.update_list_function` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_دوكومينت_قسّم_ورل` | `cloudant.design_document.DesignDocument.document_partition_url` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_ساف` | `cloudant.design_document.DesignDocument.save` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_سيرتش_ديسك_حجم` | `cloudant.design_document.DesignDocument.search_disk_size` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_سيرتش_معلومات` | `cloudant.design_document.DesignDocument.search_info` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_فيتش` | `cloudant.design_document.DesignDocument.fetch` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_شو_فونكتيونس` | `cloudant.design_document.DesignDocument.list_show_functions` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_عروض` | `cloudant.design_document.DesignDocument.list_views` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_قائمة_فونكتيونس` | `cloudant.design_document.DesignDocument.list_list_functions` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_ينديكسيس` | `cloudant.design_document.DesignDocument.list_indexes` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_معلومات` | `cloudant.design_document.DesignDocument.info` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرشوس` | `cloudant.design_document.DesignDocument.itershows` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرفيوس` | `cloudant.design_document.DesignDocument.iterviews` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرليستس` | `cloudant.design_document.DesignDocument.iterlists` | دالة |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرينديكسيس` | `cloudant.design_document.DesignDocument.iterindexes` | دالة |
| `كلاودانت_ريبليكاتور_ريبليكاتور` | `cloudant.replicator.Replicator` | دالة |
| `كلاودانت_ريبليكاتور_ريبليكاتور_إنشاء_ريبليكاتيون` | `cloudant.replicator.Replicator.create_replication` | دالة |
| `كلاودانت_ريبليكاتور_ريبليكاتور_إيقاف_ريبليكاتيون` | `cloudant.replicator.Replicator.stop_replication` | دالة |
| `كلاودانت_ريبليكاتور_ريبليكاتور_ريبليكاتيون_حالة` | `cloudant.replicator.Replicator.replication_state` | دالة |
| `كلاودانت_ريبليكاتور_ريبليكاتور_فولو_ريبليكاتيون` | `cloudant.replicator.Replicator.follow_replication` | دالة |
| `كلاودانت_ريبليكاتور_ريبليكاتور_قائمة_ريبليكاتيونس` | `cloudant.replicator.Replicator.list_replications` | دالة |
| `كلاودانت_ستشيدولير_ستشيدولير` | `cloudant.scheduler.Scheduler` | دالة |
| `كلاودانت_ستشيدولير_ستشيدولير_جلب_دوك` | `cloudant.scheduler.Scheduler.get_doc` | دالة |
| `كلاودانت_ستشيدولير_ستشيدولير_قائمة_جوبس` | `cloudant.scheduler.Scheduler.list_jobs` | دالة |
| `كلاودانت_ستشيدولير_ستشيدولير_قائمة_دوكس` | `cloudant.scheduler.Scheduler.list_docs` | دالة |
| `كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت` | `cloudant.security_document.SecurityDocument` | دالة |
| `كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت_جسون` | `cloudant.security_document.SecurityDocument.json` | دالة |
| `كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت_ساف` | `cloudant.security_document.SecurityDocument.save` | دالة |
| `كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت_فيتش` | `cloudant.security_document.SecurityDocument.fetch` | دالة |
| `كلاودانت_عرض_عرض` | `cloudant.view.View` | دالة |
| `كلاودانت_عرض_عرض_كوستوم_نتيجة` | `cloudant.view.View.custom_result` | دالة |
| `كلاودانت_عرض_كويري_فهرس_عرض` | `cloudant.view.QueryIndexView` | دالة |
| `كلاودانت_عرض_كويري_فهرس_عرض_كوستوم_نتيجة` | `cloudant.view.QueryIndexView.custom_result` | دالة |
| `كلاودانت_فهرس_سبيسيال_فهرس` | `cloudant.index.SpecialIndex` | دالة |
| `كلاودانت_فهرس_سبيسيال_فهرس_إنشاء` | `cloudant.index.SpecialIndex.create` | دالة |
| `كلاودانت_فهرس_سبيسيال_فهرس_احذف` | `cloudant.index.SpecialIndex.delete` | دالة |
| `كلاودانت_فهرس_فهرس` | `cloudant.index.Index` | دالة |
| `كلاودانت_فهرس_فهرس_إنشاء` | `cloudant.index.Index.create` | دالة |
| `كلاودانت_فهرس_فهرس_احذف` | `cloudant.index.Index.delete` | دالة |
| `كلاودانت_فهرس_فهرس_اس_ا_قاموس` | `cloudant.index.Index.as_a_dict` | دالة |
| `كلاودانت_فهرس_نص_فهرس` | `cloudant.index.TextIndex` | دالة |
| `كلاودانت_فيد_فيد` | `cloudant.feed.Feed` | دالة |
| `كلاودانت_فيد_فيد_إيقاف` | `cloudant.feed.Feed.stop` | دالة |
| `كلاودانت_فيد_فيد_التالي` | `cloudant.feed.Feed.next` | دالة |
| `كلاودانت_فيد_ينفينيت_فيد` | `cloudant.feed.InfiniteFeed` | دالة |
| `كلاودانت_فيد_ينفينيت_فيد_التالي` | `cloudant.feed.InfiniteFeed.next` | دالة |
| `كلاودانت_كاوتشدب` | `cloudant.couchdb` | دالة |
| `كلاودانت_كاوتشدب_ادمين_بارتي` | `cloudant.couchdb_admin_party` | دالة |
| `كلاودانت_كلاودانت` | `cloudant.cloudant` | دالة |
| `كلاودانت_كلاودانت_بلويميكس` | `cloudant.cloudant_bluemix` | دالة |
| `كلاودانت_كلاودانت_يام` | `cloudant.cloudant_iam` | دالة |
| `كلاودانت_كلينت_كاوتش_DB` | `cloudant.client.CouchDB` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_إنشاء_داتاباس` | `cloudant.client.CouchDB.create_database` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_احذف_داتاباس` | `cloudant.client.CouchDB.delete_database` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_باسيك_اوث_نص` | `cloudant.client.CouchDB.basic_auth_str` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_تشانج_كريدينتيالس` | `cloudant.client.CouchDB.change_credentials` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_جلب` | `cloudant.client.CouchDB.get` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_دب_وبداتيس` | `cloudant.client.CouchDB.db_updates` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_ديسكونيكت` | `cloudant.client.CouchDB.disconnect` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_سيسيون` | `cloudant.client.CouchDB.session` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_سيسيون_كوكي` | `cloudant.client.CouchDB.session_cookie` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_سيسيون_لوجاوت` | `cloudant.client.CouchDB.session_logout` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_سيسيون_لوجين` | `cloudant.client.CouchDB.session_login` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_فيتوريس` | `cloudant.client.CouchDB.features` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_كل_دبس` | `cloudant.client.CouchDB.all_dbs` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_كونيكت` | `cloudant.client.CouchDB.connect` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_مفاتيح` | `cloudant.client.CouchDB.keys` | دالة |
| `كلاودانت_كلينت_كاوتش_DB_ميتاداتا` | `cloudant.client.CouchDB.metadata` | دالة |
| `كلاودانت_كلينت_كلاودانت` | `cloudant.client.Cloudant` | دالة |
| `كلاودانت_كلينت_كلاودانت_بلويميكس` | `cloudant.client.Cloudant.bluemix` | دالة |
| `كلاودانت_كلينت_كلاودانت_بيل` | `cloudant.client.Cloudant.bill` | دالة |
| `كلاودانت_كلينت_كلاودانت_جينيرات_ابي_مفتاح` | `cloudant.client.Cloudant.generate_api_key` | دالة |
| `كلاودانت_كلينت_كلاودانت_حدّث_كورس_كونفيجوراتيون` | `cloudant.client.Cloudant.update_cors_configuration` | دالة |
| `كلاودانت_كلينت_كلاودانت_دب_وبداتيس` | `cloudant.client.Cloudant.db_updates` | دالة |
| `كلاودانت_كلينت_كلاودانت_ديسابل_كورس` | `cloudant.client.Cloudant.disable_cors` | دالة |
| `كلاودانت_كلينت_كلاودانت_ريكويستس_وساج` | `cloudant.client.Cloudant.requests_usage` | دالة |
| `كلاودانت_كلينت_كلاودانت_شاريد_داتاباسيس` | `cloudant.client.Cloudant.shared_databases` | دالة |
| `كلاودانت_كلينت_كلاودانت_فولوم_وساج` | `cloudant.client.Cloudant.volume_usage` | دالة |
| `كلاودانت_كلينت_كلاودانت_كورس_كونفيجوراتيون` | `cloudant.client.Cloudant.cors_configuration` | دالة |
| `كلاودانت_كلينت_كلاودانت_كورس_وريجينس` | `cloudant.client.Cloudant.cors_origins` | دالة |
| `كلاودانت_كلينت_كلاودانت_يام` | `cloudant.client.Cloudant.iam` | دالة |
| `كلاودانت_كلينت_كلاودانت_ينفينيت_دب_وبداتيس` | `cloudant.client.Cloudant.infinite_db_updates` | دالة |
| `كلاودانت_كويري_كويري` | `cloudant.query.Query` | دالة |
| `كلاودانت_كويري_كويري_كوستوم_نتيجة` | `cloudant.query.Query.custom_result` | دالة |
| `كلاودانت_نتيجة_كويري_نتيجة` | `cloudant.result.QueryResult` | دالة |
| `كلاودانت_نتيجة_نتيجة` | `cloudant.result.Result` | دالة |
| `كلاودانت_نتيجة_نتيجة_حسب_مفتاح` | `cloudant.result.ResultByKey` | دالة |
| `كلاودانت_نتيجة_نتيجة_كل` | `cloudant.result.Result.all` | دالة |
| `كلاودانت_داتاباس_JSON_INDEX_TYPE` | `cloudant.database.JSON_INDEX_TYPE` | ثابت |
| `كلاودانت_داتاباس_TEXT_INDEX_TYPE` | `cloudant.database.TEXT_INDEX_TYPE` | ثابت |
| `كلاودانت_داتاباس_سبيسيال_INDEX_TYPE` | `cloudant.database.SPECIAL_INDEX_TYPE` | ثابت |
| `كلاودانت_ديسيجن_دوكومينت_QUERY_لانجواج` | `cloudant.design_document.QUERY_LANGUAGE` | ثابت |
| `كلاودانت_ديسيجن_دوكومينت_ديسيجن_بريفيكس` | `cloudant.design_document.DESIGN_PREFIX` | ثابت |
| `كلاودانت_فهرس_JSON_INDEX_TYPE` | `cloudant.index.JSON_INDEX_TYPE` | ثابت |
| `كلاودانت_فهرس_TEXT_INDEX_TYPE` | `cloudant.index.TEXT_INDEX_TYPE` | ثابت |
| `كلاودانت_فهرس_سبيسيال_INDEX_TYPE` | `cloudant.index.SPECIAL_INDEX_TYPE` | ثابت |
| `كلاودانت_كلينت_USER_AGENT` | `cloudant.client.USER_AGENT` | ثابت |
