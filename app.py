from flask import Flask, render_template, redirect, url_for, request, jsonify
from flask_cors import CORS
import subprocess
import sys
import os
import tempfile

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# بيانات الدروس التعليمية
lessons = [
    {
        'id': 1,
        'title': 'مقدمة في لغة بايثون',
        'content': """
        <h3>ما هي لغة بايثون؟</h3>
        <p>بايثون هي لغة برمجة عالية المستوى سهلة التعلم، تتميز ببساطة كتابتها وسهولة قراءتها. تُستخدم في مجالات عديدة مثل تطوير الويب، تحليل البيانات، الذكاء الاصطناعي وغيرها.</p>
        
        <h3>مميزات لغة بايثون:</h3>
        <ul>
            <li>لغة مفتوحة المصدر</li>
            <li>تدعم البرمجة الكائنية</li>
            <li>تحتوي على مكتبات ضخمة</li>
            <li>تدعم البرمجة الوظيفية</li>
        </ul>
        
        <h3>كيفية تثبيت بايثون:</h3>
        <ol>
            <li>اذهب إلى الموقع الرسمي: <a href='https://www.python.org/downloads/' target='_blank'>python.org</a></li>
            <li>اختر النسخة المناسبة لنظام التشغيل الخاص بك</li>
            <li>شغل الملف وقم بالتثبيت مع تفعيل خيار "Add Python to PATH"</li>
            <li>افتح موجه الأوامر واكتب <code>python --version</code> للتحقق من التثبيت</li>
        </ol>
        
        <h3>أول برنامج لك:</h3>
        <pre><code># هذا أول برنامج بايثون
print("أهلاً بك في عالم بايثون!")</code></pre>
        """,
        'level': 'مبتدئ',
        'code_example': 'print("أهلاً بك في عالم بايثون!")',
        'video_url': 'https://www.youtube.com/embed/example1'
    },
    {
        'id': 2,
        'title': 'المتغيرات وأنواع البيانات',
        'content': """
        <h3>ما هي المتغيرات؟</h3>
        <p>المتغير هو وعاء لتخزين البيانات. في بايثون، لا تحتاج إلى تعريف نوع المتغير عند إنشائه.</p>
        
        <h3>أنواع البيانات الأساسية:</h3>
        <ul>
            <li>النصوص (Strings): <code>name = "أحمد"</code></li>
            <li>الأرقام الصحيحة (Integers): <code>age = 25</code></li>
            <li>الأرقام العشرية (Floats): <code>height = 1.75</code></li>
            <li>القيم المنطقية (Booleans): <code>is_student = True</code></li>
            <li>القوائم (Lists): <code>fruits = ["تفاح", "موز", "برتقال"]</code></li>
        </ul>
        
        <h3>أمثلة عملية:</h3>
        <pre><code># تعريف المتغيرات
name = "أحمد"
age = 25
height = 1.75
is_student = True

# طباعة المتغيرات
print("الاسم:", name)
print("العمر:", age, "سنة")
print("الطول:", height, "متر")
print("هل أنت طالب؟", is_student)</code></pre>
        """,
        'level': 'مبتدئ',
        'code_example': '# اكتب كودك هنا',
        'video_url': 'https://www.youtube.com/embed/example2'
    },
    {
        'id': 3,
        'title': 'الجمل الشرطية',
        'content': """
        <h3>الجمل الشرطية في بايثون</h3>
        <p>تستخدم الجمل الشرطية لاتخاذ القرارات في البرنامج بناءً على شروط معينة.</p>
        
        <h3>صيغة if البسيطة:</h3>
        <pre><code>if الشرط:
    # الكود الذي سيتم تنفيذه إذا تحقق الشرط</code></pre>
        
        <h3>if مع else:</h3>
        <pre><code>if الشرط:
    # الكود الذي سيتم تنفيذه إذا تحقق الشرط
else:
    # الكود الذي سيتم تنفيذه إذا لم يتحقق الشرط</code></pre>
        
        <h3>if مع elif:</h3>
        <pre><code>if الشرط1:
    # الكود الذي سيتم تنفيذه إذا تحقق الشرط1
elif الشرط2:
    # الكود الذي سيتم تنفيذه إذا تحقق الشرط2
else:
    # الكود الذي سيتم تنفيذه إذا لم يتحقق أي من الشروط السابقة</code></pre>
        
        <h3>مثال عملي:</h3>
        <pre><code># برنامج يحدد إذا كان العدد موجباً أو سالباً أو صفراً
number = float(input("أدخل رقماً: "))

if number > 0:
    print("العدد موجب")
elif number < 0:
    print("العدد سالب")
else:
    print("العدد صفر")</code></pre>
        """,
        'level': 'متوسط',
        'code_example': '# اكتب كودك هنا',
        'video_url': 'https://www.youtube.com/embed/example3'
    },
    {
        'id': 4,
        'title': 'الحلقات التكرارية',
        'content': """
        <h3>أنواع الحلقات التكرارية في بايثون</h3>
        <p>تستخدم الحلقات التكرارية لتكرار مجموعة من الأوامر لعدد محدد من المرات.</p>
        
        <h3>حلقة for:</h3>
        <pre><code># طباعة الأعداد من 0 إلى 4
for i in range(5):
    print(i)

# التكرار على عناصر القائمة
fruits = ["تفاح", "موز", "برتقال"]
for fruit in fruits:
    print(fruit)</code></pre>
        
        <h3>حلقة while:</h3>
        <pre><code># عد تنازلي من 5 إلى 1
count = 5
while count > 0:
    print(count)
    count -= 1</code></pre>
        
        <h3>كلمات التحكم في الحلقات:</h3>
        <ul>
            <li><code>break</code>: لإنهاء الحلقة</li>
            <li><code>continue</code>: لتخطي التكرار الحالي</li>
            <li><code>else</code>: تنفذ عند انتهاء الحلقة طبيعياً</li>
        </ul>
        """,
        'level': 'متوسط',
        'code_example': '# اكتب كودك هنا',
        'video_url': 'https://www.youtube.com/embed/example4'
    },
    {
        'id': 5,
        'title': 'الدوال Functions',
        'content': """
        <h3>ما هي الدوال؟</h3>
        <p>الدوال هي كتل من التعليمات البرمجية قابلة لإعادة الاستخدام تؤدي مهمة محددة.</p>
        
        <h3>إنشاء دالة بسيطة:</h3>
        <pre><code>def greet():
    print("مرحباً بك!")

# استدعاء الدالة
greet()</code></pre>
        
        <h3>الدوال مع المعاملات Parameters:</h3>
        <pre><code>def greet(name):
    print(f"مرحباً {name}!")  # f-string لدمج المتغيرات مع النصوص

greet("أحمد")  # سيطبع: مرحباً أحمد!</code></pre>
        
        <h3>القيم الراجعة return:</h3>
        <pre><code>def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # سيطبع: 8</code></pre>
        
        <h3>قيم افتراضية للمعاملات:</h3>
        <pre><code>def greet(name="زائر"):
    print(f"مرحباً {name}!")

greet()          # سيطبع: مرحباً زائر!
greet("أحمد")   # سيطبع: مرحباً أحمد!</code></pre>
        """,
        'level': 'متقدم',
        'code_example': '# اكتب كودك هنا',
        'video_url': 'https://www.youtube.com/embed/example5'
    }
]

