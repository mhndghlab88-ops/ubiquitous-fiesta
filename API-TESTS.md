# اختبار يدوي سريع

1. أنشئ شركة:
```bash
curl -X POST http://localhost:8000/auth/register -H "Content-Type: application/json" -d '{"company_name":"شركة تجريبية","full_name":"مدير النظام","email":"owner@example.com","password":"Use-A-Long-Unique-Password-2026"}'
```
2. انسخ `access_token` واستخدمه في Swagger عبر زر Authorize بكتابة `Bearer TOKEN`.
3. أنشئ حسابات بأكواد فريدة وأنواع `asset` و`equity`.
4. استخدم `GET /branches` للحصول على معرف الفرع الرئيسي.
5. أرسل قيدًا متوازنًا إلى `/journals`.
6. أعد إرسال نفس `client_id`: يجب أن تكون النتيجة `duplicate: true` ولا ينشأ قيد ثانٍ.
7. جرّب قيدًا غير متوازن: يجب رفضه برمز 422.
