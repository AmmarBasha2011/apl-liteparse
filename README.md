Last updated: 2026-12-04

# مكتبة liteparse للغة APL

مكتبة liteparse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `liteparse`.

## التثبيت

```
عمار مكتبة تحميل liteparse
```

أو من داخل مشروعك:

```apl
استورد liteparse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `liteparse`، فلازم تكون متسطبة:

```
pip install liteparse
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 43، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليتيبارس_أنواع_انوتاتيون_ريكت` | `liteparse.types.AnnotationRect` | دالة |
| `ليتيبارس_أنواع_باج_خطأ` | `liteparse.types.PageError` | دالة |
| `ليتيبارس_أنواع_باج_كومبليكسيتي_إحصاءات` | `liteparse.types.PageComplexityStats` | دالة |
| `ليتيبارس_أنواع_بارس_باتش` | `liteparse.types.ParseBatch` | دالة |
| `ليتيبارس_أنواع_بارس_خطأ` | `liteparse.types.ParseError` | دالة |
| `ليتيبارس_أنواع_بارس_مهلة_خطأ` | `liteparse.types.ParseTimeoutError` | دالة |
| `ليتيبارس_أنواع_بارس_نتيجة` | `liteparse.types.ParseResult` | دالة |
| `ليتيبارس_أنواع_بارس_نتيجة_جلب_باج` | `liteparse.types.ParseResult.get_page` | دالة |
| `ليتيبارس_أنواع_بارسيد_باج` | `liteparse.types.ParsedPage` | دالة |
| `ليتيبارس_أنواع_دوكومينت_انوتاتيون` | `liteparse.types.DocumentAnnotation` | دالة |
| `ليتيبارس_أنواع_دوكومينت_ميتاداتا` | `liteparse.types.DocumentMetadata` | دالة |
| `ليتيبارس_أنواع_ستروكتور_تري` | `liteparse.types.StructureTree` | دالة |
| `ليتيبارس_أنواع_ستروكتور_تري_يليمينت` | `liteparse.types.StructureTreeElement` | دالة |
| `ليتيبارس_أنواع_سكرينشوت_ريكت` | `liteparse.types.ScreenshotRect` | دالة |
| `ليتيبارس_أنواع_سكرينشوت_نتيجة` | `liteparse.types.ScreenshotResult` | دالة |
| `ليتيبارس_أنواع_فورم_فيلد` | `liteparse.types.FormField` | دالة |
| `ليتيبارس_أنواع_فيكتور_جرافيكس` | `liteparse.types.VectorGraphics` | دالة |
| `ليتيبارس_أنواع_فيكتور_سطر` | `liteparse.types.VectorLine` | دالة |
| `ليتيبارس_أنواع_فيكتور_شاب` | `liteparse.types.VectorShape` | دالة |
| `ليتيبارس_أنواع_كسفا_باكيت` | `liteparse.types.XfaPacket` | دالة |
| `ليتيبارس_أنواع_كلمة_بوكس` | `liteparse.types.WordBox` | دالة |
| `ليتيبارس_أنواع_لياوت_بلوك` | `liteparse.types.LayoutBlock` | دالة |
| `ليتيبارس_أنواع_لياوت_سيل` | `liteparse.types.LayoutCell` | دالة |
| `ليتيبارس_أنواع_لياوت_كومبليكسيتي_إحصاءات` | `liteparse.types.LayoutComplexityStats` | دالة |
| `ليتيبارس_أنواع_ليت_بارس_إعداد` | `liteparse.types.LiteParseConfig` | دالة |
| `ليتيبارس_أنواع_نص_عنصر` | `liteparse.types.TextItem` | دالة |
| `ليتيبارس_أنواع_يكستراكتيد_يماج` | `liteparse.types.ExtractedImage` | دالة |
| `ليتيبارس_أنواع_يماج_ريكت` | `liteparse.types.ImageRect` | دالة |
| `ليتيبارس_بارسير_سيرتش_عناصر` | `liteparse.parser.search_items` | دالة |
| `ليتيبارس_بارسير_ليت_بارس` | `liteparse.parser.LiteParse` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_أغلق` | `liteparse.parser.LiteParse.close` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_ابارس` | `liteparse.parser.LiteParse.aparse` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_بارس` | `liteparse.parser.LiteParse.parse` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_بارس_باتشيس` | `liteparse.parser.LiteParse.parse_batches` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_جلب_إعداد` | `liteparse.parser.LiteParse.get_config` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_سكرينشوت` | `liteparse.parser.LiteParse.screenshot` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_هل_كومبليكس` | `liteparse.parser.LiteParse.is_complex` | دالة |
| `ليتيبارس_بارسير_ليت_بارس_وارم_وب` | `liteparse.parser.LiteParse.warm_up` | دالة |
| `ليتيبارس_كلي_مين` | `liteparse.cli.main` | دالة |
| `ليتيبارس_موديلس_بول` | `liteparse.models.pull` | دالة |
| `ليتيبارس_موديلس_رم` | `liteparse.models.rm` | دالة |
| `ليتيبارس_موديلس_قائمة` | `liteparse.models.list` | دالة |
| `ليتيبارس_موديلس_ينستاليد_موديل` | `liteparse.models.InstalledModel` | دالة |
| `ليتيبارس_بارسير_TYPE_تشيكينج` | `liteparse.parser.TYPE_CHECKING` | ثابت |
