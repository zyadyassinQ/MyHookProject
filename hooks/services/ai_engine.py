# hooks/services/ai_engine.py
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# تحميل المتغيرات من ملف .env
load_dotenv()

# جلب المفتاح بشكل صريح
api_key = os.getenv("OPENAI_API_KEY")

def generate_smart_hook(topic):
    # التحقق من وجود المفتاح قبل الاتصال لمنع توقف الخادم
    if not api_key:
        return "خطأ: لم يتم العثور على مفتاح OPENAI_API_KEY. تأكد من ملف .env"

    # تمرير المفتاح صراحة للنموذج (api_key=api_key)
    llm = ChatOpenAI(
        model="gpt-4o", 
        temperature=0.7,
        api_key=api_key 
    )    
    
    system_instruction = """
    أنت خبير محترف في علم النفس السلوكي وصناعة المحتوى الرقمي (يوتيوب/تيك توك).
    مهمتك هي كتابة "مقدمة فيديو" (Hook) مدتها 60 ثوانٍ فقط.
    القواعد:
    1. ابدأ بصدمة، سؤال جدلي، أو حقيقة تكسر التوقعات.
    2. لا تستخدم كليشيهات.
    3. العب على مشاعر الفضول أو الغموض.
    4. لغة عربية فصحى مشوقة.
    5. أعطني النص مباشرة دون أي شروحات.
    """
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_instruction),
        ("human", "الموضوع الذي أريد مقدمة عنه هو: {topic}")
    ])
    
    chain = prompt | llm
    
    try:
        response = chain.invoke({"topic": topic})
        return response.content
    except Exception as e:
        return f"حدث خطأ في الاتصال بالذكاء الاصطناعي: {str(e)}"