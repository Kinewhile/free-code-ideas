from pdf2image import convert_from_path
import os
import time

pdf_path = r"C:\Users\kerols\Downloads\dfad\pdf.pdf"  # المسار بتاعك
output_folder = os.path.join(os.path.dirname(pdf_path), "images")
os.makedirs(output_folder, exist_ok=True)

poppler_path = r"C:\poppler-25.07.0\Library\bin"

print("⏳ جاري تحويل صفحات PDF إلى صور... استنى لحظات (حسب حجم الملف)\n")

try:
    start_time = time.time()
    pages = convert_from_path(pdf_path, 200, poppler_path=poppler_path)  # قلل الجودة شوية لتسريع
    print(f"✅ عدد الصفحات: {len(pages)}")

    for i, page in enumerate(pages, start=1):
        image_path = os.path.join(output_folder, f"page_{i}.jpg")
        page.save(image_path, "JPEG")
        print(f"🖼️ تم حفظ الصفحة {i}")

    print(f"\n🎉 تم بنجاح! الوقت المستغرق: {round(time.time() - start_time, 2)} ثانية")
except Exception as e:
    print("❌ حصل خطأ:")
    print(e)
