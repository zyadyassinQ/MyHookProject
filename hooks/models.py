from django.db import models
from django.contrib.auth.models import User # 1. استيراد جدول المستخدمين الجاهز من جانغو
# Create your mfrom django.db import models

class GeneratedHook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    # الحقل الذي سيخزن الكلمة المفتاحية أو الموضوع
    topic = models.CharField(max_length=255, verbose_name="الموضوع")
    
    # الحقل الذي سيخزن النص المولد من الذكاء الاصطناعي
    content = models.TextField(verbose_name="نص الهوك")
    
    # إضافة تاريخ التوليد تلقائياً لترتيب النصوص لاحقاً
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")

    def __str__(self):
        return f"{self.topic} - {self.created_at.strftime('%Y-%m-%d')}"