@app.route('/')
def home():
    return render_template('index.html', lessons=lessons)

@app.route('/lesson/<int:lesson_id>')
def lesson(lesson_id):
    lesson_item = next((lesson for lesson in lessons if lesson['id'] == lesson_id), None)
    if lesson_item:
        return render_template('lesson.html', lesson=lesson_item)
    return redirect(url_for('home'))

@app.route('/exercises')
def exercises():
    return render_template('exercises.html')

@app.route('/api/execute', methods=['POST'])
def execute_code():
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        if not code:
            return jsonify({'error': 'لا يوجد كود للتنفيذ'}), 400
        
        # Create a temporary file to store the code
        with tempfile.NamedTemporaryFile(suffix='.py', delete=False, mode='w', encoding='utf-8') as f:
            f.write(code)
            temp_file_path = f.name
        
        try:
            # Execute the Python code
            result = subprocess.run(
                [sys.executable, temp_file_path],
                capture_output=True,
                text=True,
                timeout=10  # 10 seconds timeout
            )
            
            # Clean up the temporary file
            try:
                os.unlink(temp_file_path)
            except:
                pass
            
            # Prepare the response
            response = {
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode
            }
            
            return jsonify(response)
            
        except subprocess.TimeoutExpired:
            return jsonify({'error': 'انتهى وقت تنفيذ الكود (10 ثواني)'}), 408
            
        except Exception as e:
            return jsonify({'error': f'خطأ في تنفيذ الكود: {str(e)}'}), 500
            
    except Exception as e:
        return jsonify({'error': f'خطأ في الخادم: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
