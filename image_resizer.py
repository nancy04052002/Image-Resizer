import os
from PIL import Image

def resize_images(input_folder, output_folder, width, height, output_format="JPEG"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)

        if not os.path.isfile(file_path):
            continue

        try:
            with Image.open(file_path) as img:
                resized_img = img.resize((width, height))
                base_name, _ = os.path.splitext(filename)
                new_filename = f"{base_name}.{output_format.lower()}"
                resized_img.save(os.path.join(output_folder, new_filename), output_format)

                print(f"Processed: {filename} → {new_filename}")
        except Exception as e:
            print(f"Skipping {filename}: {e}")

if __name__ == "__main__":
    input_folder = "input_images"
    output_folder = "output_images" 
    width, height = 300, 300          
    output_format = "JPEG"            

    resize_images(input_folder, output_folder, width, height, output_format)