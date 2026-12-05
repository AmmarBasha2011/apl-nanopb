"""مولّد تلقائياً — مكتبة nanopb لـ APL.

مكتبة nanopb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nanopb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NANOPB_FUNCS = {
    "نانوب_جينيراتور_بروتو_بويلد_نانوب_بروتو": "nanopb.generator.proto.build_nanopb_proto",
    "نانوب_جينيراتور_بروتو_حمّل_نانوب_ب_2": "nanopb.generator.proto.load_nanopb_pb2",
    "نانوب_جينيراتور_نانوب_جينيراتور_اقرأ_خيارات_ملف": "nanopb.generator.nanopb_generator.read_options_file",
    "نانوب_جينيراتور_نانوب_جينيراتور_بارس_ملف": "nanopb.generator.nanopb_generator.parse_file",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_ملف": "nanopb.generator.nanopb_generator.ProtoFile",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_ملف_أضف_ديبيندينسي": "nanopb.generator.nanopb_generator.ProtoFile.add_dependency",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_ملف_بارس": "nanopb.generator.nanopb_generator.ProtoFile.parse",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_ملف_تجاهل_ونوسيد_اوتوماتيك_أنواع": "nanopb.generator.nanopb_generator.ProtoFile.discard_unused_automatic_types",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_ملف_جينيرات_ساورك": "nanopb.generator.nanopb_generator.ProtoFile.generate_source",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_ملف_جينيرات_هيدير": "nanopb.generator.nanopb_generator.ProtoFile.generate_header",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت": "nanopb.generator.nanopb_generator.ProtoElement",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_جلب_كومينتس": "nanopb.generator.nanopb_generator.ProtoElement.get_comments",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_جلب_ميمبير_كومينتس": "nanopb.generator.nanopb_generator.ProtoElement.get_member_comments",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_فورمات_كومينت": "nanopb.generator.nanopb_generator.ProtoElement.format_comment",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروسيس_كمدلين": "nanopb.generator.nanopb_generator.process_cmdline",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروسيس_ملف": "nanopb.generator.nanopb_generator.process_file",
    "نانوب_جينيراتور_نانوب_جينيراتور_تشيك_ريكورسيف_ديبيندينسيس": "nanopb.generator.nanopb_generator.check_recursive_dependencies",
    "نانوب_جينيراتور_نانوب_جينيراتور_جلب_نانوب_سوبوبتيونس": "nanopb.generator.nanopb_generator.get_nanopb_suboptions",
    "نانوب_جينيراتور_نانوب_جينيراتور_جلوبالس": "nanopb.generator.nanopb_generator.Globals",
    "نانوب_جينيراتور_نانوب_جينيراتور_رتّب_ديبيندينسيس": "nanopb.generator.nanopb_generator.sort_dependencies",
    "نانوب_جينيراتور_نانوب_جينيراتور_ستريب_خيارات_كومينتس": "nanopb.generator.nanopb_generator.strip_options_comments",
    "نانوب_جينيراتور_نانوب_جينيراتور_فارينت_أقصى_حجم": "nanopb.generator.nanopb_generator.varint_max_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_فاليدات_خيارات_ناميماسك": "nanopb.generator.nanopb_generator.validate_options_namemask",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد": "nanopb.generator.nanopb_generator.Field",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_أقصى_حجم": "nanopb.generator.nanopb_generator.FieldMaxSize",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_أقصى_حجم_مدّد": "nanopb.generator.nanopb_generator.FieldMaxSize.extend",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_أنواع": "nanopb.generator.nanopb_generator.Field.types",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_بيانات_حجم": "nanopb.generator.nanopb_generator.Field.data_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_تاجس": "nanopb.generator.nanopb_generator.Field.tags",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_جلب_ديبيندينسيس": "nanopb.generator.nanopb_generator.Field.get_dependencies",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_جلب_ينيتياليزير": "nanopb.generator.nanopb_generator.Field.get_initializer",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_ريكويريس_كوستوم_فيلد_رد_نداء": "nanopb.generator.nanopb_generator.Field.requires_custom_field_callback",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_فيلدليست": "nanopb.generator.nanopb_generator.Field.fieldlist",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_يملك_كالباكس": "nanopb.generator.nanopb_generator.Field.has_callbacks",
    "نانوب_جينيراتور_نانوب_جينيراتور_فيلد_ينكوديد_حجم": "nanopb.generator.nanopb_generator.Field.encoded_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_كرر_ميساجيس": "nanopb.generator.nanopb_generator.iterate_messages",
    "نانوب_جينيراتور_نانوب_جينيراتور_كرر_يكستينسيونس": "nanopb.generator.nanopb_generator.iterate_extensions",
    "نانوب_جينيراتور_نانوب_جينيراتور_ماك_يدينتيفير": "nanopb.generator.nanopb_generator.make_identifier",
    "نانوب_جينيراتور_نانوب_جينيراتور_مانجل_ناميس": "nanopb.generator.nanopb_generator.MangleNames",
    "نانوب_جينيراتور_نانوب_جينيراتور_مانجل_ناميس_إنشاء_اسم": "nanopb.generator.nanopb_generator.MangleNames.create_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_مانجل_ناميس_مانجل_فيلد_تيبينام": "nanopb.generator.nanopb_generator.MangleNames.mangle_field_typename",
    "نانوب_جينيراتور_نانوب_جينيراتور_مانجل_ناميس_ونمانجل": "nanopb.generator.nanopb_generator.MangleNames.unmangle",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج": "nanopb.generator.nanopb_generator.Message",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_أنواع": "nanopb.generator.nanopb_generator.Message.types",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_افتراضي_قيمة": "nanopb.generator.nanopb_generator.Message.default_value",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_بيانات_حجم": "nanopb.generator.nanopb_generator.Message.data_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_جلب_ديبيندينسيس": "nanopb.generator.nanopb_generator.Message.get_dependencies",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_جلب_ينيتياليزير": "nanopb.generator.nanopb_generator.Message.get_initializer",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_حمّل_فيلدس": "nanopb.generator.nanopb_generator.Message.load_fields",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_ريكويريد_ديسكريبتور_ويدث": "nanopb.generator.nanopb_generator.Message.required_descriptor_width",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_عدد_ريكويريد_فيلدس": "nanopb.generator.nanopb_generator.Message.count_required_fields",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_عدد_كل_فيلدس": "nanopb.generator.nanopb_generator.Message.count_all_fields",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_فيلد_فور_تاج": "nanopb.generator.nanopb_generator.Message.field_for_tag",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_فيلدس_ديفينيتيون": "nanopb.generator.nanopb_generator.Message.fields_definition",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_فيلدس_ديكلاراتيون": "nanopb.generator.nanopb_generator.Message.fields_declaration",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_فيلدس_ديكلاراتيون_كب_لوكوب": "nanopb.generator.nanopb_generator.Message.fields_declaration_cpp_lookup",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_كل_فيلدس": "nanopb.generator.nanopb_generator.Message.all_fields",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_ينكوديد_حجم": "nanopb.generator.nanopb_generator.Message.encoded_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_ميساج_ينومتيب_ديفينيس": "nanopb.generator.nanopb_generator.Message.enumtype_defines",
    "نانوب_جينيراتور_نانوب_جينيراتور_مين_بلوجين": "nanopb.generator.nanopb_generator.main_plugin",
    "نانوب_جينيراتور_نانوب_جينيراتور_مين_كلي": "nanopb.generator.nanopb_generator.main_cli",
    "نانوب_جينيراتور_نانوب_جينيراتور_ناميس": "nanopb.generator.nanopb_generator.Names",
    "نانوب_جينيراتور_نانوب_جينيراتور_ناميس_فروم_نوع_اسم": "nanopb.generator.nanopb_generator.names_from_type_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل": "nanopb.generator.nanopb_generator.NamingStyle",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C": "nanopb.generator.nanopb_generator.NamingStyleC",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_بايتات_نوع": "nanopb.generator.nanopb_generator.NamingStyleC.bytes_type",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_ديفين_اسم": "nanopb.generator.nanopb_generator.NamingStyleC.define_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_ستروكت_اسم": "nanopb.generator.nanopb_generator.NamingStyleC.struct_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_فار_اسم": "nanopb.generator.nanopb_generator.NamingStyleC.var_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_فونك_اسم": "nanopb.generator.nanopb_generator.NamingStyleC.func_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_نوع_اسم": "nanopb.generator.nanopb_generator.NamingStyleC.type_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_ونديرسكور": "nanopb.generator.nanopb_generator.NamingStyleC.underscore",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_ينوم_اسم": "nanopb.generator.nanopb_generator.NamingStyleC.enum_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_C_ينوم_ينتري": "nanopb.generator.nanopb_generator.NamingStyleC.enum_entry",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_بايتات_نوع": "nanopb.generator.nanopb_generator.NamingStyle.bytes_type",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_ديفين_اسم": "nanopb.generator.nanopb_generator.NamingStyle.define_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_ستروكت_اسم": "nanopb.generator.nanopb_generator.NamingStyle.struct_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_فار_اسم": "nanopb.generator.nanopb_generator.NamingStyle.var_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_فونك_اسم": "nanopb.generator.nanopb_generator.NamingStyle.func_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_نوع_اسم": "nanopb.generator.nanopb_generator.NamingStyle.type_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_ينوم_اسم": "nanopb.generator.nanopb_generator.NamingStyle.enum_name",
    "نانوب_جينيراتور_نانوب_جينيراتور_نامينج_ستيل_ينوم_ينتري": "nanopb.generator.nanopb_generator.NamingStyle.enum_entry",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من": "nanopb.generator.nanopb_generator.OneOf",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_أضف_فيلد": "nanopb.generator.nanopb_generator.OneOf.add_field",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_أنواع": "nanopb.generator.nanopb_generator.OneOf.types",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_بيانات_حجم": "nanopb.generator.nanopb_generator.OneOf.data_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_تاجس": "nanopb.generator.nanopb_generator.OneOf.tags",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_جلب_ديبيندينسيس": "nanopb.generator.nanopb_generator.OneOf.get_dependencies",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_جلب_ينيتياليزير": "nanopb.generator.nanopb_generator.OneOf.get_initializer",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_ريكويريس_كوستوم_فيلد_رد_نداء": "nanopb.generator.nanopb_generator.OneOf.requires_custom_field_callback",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_يملك_كالباكس": "nanopb.generator.nanopb_generator.OneOf.has_callbacks",
    "نانوب_جينيراتور_نانوب_جينيراتور_واحد_من_ينكوديد_حجم": "nanopb.generator.nanopb_generator.OneOf.encoded_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_فيلد": "nanopb.generator.nanopb_generator.ExtensionField",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_فيلد_تاجس": "nanopb.generator.nanopb_generator.ExtensionField.tags",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_فيلد_يكستينسيون_ديف": "nanopb.generator.nanopb_generator.ExtensionField.extension_def",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_فيلد_يكستينسيون_ديكل": "nanopb.generator.nanopb_generator.ExtensionField.extension_decl",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_مدى": "nanopb.generator.nanopb_generator.ExtensionRange",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_مدى_أنواع": "nanopb.generator.nanopb_generator.ExtensionRange.types",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_مدى_تاجس": "nanopb.generator.nanopb_generator.ExtensionRange.tags",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_مدى_ريكويريس_كوستوم_فيلد_رد_نداء": "nanopb.generator.nanopb_generator.ExtensionRange.requires_custom_field_callback",
    "نانوب_جينيراتور_نانوب_جينيراتور_يكستينسيون_مدى_ينكوديد_حجم": "nanopb.generator.nanopb_generator.ExtensionRange.encoded_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينكوديد_حجم": "nanopb.generator.nanopb_generator.EncodedSize",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينكوديد_حجم_جلب_ديكلاراتيونس": "nanopb.generator.nanopb_generator.EncodedSize.get_declarations",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينكوديد_حجم_جلب_كب_جوارد": "nanopb.generator.nanopb_generator.EncodedSize.get_cpp_guard",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينكوديد_حجم_وبيرليميت": "nanopb.generator.nanopb_generator.EncodedSize.upperlimit",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينوم": "nanopb.generator.nanopb_generator.Enum",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينوم_اوكسيلياري_ديفينيس": "nanopb.generator.nanopb_generator.Enum.auxiliary_defines",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينوم_يملك_نيجاتيف": "nanopb.generator.nanopb_generator.Enum.has_negative",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينوم_ينكوديد_حجم": "nanopb.generator.nanopb_generator.Enum.encoded_size",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينوم_ينوم_إلى_نص_ديفينيتيون": "nanopb.generator.nanopb_generator.Enum.enum_to_string_definition",
    "نانوب_جينيراتور_نانوب_جينيراتور_ينوم_ينوم_فاليدات": "nanopb.generator.nanopb_generator.Enum.enum_validate",
}

NANOPB_CONSTS = {
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_DS_1": "nanopb.generator.proto.nanopb_pb2.DS_1",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_DS_2": "nanopb.generator.proto.nanopb_pb2.DS_2",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_DS_4": "nanopb.generator.proto.nanopb_pb2.DS_4",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_DS_8": "nanopb.generator.proto.nanopb_pb2.DS_8",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_DS_AUTO": "nanopb.generator.proto.nanopb_pb2.DS_AUTO",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_FT_افتراضي": "nanopb.generator.proto.nanopb_pb2.FT_DEFAULT",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_FT_بوينتير": "nanopb.generator.proto.nanopb_pb2.FT_POINTER",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_FT_رد_نداء": "nanopb.generator.proto.nanopb_pb2.FT_CALLBACK",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_FT_ستاتيك": "nanopb.generator.proto.nanopb_pb2.FT_STATIC",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_FT_يجنور": "nanopb.generator.proto.nanopb_pb2.FT_IGNORE",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_FT_ينلين": "nanopb.generator.proto.nanopb_pb2.FT_INLINE",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_IS_16": "nanopb.generator.proto.nanopb_pb2.IS_16",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_IS_32": "nanopb.generator.proto.nanopb_pb2.IS_32",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_IS_64": "nanopb.generator.proto.nanopb_pb2.IS_64",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_IS_8": "nanopb.generator.proto.nanopb_pb2.IS_8",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_IS_افتراضي": "nanopb.generator.proto.nanopb_pb2.IS_DEFAULT",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_M_NONE": "nanopb.generator.proto.nanopb_pb2.M_NONE",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_M_STRIP_باكاج": "nanopb.generator.proto.nanopb_pb2.M_STRIP_PACKAGE",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_M_باكاج_ينيتيالس": "nanopb.generator.proto.nanopb_pb2.M_PACKAGE_INITIALS",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_M_سطّح": "nanopb.generator.proto.nanopb_pb2.M_FLATTEN",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_نانوب_FIELD_رقم": "nanopb.generator.proto.nanopb_pb2.NANOPB_FIELD_NUMBER",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_نانوب_فيليوبت_FIELD_رقم": "nanopb.generator.proto.nanopb_pb2.NANOPB_FILEOPT_FIELD_NUMBER",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_نانوب_مسجوبت_FIELD_رقم": "nanopb.generator.proto.nanopb_pb2.NANOPB_MSGOPT_FIELD_NUMBER",
    "نانوب_جينيراتور_بروتو_نانوب_ب_2_نانوب_ينوموبت_FIELD_رقم": "nanopb.generator.proto.nanopb_pb2.NANOPB_ENUMOPT_FIELD_NUMBER",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_ENUM": "nanopb.generator.nanopb_generator.ProtoElement.ENUM",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_FIELD": "nanopb.generator.nanopb_generator.ProtoElement.FIELD",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_ميساج": "nanopb.generator.nanopb_generator.ProtoElement.MESSAGE",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_نيستيد_ENUM": "nanopb.generator.nanopb_generator.ProtoElement.NESTED_ENUM",
    "نانوب_جينيراتور_نانوب_جينيراتور_بروتو_يليمينت_نيستيد_TYPE": "nanopb.generator.nanopb_generator.ProtoElement.NESTED_TYPE",
}

IMPORT_MODULES = ['nanopb', 'nanopb.generator.nanopb_generator', 'nanopb.generator.proto', 'nanopb.generator.proto.nanopb_pb2']
IMPORT_CHECK = r"(?<![\w.])(?:nanopb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NANOPB_HELP = [
    "# nanopb - مكتبة nanopb للغة APL",
]

_NANOPB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nanopb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NANOPB_CONSTS:
        return NANOPB_CONSTS[word]
    if word in NANOPB_FUNCS:
        return NANOPB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NANOPB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NANOPB_TOKEN.sub(_nanopb_replace, text)
