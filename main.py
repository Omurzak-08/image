from fastapi import FastAPI, UploadFile, File, HTTPException
import io
import uvicorn
import torch
from torchvision import  transforms
import torch.nn as nn
from PIL import Image
import streamlit as st

class CheckImage(nn.Module):
  def __init__(self):
    super().__init__()
    self.first = nn.Sequential(
        nn.Conv2d(3, 64, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(64, 128, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(128, 256, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2)
    )
    self.second = nn.Sequential(
        nn.Flatten(),
        nn.Linear(256 * 16 * 16, 256),
        nn.ReLU(),
        nn.Linear(256, 4)
    )

  def forward(self, x):
    first_x = self.first(x)
    second_x = self.second(first_x)
    return second_x

transform_data = transforms.Compose([
    transforms.Resize((128,128)),
    transforms.ToTensor()
])

check_image_app = FastAPI()
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = CheckImage()
model.load_state_dict(torch.load('model_image_own.pth', map_location=device))
model.to(device)
model.eval()

classes = ['cucumber', 'onion', 'potato', 'tomato']

st.title('IMAGE CLASSIFIER')

st.text('Загрузите изображение')

file = st.file_uploader('Выберите изображение', type=['png', 'svg', 'jpeg', 'jpg', 'webp'])


if not file:
    st.info('Загрузите изображение :D')
else:
    st.image(file, caption='Загруженное изображение')

if st.button('Определить изображение 🔎'):

    try:
        image_data = file.read()
        if not image_data:
            raise HTTPException(status_code=400, detail='Файл кошулган жок')

        img = Image.open(io.BytesIO(image_data))
        image_tensor = transform_data(img).unsqueeze(0).to(device)

        with torch.no_grad():
            y_pred = model(image_tensor)
            pred = y_pred.argmax(dim=1).item()
        st.success(f'Answer: {classes[pred]}')

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



# if __name__ == '__main__':
#     uvicorn.run(check_image_app, host='127.0.0.1', port=8080)