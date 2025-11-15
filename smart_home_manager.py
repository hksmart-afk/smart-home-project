import os
import requests
from dotenv import load_dotenv

class SmartHomeManager:
    def __init__(self):
        load_dotenv()
        self.xiaomi_email = os.getenv('XIAOMI_EMAIL')
        self.xiaomi_password = os.getenv('XIAOMI_PASSWORD')
        self.ha_url = os.getenv('HOME_ASSISTANT_URL')
        
    def get_devices_status(self):
        """الحصول على حالة الأجهزة (محاكاة)"""
        devices = {
            'smart_speaker': {
                'name': 'Xiaomi Smart Speaker',
                'status': 'online',
                'simulated': True
            },
            'smart_light': {
                'name': 'Xiaomi Smart Lamp 950lm', 
                'status': 'offline',
                'reason': 'Waiting for API key',
                'simulated': True
            }
        }
        return devices
    
    def simulate_voice_command(self, command):
        """محاكاة أمر صوتي"""
        print(f"🎤 الأمر الصوتي: '{command}'")
        
        if "تشغيل الضوء" in command:
            return {"action": "turn_on_light", "status": "success"}
        elif "إطفاء الضوء" in command:
            return {"action": "turn_off_light", "status": "success"}
        else:
            return {"action": "unknown", "status": "failed"}
    
    def display_project_info(self):
        """عرض معلومات المشروع للمعرض"""
        print("\n" + "="*50)
        print("🏠 مشروع المنزل الذكي المتكامل")
        print("="*50)
        print(f"📧 حساب تشاومي: {self.xiaomi_email}")
        print(f"🌐 خادم تشاومي: {os.getenv('XIAOMI_SERVER')}")
        print(f"🔗 Home Assistant: {self.ha_url}")
        print("\n📊 حالة الأجهزة:")
        
        devices = self.get_devices_status()
        for device_id, device_info in devices.items():
            status_icon = "✅" if device_info['status'] == 'online' else "⏳"
            print(f"   {status_icon} {device_info['name']}: {device_info['status']}")
            if 'reason' in device_info:
                print(f"     💡 ملاحظة: {device_info['reason']}")
        
        print("\n🎯 سيناريو العرض المتوقع في المعرض:")
        print("   1️⃣  تحكم صوتي عبر السماعة الذكية")
        print("   2️⃣  تحكم يدوي عبر تطبيق Home Assistant") 
        print("   3️⃣  أتمتة المهام (تشغيل/إطفاء تلقائي)")
        print("="*50)

# تشغيل العرض التوضيحي
if __name__ == "__main__":
    smart_home = SmartHomeManager()
    smart_home.display_project_info()
    
    # محاكاة أوامر صوتية
    print("\n🔊 محاكاة الأوامر الصوتية:")
    commands = ["تشغيل الضوء", "إطفاء الضوء", "ما هي حالة الطقس؟"]
    for cmd in commands:
        result = smart_home.simulate_voice_command(cmd)
        print(f"   → '{cmd}' → {result}")
