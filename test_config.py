import os
from dotenv import load_dotenv

# تحميل المتغيرات من ملف .env
load_dotenv()

print("🎯 === اختبار متغيرات البيئة ===")
print(f"📧 البريد: {os.getenv('XIAOMI_EMAIL')}")
print(f"🌐 الخادم: {os.getenv('XIAOMI_SERVER')}")
print(f"🔗 رابط Home Assistant: {os.getenv('HOME_ASSISTANT_URL')}")
print(f"🐞 وضع التصحيح: {os.getenv('DEBUG_MODE')}")
print(f"⏱️  المهلة: {os.getenv('API_TIMEOUT')} ثانية")

# التحقق من وجود المتغيرات المهمة
required_vars = ['XIAOMI_EMAIL', 'XIAOMI_PASSWORD']
missing_vars = []

for var in required_vars:
    if not os.getenv(var):
        missing_vars.append(var)

if not missing_vars:
    print("✅ جميع المتغيرات مضبوطة بشكل صحيح!")
    print("✅ يمكنك الآن استخدامها في مشروعك!")
else:
    print(f"❌ المتغيرات المفقودة: {missing_vars}")
    print("⚠️  تأكد من تعبئة البيانات الحقيقية في ملف .env")
