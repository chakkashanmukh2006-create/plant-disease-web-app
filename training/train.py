import os
import ssl
import certifi
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Fix SSL certificate verification issue on macOS
os.environ['SSL_CERT_FILE'] = certifi.where()
ssl._create_default_https_context = ssl._create_unverified_context

# Path to dataset folder relative to this script
train_dir = '../dataset/raw/color/'

# Data generators for training and validation with rescaling and split
datagen = ImageDataGenerator(validation_split=0.2, rescale=1./255)

train_generator = datagen.flow_from_directory(
    train_dir,
    target_size=(224, 224),
    batch_size=32,
    subset='training',
    class_mode='categorical'
)

val_generator = datagen.flow_from_directory(
    train_dir,
    target_size=(224, 224),
    batch_size=32,
    subset='validation',
    class_mode='categorical'
)

# Load MobileNetV2 base model with pretrained weights (no top layer)
base_model = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights='imagenet'
)

# Add global average pooling and output dense layer for classes
x = tf.keras.layers.GlobalAveragePooling2D()(base_model.output)
output = tf.keras.layers.Dense(train_generator.num_classes, activation='softmax')(x)

model = tf.keras.Model(inputs=base_model.input, outputs=output)

# Compile model with Adam optimizer and categorical_crossentropy loss
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

print("Starting training...")
model.fit(train_generator, validation_data=val_generator, epochs=5)
print("Training complete.")

# Save the trained model to your backend folder
model_save_path = '../backend/plant_disease_model.h5'
model.save(model_save_path)
print(f"Model saved successfully at {model_save_path}")
