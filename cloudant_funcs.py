"""مولّد تلقائياً — مكتبة cloudant لـ APL.

مكتبة cloudant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloudant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUDANT_FUNCS = {
    "كلاودانت_ادابتيرس_ريبلي_429_ادابتير": "cloudant.adapters.Replay429Adapter",
    "كلاودانت_خطأ_كلاودانت_ارجومينت_خطأ": "cloudant.error.CloudantArgumentError",
    "كلاودانت_خطأ_كلاودانت_استثناء": "cloudant.error.CloudantException",
    "كلاودانت_خطأ_كلاودانت_داتاباس_استثناء": "cloudant.error.CloudantDatabaseException",
    "كلاودانت_خطأ_كلاودانت_دوكومينت_استثناء": "cloudant.error.CloudantDocumentException",
    "كلاودانت_خطأ_كلاودانت_ديسيجن_دوكومينت_استثناء": "cloudant.error.CloudantDesignDocumentException",
    "كلاودانت_خطأ_كلاودانت_ريبليكاتور_استثناء": "cloudant.error.CloudantReplicatorException",
    "كلاودانت_خطأ_كلاودانت_عرض_استثناء": "cloudant.error.CloudantViewException",
    "كلاودانت_خطأ_كلاودانت_فهرس_استثناء": "cloudant.error.CloudantIndexException",
    "كلاودانت_خطأ_كلاودانت_فيد_استثناء": "cloudant.error.CloudantFeedException",
    "كلاودانت_خطأ_كلاودانت_كلينت_استثناء": "cloudant.error.CloudantClientException",
    "كلاودانت_خطأ_نتيجة_استثناء": "cloudant.error.ResultException",
    "كلاودانت_داتاباس_كاوتش_داتاباس": "cloudant.database.CouchDatabase",
    "كلاودانت_داتاباس_كاوتش_داتاباس_إنشاء": "cloudant.database.CouchDatabase.create",
    "كلاودانت_داتاباس_كاوتش_داتاباس_إنشاء_دوكومينت": "cloudant.database.CouchDatabase.create_document",
    "كلاودانت_داتاباس_كاوتش_داتاباس_إنشاء_كويري_فهرس": "cloudant.database.CouchDatabase.create_query_index",
    "كلاودانت_داتاباس_كاوتش_داتاباس_احذف": "cloudant.database.CouchDatabase.delete",
    "كلاودانت_داتاباس_كاوتش_داتاباس_احذف_كويري_فهرس": "cloudant.database.CouchDatabase.delete_query_index",
    "كلاودانت_داتاباس_كاوتش_داتاباس_بارتيتيونيد_كل_دوكس": "cloudant.database.CouchDatabase.partitioned_all_docs",
    "كلاودانت_داتاباس_كاوتش_داتاباس_بولك_دوكس": "cloudant.database.CouchDatabase.bulk_docs",
    "كلاودانت_داتاباس_كاوتش_داتاباس_تشانجيس": "cloudant.database.CouchDatabase.changes",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جديد_دوكومينت": "cloudant.database.CouchDatabase.new_document",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب": "cloudant.database.CouchDatabase.get",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_بارتيتيونيد_عرض_نتيجة": "cloudant.database.CouchDatabase.get_partitioned_view_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_بارتيتيونيد_كويري_نتيجة": "cloudant.database.CouchDatabase.get_partitioned_query_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_ديسيجن_دوكومينت": "cloudant.database.CouchDatabase.get_design_document",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_ريفيسيون_حد": "cloudant.database.CouchDatabase.get_revision_limit",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_سيكوريتي_دوكومينت": "cloudant.database.CouchDatabase.get_security_document",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_شو_فونكتيون_نتيجة": "cloudant.database.CouchDatabase.get_show_function_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_عرض_نتيجة": "cloudant.database.CouchDatabase.get_view_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_قائمة_فونكتيون_نتيجة": "cloudant.database.CouchDatabase.get_list_function_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_كويري_نتيجة": "cloudant.database.CouchDatabase.get_query_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_جلب_كويري_ينديكسيس": "cloudant.database.CouchDatabase.get_query_indexes",
    "كلاودانت_داتاباس_كاوتش_داتاباس_حدّث_هاندلير_نتيجة": "cloudant.database.CouchDatabase.update_handler_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_داتاباس_قسّم_ورل": "cloudant.database.CouchDatabase.database_partition_url",
    "كلاودانت_داتاباس_كاوتش_داتاباس_دوك_عدد": "cloudant.database.CouchDatabase.doc_count",
    "كلاودانت_داتاباس_كاوتش_داتاباس_ديسيجن_دوكومينتس": "cloudant.database.CouchDatabase.design_documents",
    "كلاودانت_داتاباس_كاوتش_داتاباس_ريفيسيونس_ديف": "cloudant.database.CouchDatabase.revisions_diff",
    "كلاودانت_داتاباس_كاوتش_داتاباس_ضبط_ريفيسيون_حد": "cloudant.database.CouchDatabase.set_revision_limit",
    "كلاودانت_داتاباس_كاوتش_داتاباس_عرض_كلينوب": "cloudant.database.CouchDatabase.view_cleanup",
    "كلاودانت_داتاباس_كاوتش_داتاباس_قائمة_ديسيجن_دوكومينتس": "cloudant.database.CouchDatabase.list_design_documents",
    "كلاودانت_داتاباس_كاوتش_داتاباس_قسّم_ميتاداتا": "cloudant.database.CouchDatabase.partition_metadata",
    "كلاودانت_داتاباس_كاوتش_داتاباس_كل_دوكس": "cloudant.database.CouchDatabase.all_docs",
    "كلاودانت_داتاباس_كاوتش_داتاباس_كوستوم_نتيجة": "cloudant.database.CouchDatabase.custom_result",
    "كلاودانت_داتاباس_كاوتش_داتاباس_مفاتيح": "cloudant.database.CouchDatabase.keys",
    "كلاودانت_داتاباس_كاوتش_داتاباس_ميتاداتا": "cloudant.database.CouchDatabase.metadata",
    "كلاودانت_داتاباس_كاوتش_داتاباس_ميسينج_ريفيسيونس": "cloudant.database.CouchDatabase.missing_revisions",
    "كلاودانت_داتاباس_كاوتش_داتاباس_يكسيستس": "cloudant.database.CouchDatabase.exists",
    "كلاودانت_داتاباس_كاوتش_داتاباس_ينفينيت_تشانجيس": "cloudant.database.CouchDatabase.infinite_changes",
    "كلاودانت_داتاباس_كلاودانت_داتاباس": "cloudant.database.CloudantDatabase",
    "كلاودانت_داتاباس_كلاودانت_داتاباس_جلب_بارتيتيونيد_سيرتش_نتيجة": "cloudant.database.CloudantDatabase.get_partitioned_search_result",
    "كلاودانت_داتاباس_كلاودانت_داتاباس_جلب_سيرتش_نتيجة": "cloudant.database.CloudantDatabase.get_search_result",
    "كلاودانت_داتاباس_كلاودانت_داتاباس_سيكوريتي_دوكومينت": "cloudant.database.CloudantDatabase.security_document",
    "كلاودانت_داتاباس_كلاودانت_داتاباس_شار_داتاباس": "cloudant.database.CloudantDatabase.share_database",
    "كلاودانت_داتاباس_كلاودانت_داتاباس_شاردس": "cloudant.database.CloudantDatabase.shards",
    "كلاودانت_داتاباس_كلاودانت_داتاباس_ونشار_داتاباس": "cloudant.database.CloudantDatabase.unshare_database",
    "كلاودانت_دوكومينت_دوكومينت": "cloudant.document.Document",
    "كلاودانت_دوكومينت_دوكومينت_إنشاء": "cloudant.document.Document.create",
    "كلاودانت_دوكومينت_دوكومينت_احذف": "cloudant.document.Document.delete",
    "كلاودانت_دوكومينت_دوكومينت_احذف_اتاتشمينت": "cloudant.document.Document.delete_attachment",
    "كلاودانت_دوكومينت_دوكومينت_بوت_اتاتشمينت": "cloudant.document.Document.put_attachment",
    "كلاودانت_دوكومينت_دوكومينت_جسون": "cloudant.document.Document.json",
    "كلاودانت_دوكومينت_دوكومينت_جلب_اتاتشمينت": "cloudant.document.Document.get_attachment",
    "كلاودانت_دوكومينت_دوكومينت_حدّث_فيلد": "cloudant.document.Document.update_field",
    "كلاودانت_دوكومينت_دوكومينت_ساف": "cloudant.document.Document.save",
    "كلاودانت_دوكومينت_دوكومينت_فيتش": "cloudant.document.Document.fetch",
    "كلاودانت_دوكومينت_دوكومينت_فيلد_ضبط": "cloudant.document.Document.field_set",
    "كلاودانت_دوكومينت_دوكومينت_قائمة_فيلد_ألحق": "cloudant.document.Document.list_field_append",
    "كلاودانت_دوكومينت_دوكومينت_قائمة_فيلد_احذف": "cloudant.document.Document.list_field_remove",
    "كلاودانت_دوكومينت_دوكومينت_يكسيستس": "cloudant.document.Document.exists",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت": "cloudant.design_document.DesignDocument",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_سيرتش_فهرس": "cloudant.design_document.DesignDocument.add_search_index",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_شو_فونكتيون": "cloudant.design_document.DesignDocument.add_show_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_عرض": "cloudant.design_document.DesignDocument.add_view",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_أضف_قائمة_فونكتيون": "cloudant.design_document.DesignDocument.add_list_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_شو_فونكتيون": "cloudant.design_document.DesignDocument.delete_show_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_عرض": "cloudant.design_document.DesignDocument.delete_view",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_فهرس": "cloudant.design_document.DesignDocument.delete_index",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_احذف_قائمة_فونكتيون": "cloudant.design_document.DesignDocument.delete_list_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_شو_فونكتيون": "cloudant.design_document.DesignDocument.get_show_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_عرض": "cloudant.design_document.DesignDocument.get_view",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_فهرس": "cloudant.design_document.DesignDocument.get_index",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_جلب_قائمة_فونكتيون": "cloudant.design_document.DesignDocument.get_list_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_سيرتش_فهرس": "cloudant.design_document.DesignDocument.update_search_index",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_شو_فونكتيون": "cloudant.design_document.DesignDocument.update_show_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_عرض": "cloudant.design_document.DesignDocument.update_view",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_حدّث_قائمة_فونكتيون": "cloudant.design_document.DesignDocument.update_list_function",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_دوكومينت_قسّم_ورل": "cloudant.design_document.DesignDocument.document_partition_url",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_ساف": "cloudant.design_document.DesignDocument.save",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_سيرتش_ديسك_حجم": "cloudant.design_document.DesignDocument.search_disk_size",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_سيرتش_معلومات": "cloudant.design_document.DesignDocument.search_info",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_فيتش": "cloudant.design_document.DesignDocument.fetch",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_شو_فونكتيونس": "cloudant.design_document.DesignDocument.list_show_functions",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_عروض": "cloudant.design_document.DesignDocument.list_views",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_قائمة_فونكتيونس": "cloudant.design_document.DesignDocument.list_list_functions",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_قائمة_ينديكسيس": "cloudant.design_document.DesignDocument.list_indexes",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_معلومات": "cloudant.design_document.DesignDocument.info",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرشوس": "cloudant.design_document.DesignDocument.itershows",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرفيوس": "cloudant.design_document.DesignDocument.iterviews",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرليستس": "cloudant.design_document.DesignDocument.iterlists",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_دوكومينت_يتيرينديكسيس": "cloudant.design_document.DesignDocument.iterindexes",
    "كلاودانت_ريبليكاتور_ريبليكاتور": "cloudant.replicator.Replicator",
    "كلاودانت_ريبليكاتور_ريبليكاتور_إنشاء_ريبليكاتيون": "cloudant.replicator.Replicator.create_replication",
    "كلاودانت_ريبليكاتور_ريبليكاتور_إيقاف_ريبليكاتيون": "cloudant.replicator.Replicator.stop_replication",
    "كلاودانت_ريبليكاتور_ريبليكاتور_ريبليكاتيون_حالة": "cloudant.replicator.Replicator.replication_state",
    "كلاودانت_ريبليكاتور_ريبليكاتور_فولو_ريبليكاتيون": "cloudant.replicator.Replicator.follow_replication",
    "كلاودانت_ريبليكاتور_ريبليكاتور_قائمة_ريبليكاتيونس": "cloudant.replicator.Replicator.list_replications",
    "كلاودانت_ستشيدولير_ستشيدولير": "cloudant.scheduler.Scheduler",
    "كلاودانت_ستشيدولير_ستشيدولير_جلب_دوك": "cloudant.scheduler.Scheduler.get_doc",
    "كلاودانت_ستشيدولير_ستشيدولير_قائمة_جوبس": "cloudant.scheduler.Scheduler.list_jobs",
    "كلاودانت_ستشيدولير_ستشيدولير_قائمة_دوكس": "cloudant.scheduler.Scheduler.list_docs",
    "كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت": "cloudant.security_document.SecurityDocument",
    "كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت_جسون": "cloudant.security_document.SecurityDocument.json",
    "كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت_ساف": "cloudant.security_document.SecurityDocument.save",
    "كلاودانت_سيكوريتي_دوكومينت_سيكوريتي_دوكومينت_فيتش": "cloudant.security_document.SecurityDocument.fetch",
    "كلاودانت_عرض_عرض": "cloudant.view.View",
    "كلاودانت_عرض_عرض_كوستوم_نتيجة": "cloudant.view.View.custom_result",
    "كلاودانت_عرض_كويري_فهرس_عرض": "cloudant.view.QueryIndexView",
    "كلاودانت_عرض_كويري_فهرس_عرض_كوستوم_نتيجة": "cloudant.view.QueryIndexView.custom_result",
    "كلاودانت_فهرس_سبيسيال_فهرس": "cloudant.index.SpecialIndex",
    "كلاودانت_فهرس_سبيسيال_فهرس_إنشاء": "cloudant.index.SpecialIndex.create",
    "كلاودانت_فهرس_سبيسيال_فهرس_احذف": "cloudant.index.SpecialIndex.delete",
    "كلاودانت_فهرس_فهرس": "cloudant.index.Index",
    "كلاودانت_فهرس_فهرس_إنشاء": "cloudant.index.Index.create",
    "كلاودانت_فهرس_فهرس_احذف": "cloudant.index.Index.delete",
    "كلاودانت_فهرس_فهرس_اس_ا_قاموس": "cloudant.index.Index.as_a_dict",
    "كلاودانت_فهرس_نص_فهرس": "cloudant.index.TextIndex",
    "كلاودانت_فيد_فيد": "cloudant.feed.Feed",
    "كلاودانت_فيد_فيد_إيقاف": "cloudant.feed.Feed.stop",
    "كلاودانت_فيد_فيد_التالي": "cloudant.feed.Feed.next",
    "كلاودانت_فيد_ينفينيت_فيد": "cloudant.feed.InfiniteFeed",
    "كلاودانت_فيد_ينفينيت_فيد_التالي": "cloudant.feed.InfiniteFeed.next",
    "كلاودانت_كاوتشدب": "cloudant.couchdb",
    "كلاودانت_كاوتشدب_ادمين_بارتي": "cloudant.couchdb_admin_party",
    "كلاودانت_كلاودانت": "cloudant.cloudant",
    "كلاودانت_كلاودانت_بلويميكس": "cloudant.cloudant_bluemix",
    "كلاودانت_كلاودانت_يام": "cloudant.cloudant_iam",
    "كلاودانت_كلينت_كاوتش_DB": "cloudant.client.CouchDB",
    "كلاودانت_كلينت_كاوتش_DB_إنشاء_داتاباس": "cloudant.client.CouchDB.create_database",
    "كلاودانت_كلينت_كاوتش_DB_احذف_داتاباس": "cloudant.client.CouchDB.delete_database",
    "كلاودانت_كلينت_كاوتش_DB_باسيك_اوث_نص": "cloudant.client.CouchDB.basic_auth_str",
    "كلاودانت_كلينت_كاوتش_DB_تشانج_كريدينتيالس": "cloudant.client.CouchDB.change_credentials",
    "كلاودانت_كلينت_كاوتش_DB_جلب": "cloudant.client.CouchDB.get",
    "كلاودانت_كلينت_كاوتش_DB_دب_وبداتيس": "cloudant.client.CouchDB.db_updates",
    "كلاودانت_كلينت_كاوتش_DB_ديسكونيكت": "cloudant.client.CouchDB.disconnect",
    "كلاودانت_كلينت_كاوتش_DB_سيسيون": "cloudant.client.CouchDB.session",
    "كلاودانت_كلينت_كاوتش_DB_سيسيون_كوكي": "cloudant.client.CouchDB.session_cookie",
    "كلاودانت_كلينت_كاوتش_DB_سيسيون_لوجاوت": "cloudant.client.CouchDB.session_logout",
    "كلاودانت_كلينت_كاوتش_DB_سيسيون_لوجين": "cloudant.client.CouchDB.session_login",
    "كلاودانت_كلينت_كاوتش_DB_فيتوريس": "cloudant.client.CouchDB.features",
    "كلاودانت_كلينت_كاوتش_DB_كل_دبس": "cloudant.client.CouchDB.all_dbs",
    "كلاودانت_كلينت_كاوتش_DB_كونيكت": "cloudant.client.CouchDB.connect",
    "كلاودانت_كلينت_كاوتش_DB_مفاتيح": "cloudant.client.CouchDB.keys",
    "كلاودانت_كلينت_كاوتش_DB_ميتاداتا": "cloudant.client.CouchDB.metadata",
    "كلاودانت_كلينت_كلاودانت": "cloudant.client.Cloudant",
    "كلاودانت_كلينت_كلاودانت_بلويميكس": "cloudant.client.Cloudant.bluemix",
    "كلاودانت_كلينت_كلاودانت_بيل": "cloudant.client.Cloudant.bill",
    "كلاودانت_كلينت_كلاودانت_جينيرات_ابي_مفتاح": "cloudant.client.Cloudant.generate_api_key",
    "كلاودانت_كلينت_كلاودانت_حدّث_كورس_كونفيجوراتيون": "cloudant.client.Cloudant.update_cors_configuration",
    "كلاودانت_كلينت_كلاودانت_دب_وبداتيس": "cloudant.client.Cloudant.db_updates",
    "كلاودانت_كلينت_كلاودانت_ديسابل_كورس": "cloudant.client.Cloudant.disable_cors",
    "كلاودانت_كلينت_كلاودانت_ريكويستس_وساج": "cloudant.client.Cloudant.requests_usage",
    "كلاودانت_كلينت_كلاودانت_شاريد_داتاباسيس": "cloudant.client.Cloudant.shared_databases",
    "كلاودانت_كلينت_كلاودانت_فولوم_وساج": "cloudant.client.Cloudant.volume_usage",
    "كلاودانت_كلينت_كلاودانت_كورس_كونفيجوراتيون": "cloudant.client.Cloudant.cors_configuration",
    "كلاودانت_كلينت_كلاودانت_كورس_وريجينس": "cloudant.client.Cloudant.cors_origins",
    "كلاودانت_كلينت_كلاودانت_يام": "cloudant.client.Cloudant.iam",
    "كلاودانت_كلينت_كلاودانت_ينفينيت_دب_وبداتيس": "cloudant.client.Cloudant.infinite_db_updates",
    "كلاودانت_كويري_كويري": "cloudant.query.Query",
    "كلاودانت_كويري_كويري_كوستوم_نتيجة": "cloudant.query.Query.custom_result",
    "كلاودانت_نتيجة_كويري_نتيجة": "cloudant.result.QueryResult",
    "كلاودانت_نتيجة_نتيجة": "cloudant.result.Result",
    "كلاودانت_نتيجة_نتيجة_حسب_مفتاح": "cloudant.result.ResultByKey",
    "كلاودانت_نتيجة_نتيجة_كل": "cloudant.result.Result.all",
}

CLOUDANT_CONSTS = {
    "كلاودانت_داتاباس_JSON_INDEX_TYPE": "cloudant.database.JSON_INDEX_TYPE",
    "كلاودانت_داتاباس_TEXT_INDEX_TYPE": "cloudant.database.TEXT_INDEX_TYPE",
    "كلاودانت_داتاباس_سبيسيال_INDEX_TYPE": "cloudant.database.SPECIAL_INDEX_TYPE",
    "كلاودانت_ديسيجن_دوكومينت_QUERY_لانجواج": "cloudant.design_document.QUERY_LANGUAGE",
    "كلاودانت_ديسيجن_دوكومينت_ديسيجن_بريفيكس": "cloudant.design_document.DESIGN_PREFIX",
    "كلاودانت_فهرس_JSON_INDEX_TYPE": "cloudant.index.JSON_INDEX_TYPE",
    "كلاودانت_فهرس_TEXT_INDEX_TYPE": "cloudant.index.TEXT_INDEX_TYPE",
    "كلاودانت_فهرس_سبيسيال_INDEX_TYPE": "cloudant.index.SPECIAL_INDEX_TYPE",
    "كلاودانت_كلينت_USER_AGENT": "cloudant.client.USER_AGENT",
}

IMPORT_MODULES = ['cloudant', 'cloudant.adapters', 'cloudant.client', 'cloudant.database', 'cloudant.design_document', 'cloudant.document', 'cloudant.error', 'cloudant.feed', 'cloudant.index', 'cloudant.query', 'cloudant.replicator', 'cloudant.result', 'cloudant.scheduler', 'cloudant.security_document', 'cloudant.view']
IMPORT_CHECK = r"(?<![\w.])(?:cloudant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUDANT_HELP = [
    "# cloudant - مكتبة cloudant للغة APL",
]

_CLOUDANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloudant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUDANT_CONSTS:
        return CLOUDANT_CONSTS[word]
    if word in CLOUDANT_FUNCS:
        return CLOUDANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUDANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUDANT_TOKEN.sub(_cloudant_replace, text)
