from selenium import webdriver
import google.generativeai as genai
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


assessment_url = input("Enter the assessment URL: ")
api_key = input("Enter your API key: ")

# driver = webdriver.Chrome()

try:
    # driver.get(assessment_url)
    # driver.save_screenshot('screenshot.png')
    base64_image = encode_image('3.png')
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    response = model.generate_content([
        "Analyze the following screenshot from an online assessment platform. Give me only the correct answer. example: 'A'.",
        { "mime_type": "image/jpeg", "data": base64_image }
    ])
    
    print("Response from API:", response.text)
    # input("Press Enter to close the browser...")
finally:
    # driver.quit()
    print('Successfully closed the browser.')