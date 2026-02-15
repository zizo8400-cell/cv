# موقع السيرة - تعليمات التحرير والنشر

ملف المشروع يحتوي على:
- `cv2.html` — الملف الأصلي المقدم (نموذج السيرة).
- `index.html` — نسخة عرضية تستخدم لعرض الموقع. لا تقم بتحريرها يدوياً إلا بعد التنزيل النهائي.
- `admin.html` — واجهة تحرير سهلة: يمكنك تحميل الموقع الحالي، تعديل المحتوى بصرياً أو تعديل HTML داخل `div.cv-wrapper`، ثم الحفظ محلياً أو تنزيل ملف `index.html` محدث.
- `preview.html` — لعرض معاينة سريعة من التخزين المحلي (localStorage).

كيفية الاستخدام:
1. افتح `admin.html` في المتصفح من نفس المجلد.
2. اضغط "تحميل الموقع الحالي" ثم عدّل النص في مربع HTML أو اضغط "فتح محرر WYSIWYG" للتعديل بصرياً.
3. بعد التعديل اضغط "حفظ محلياً" للحفظ في المتصفح (localStorage). يمكنك بعد ذلك فتح `preview.html` أو `index.html` لمعاينة التغييرات.
4. عند الرضا، اضغط "تنزيل HTML" لتحصل على ملف `index.html` محدث يمكنك رفعه مباشرة إلى استضافة مثل GitHub Pages أو Netlify.

اقتراحات للنشر والتحسين (اختياري):
- استخدم GitHub Pages لنشر الموقع مجاناً: أنشئ مستودعًا جديدًا وضع الملفات ثم فعل GitHub Pages.
- أضف نموذج التواصل عبر خدمة Formspree أو Netlify Forms لتلقي رسائل دون برمجة خلفية.
- لتحرير متكرر من غير تنزيل: اربط مع GitHub + Actions أو Netlify CMS (مطلوب إعداد إضافي) لتمكين تحرير عبر واجهة وإعادة البناء تلقائياً.

إعداد نموذج Formspree (سريع):

1. ادخل إلى https://formspree.io وانشئ حسابًا (أو سجّل الدخول).
2. أنشئ نموذجًا جديدًا واحصل على الـ endpoint من الشكل `https://formspree.io/f/{form-id}`.
3. افتح `cv2.html` وابحث عن السطر التالي في `<script>` بالقرب من نهاية الملف:

	const FORMSPREE_ENDPOINT = 'https://formspree.io/f/your-form-id';

	واستبدل `your-form-id` بالمعرف الخاص بك ثم احفظ.

ملاحظة بديلة: يمكنك إدخال نقطة النهاية مباشرة من واجهة التحرير `admin.html` (حقل "Formspree endpoint"). الحقل يُخزّن القيمة محلياً في المتصفح (`localStorage`) باسم `form_endpoint` ويُستخدم تلقائياً من الصفحة عند العرض — لا تحتاج لتعديل الكود يدوياً بعد الحفظ.

ملاحظة: إذا لم تزوّد `form-id` سيستخدم الموقع "mailto" كحل بديل — سيفتح تطبيق البريد في جهازك مع محتوى الرسالة جاهزاً.

نشر سريع على GitHub Pages:

1. أنشئ مستودعًا جديدًا على GitHub وادفع الملفات إليه (`cv2.html`, `index.html`, `admin.html`, `preview.html`, `favicon.svg`, ...).
2. في إعدادات المستودع (Settings → Pages) اختر الفرع `main` والدليل `/ (root)` ثم حفظ — سيصبح الموقع متاحًا بعد بضع دقائق.

نشر على Netlify:

1. أنشئ حسابًا في Netlify وادمج المستودع، أو اسحب الملفات مباشرة عبر "Deploy site" → "Deploy manually".
2. Netlify سيقدّم اسمًا افتراضيًا ومجالًا مجانيًا ويمكنك تعديل الإعدادات بسهولة.

مهم: التخزين المحلي (localStorage) يعمل على نفس المتصفح/الجهاز فقط. لتنقل التعديلات بين الأجهزة، استخدم زر "تنزيل HTML" ورفع الملف الناتج إلى الاستضافة.

إذا ترغب، أستطيع الآن:
- مساعدتك بتكوين Formspree (أضع الـ endpoint مباشرة وأجعل الزر يعمل).
- تجهيز نسخة `index.html` مدموجة بالكامل جاهزة للرفع (مع favicon وmeta tags).
- إعداد نشر تلقائي على GitHub Pages أو Netlify وتزويدك بالأوامر.

أوامر مفيدة محلياً

1) لتوليد PDF (يتطلب `pyppeteer` - سيحمّل Chromium عند التشغيل الأول):

```powershell
C:/Users/AbdelazizElsayed/AppData/Local/Python/pythoncore-3.14-64\python.exe -m pip install pyppeteer
C:/Users/AbdelazizElsayed/AppData/Local/Python/pythoncore-3.14-64\python.exe generate_pdf.py
```

ملاحظة: بعد تشغيل `generate_pdf.py` سيظهر ملف `resume.pdf` في نفس المجلد (إن تم إنشاؤه). الصفحة تحتوي أيضاً على زر "تنزيل السيرة PDF" الذي يفتح `resume.pdf` إن وُجد، وإلا فإنه يستدعي طباعة المتصفح كبديل.

2) خطوات رفع إلى GitHub محلياً (بعد إنشاء مستودع على GitHub):

```bash
git init
git add .
git commit -m "Initial CV site"
git remote add origin https://github.com/<your-username>/<repo>.git
git branch -M main
git push -u origin main
```

بعد رفع المشروع، فعّل GitHub Pages من Settings → Pages وحدد الفرع `main` والدليل `/ (root)`.

إذا تريد، أستطيع تنفيذ هذه الأوامر أو إرشادك خطوة بخطوة عند تزويدي بمعلومات المستودع.