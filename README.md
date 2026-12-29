Last updated: 2026-12-17

# مكتبة seeuletter للغة APL

مكتبة seeuletter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `seeuletter`.

## التثبيت

```
عمار مكتبة تحميل seeuletter
```

أو من داخل مشروعك:

```apl
استورد seeuletter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `seeuletter`، فلازم تكون متسطبة:

```
pip install seeuletter
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 28، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيوليتير_ابي_ريكويستور_API_ريكويستور` | `seeuletter.api_requestor.APIRequestor` | دالة |
| `سيوليتير_ابي_ريكويستور_API_ريكويستور_بارس_ريسبونس` | `seeuletter.api_requestor.APIRequestor.parse_response` | دالة |
| `سيوليتير_ابي_ريكويستور_API_ريكويستور_ريكويست` | `seeuletter.api_requestor.APIRequestor.request` | دالة |
| `سيوليتير_خطأ_API_خطأ` | `seeuletter.error.APIError` | دالة |
| `سيوليتير_خطأ_API_كونيكتيون_خطأ` | `seeuletter.error.APIConnectionError` | دالة |
| `سيوليتير_خطأ_اوثينتيكاتيون_خطأ` | `seeuletter.error.AuthenticationError` | دالة |
| `سيوليتير_خطأ_سيوليتير_خطأ` | `seeuletter.error.SeeuletterError` | دالة |
| `سيوليتير_خطأ_ينفاليد_ريكويست_خطأ` | `seeuletter.error.InvalidRequestError` | دالة |
| `سيوليتير_ريساورك_API_ريساورك` | `seeuletter.resource.APIResource` | دالة |
| `سيوليتير_ريساورك_API_ريساورك_ريتريف` | `seeuletter.resource.APIResource.retrieve` | دالة |
| `سيوليتير_ريساورك_اكاونت` | `seeuletter.resource.Account` | دالة |
| `سيوليتير_ريساورك_اكاونت_إنشاء` | `seeuletter.resource.Account.create` | دالة |
| `سيوليتير_ريساورك_اكاونت_حدّث_يميل` | `seeuletter.resource.Account.updateEmail` | دالة |
| `سيوليتير_ريساورك_بوستكارد` | `seeuletter.resource.Postcard` | دالة |
| `سيوليتير_ريساورك_بوستكارد_إنشاء` | `seeuletter.resource.Postcard.create` | دالة |
| `سيوليتير_ريساورك_سيوليتير_فورمات` | `seeuletter.resource.seeuletter_format` | دالة |
| `سيوليتير_ريساورك_سيوليتير_وبجيكت` | `seeuletter.resource.SeeuletterObject` | دالة |
| `سيوليتير_ريساورك_سيوليتير_وبجيكت_كونستروكت_فروم` | `seeuletter.resource.SeeuletterObject.construct_from` | دالة |
| `سيوليتير_ريساورك_كريتيبل_API_ريساورك` | `seeuletter.resource.CreateableAPIResource` | دالة |
| `سيوليتير_ريساورك_كريتيبل_API_ريساورك_إنشاء` | `seeuletter.resource.CreateableAPIResource.create` | دالة |
| `سيوليتير_ريساورك_ليتير` | `seeuletter.resource.Letter` | دالة |
| `سيوليتير_ريساورك_ليتير_إنشاء` | `seeuletter.resource.Letter.create` | دالة |
| `سيوليتير_ريساورك_ليتير_إنشاء_يليكترونيك` | `seeuletter.resource.Letter.createElectronic` | دالة |
| `سيوليتير_ريساورك_ليستابل_API_ريساورك` | `seeuletter.resource.ListableAPIResource` | دالة |
| `سيوليتير_ريساورك_ليستابل_API_ريساورك_قائمة` | `seeuletter.resource.ListableAPIResource.list` | دالة |
| `سيوليتير_ريساورك_وبداتابل_API_ريساورك` | `seeuletter.resource.UpdatableAPIResource` | دالة |
| `سيوليتير_ريساورك_وبداتابل_API_ريساورك_حدّث` | `seeuletter.resource.UpdatableAPIResource.update` | دالة |
| `سيوليتير_ريساورك_ينفويك` | `seeuletter.resource.Invoice` | دالة |
| `سيوليتير_ابي_ريكويستور_فيرسيون` | `seeuletter.api_requestor.VERSION` | ثابت |
| `سيوليتير_فيرسيون` | `seeuletter.VERSION` | ثابت |
| `سيوليتير_فيرسيون_فيرسيون` | `seeuletter.version.VERSION` | ثابت |
