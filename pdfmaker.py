from PIL import Image
import os

# المسار بتاع المجلد اللي فيه الصور
folder_path = r"C:\Users\kerols\Downloads\quiz2"
output_pdf = os.path.join(folder_path, "output.pdf")

# الامتدادات اللي هنتعامل معاها
extensions = (".jpg", ".jpeg", ".png", ".bmp", ".gif")

# جمع كل الصور بالترتيب الأبجدي
image_files = [f for f in os.listdir(folder_path) if f.lower().endswith(extensions)]
image_files.sort()

# تحميل الصور
images = []
for file in image_files:
    path = os.path.join(folder_path, file)
    img = Image.open(path)
    # تحويل الصورة لـ RGB (ضروري للـ PDF)
    if img.mode != "RGB":
        img = img.convert("RGB")
    images.append(img)

if images:
    # حفظ كملف PDF واحد
    first_image = images[0]
    first_image.save(output_pdf, save_all=True, append_images=images[1:])
    print("✅ تم إنشاء ملف PDF بنجاح في:", output_pdf)
else:
    print("❌ لم يتم العثور على أي صور في المجلد.")
