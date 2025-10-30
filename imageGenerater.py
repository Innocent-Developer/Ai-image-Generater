from openai import OpenAI
import base64

# Initialize the OpenAI client (ensure you set your API key as environment variable)
client = OpenAI(api_key="")

def generate_ai_image(prompt, output_path="generated_image.png"):
    response = client.images.generate(
        model="gpt-image-1",  # DALL·E 3 model
        prompt=prompt,
        size="1024x1024"
    )

    # Extract and save image
    image_base64 = response.data[0].b64_json
    image_data = base64.b64decode(image_base64)
    with open(output_path, "wb") as f:
        f.write(image_data)

    print(f"AI Image generated and saved as {output_path}")

if __name__ == "__main__":
    prompt = input("Enter a description for your image: ")
    generate_ai_image(prompt)
