# hooks/views.py
from rest_framework.decorators import api_view, permission_classes # استيراد الصلاحيات
from rest_framework.permissions import IsAuthenticated # استيراد شرط الدخول
from rest_framework.response import Response
from .services.ai_engine import generate_smart_hook
from .models import GeneratedHook 

@api_view(['POST'])
@permission_classes([IsAuthenticated]) # 🔒 القفل: لا يدخل هنا إلا من يملك توكن صحيح
def generate_hook_api(request):
    # استخراج الكلمة المفتاحية من البيانات القادمة من React
    topic = request.data.get('topic')

    # التأكد من أن المستخدم أرسل الكلمة فعلاً ولم تكن فارغة
    if not topic:
        return Response({"error": "الرجاء إرسال الموضوع"}, status=400)

    # إرسال الكلمة للذكاء الاصطناعي لتوليد القصة
    result = generate_smart_hook(topic)

    # حفظ البيانات في قاعدة البيانات 
    # 🔑 السحر الحقيقي هنا: أضفنا user=request.user لربط النص بصاحبه
    GeneratedHook.objects.create(user=request.user, topic=topic, content=result)

    # إرسال النتيجة مغلفة في JSON لتعود إلى React
    return Response({"hook": result})

# ========== APIs السجل ==========
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_history_api(request):
    """جلب جميع المقدمات المولدة للمستخدم الحالي"""
    hooks = GeneratedHook.objects.filter(user=request.user).order_by('-created_at')
    data = [
        {
            "id": hook.id,
            "topic": hook.topic,
            "hook": hook.content,
            "createdAt": hook.created_at.strftime('%Y-%m-%d %H:%M')
        }
        for hook in hooks
    ]
    return Response(data)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_hook_api(request, hook_id):
    """حذف مقدمه معينة"""
    try:
        hook = GeneratedHook.objects.get(id=hook_id, user=request.user)
        hook.delete()
        return Response({"message": "تم الحذف بنجاح"})
    except GeneratedHook.DoesNotExist:
        return Response({"error": "المقدمة غير موجودة"}, status=404)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def clear_history_api(request):
    """حذف كل السجل"""
    GeneratedHook.objects.filter(user=request.user).delete()
    return Response({"message": "تم مسح كل السجل"})
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

@api_view(['POST'])
def register_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    # 1. التحقق من أن المستخدم أدخل البيانات
    if not username or not password:
        return Response({"error": "الرجاء إدخال اسم المستخدم وكلمة المرور"}, status=400)

    # 2. التحقق من أن الاسم غير مأخوذ مسبقاً
    if User.objects.filter(username=username).exists():
        return Response({"error": "اسم المستخدم هذا مأخوذ مسبقاً، اختر اسماً آخر"}, status=400)

    # 3. إنشاء الحساب السري (create_user تقوم بتشفير كلمة المرور لحمايتها)
    user = User.objects.create_user(username=username, password=password)
    
    # 4. توليد التوكن الخاص به فوراً لكي لا نضطره لتسجيل الدخول مرة أخرى
    token = Token.objects.create(user=user)

    return Response({"token": token.key})