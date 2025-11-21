import tensorflow as tf
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
from tensorflow.keras import layers, models

# Generate synthetic data (replace with actual image data loading)
def generate_synthetic_data(num_samples=100, image_size=64):
    images = np.random.rand(num_samples, image_size, image_size, 3)
    labels = np.random.randint(0, 3, num_samples) # 3 classes: healthy, disease1, disease2
    return images, labels

# Create a simple CNN model
def create_model(image_size):
    model = models.Sequential([
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(image_size, image_size, 3)),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dense(3, activation='softmax') # 3 classes
    ])
    return model

# Main function
def main():
    # Generate synthetic data
    images, labels = generate_synthetic_data()
    image_size = images.shape[1]

    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

    # Create the model
    model = create_model(image_size)

    # Compile the model
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])

    # Train the model
    model.fit(X_train, y_train, epochs=10, validation_data=(X_test, y_test))

    # Evaluate the model
    loss, accuracy = model.evaluate(X_test, y_test)
    print(f"Loss: {loss}")
    print(f"Accuracy: {accuracy}")

    # Example prediction (using the first test image)
    example_image = X_test[0]
    example_image = np.expand_dims(example_image, axis=0) # Add batch dimension
    prediction = model.predict(example_image)
    predicted_class = np.argmax(prediction)
    print(f"Predicted class: {predicted_class}")

if __name__ == "__main__":
    main()