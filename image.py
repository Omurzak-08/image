from PIL import Image
import os

folder_path = r'C:\Users\OMURZAK\Documents\tomato and cucumber\test\onion'
target_size = (150, 100)

if not os.path.exists(folder_path):
    print('Мындай папка жок')
    exit()

image_choice = ('.png', '.jpg', '.jpeg', '.svg', '.bmp', '.gif')
files = [i for i in os.listdir(folder_path) if i.lower().endswith(image_choice)]
files.sort()

for index, file in enumerate(files, start=1):
    ext = os.path.splitext(file)[1]
    new_name = f'surot{index}{ext}'
    old_path = os.path.join(folder_path, file)
    new_path = os.path.join(folder_path, new_name)

    try:
        with Image.open(old_path) as img:
            img = img.resize(target_size, Image.Resampling.LANCZOS)
            img.save(new_path)

        # удаляем оригинал, если имя изменилось
        if old_path != new_path:
            os.remove(old_path)

        print(f'{file} → {new_name}: Озгорулду')

    except Exception as e:
        print(f'Ошибка при обработке {file}: {e}')
        try:
            os.remove(old_path)  # удалить битое изображение
            print(f'{file} удалён из-за ошибки')
        except Exception as del_err:
            print(f'Не удалось удалить {file}: {del_err}')

print('Код иштеп бутту ✅')
