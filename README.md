# 🖼️ Detectify

**ImageSeeker** is a command-line tool for object detection and image search.  
It lets you add images, automatically detect objects, search by object type, find similar images, and list all indexed results — all from your terminal.

## 📦 Prerequisites

- Python 3.8 or later installed
- Git installed (optional, for cloning the repo)
- Internet connection (required for TensorFlow model download)

## 🚀 Quick Start

### 1. Set up a virtual environment

```
python -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate
```

### 2. Install dependencies

```
pip install --upgrade pip
pip install -r requirements.txt
pip install tensorflow matplotlib gdown
```

| 💡 If you’re using VS Code or PyCharm, remember to select your virtual environment as the Python interpreter.

## 🧩 Example Commands

### Add and detect objects

```
python image_search.py add example_images/image1.jpg
```

### Search images by object type

```
python image_search.py search --all car person
python image_search.py search --some car person
```

### Find similar images

```
python image_search.py similar --k 3 example_images/image3.jpg
python image_search.py similar example_images/image7.jpg
```

### List all indexed images

```
python image_search.py list
```

## ✨ Features

🔍 Object Detection: Automatically identifies and labels objects in images.

🧠 Similarity Search: Finds images with overlapping object sets using cosine similarity.

📂 Search by Description: Query images by one or more object types.

🖼️ Image Listing: View all indexed images with detected labels.

## 📘 Full Documentation

### Overview

This system provides a streamlined way to detect, index, and search for images based on detected objects.

- Object Detection – Uses TensorFlow to recognize objects in images.

- Image Search by Description – Finds images that contain all or some of the specified object types.

- Similarity Search – Calculates cosine similarity between object vectors to find related images.

- Image Listing – Displays all indexed images and their detected object labels.

### Use Cases

**UC1 — Add and Analyze an Image**
Add an image to the system for object detection and indexing:

```
python image_search.py add example_images/image1.jpg
Detected objects chair,dining table,potted plant
```

**UC2 — Search Images by Object Type** \
ALL mode → Must contain all listed objects:

```
python image_search.py search --all car person
example_images/image2.jpg: car,person,truck
example_images/image5.jpg: car,person,traffic light
2 matches found.
```

SOME mode → Must contain at least one of the listed objects:

```
python image_search.py search --some car person
example_images/image2.jpg: car,person,truck
example_images/image3.jpg: chair,person
example_images/image4.jpg: car
example_images/image5.jpg: car,person,traffic light
4 matches found.
```

**UC3 — Find Similar Images**\
Find the top K most similar images based on cosine similarity:

```
python image_search.py similar --k 3 example_images/image3.jpg
1.0000 example_images/image3.jpg
0.5000 example_images/image6.jpg
0.4082 example_images/image1.jpg
```

If K is not provided, all results are shown in descending similarity:

```
python image_search.py similar example_images/image7.jpg
0.5774 example_images/image1.jpg
```

**UC4 — List All Indexed Images** \
Display all stored images with their detected object labels:

```
python image_search.py list
example_images/image1.jpg: chair,dining table,potted plant
example_images/image2.jpg: car,person,truck
example_images/image3.jpg: chair,person
example_images/image4.jpg: car
example_images/image5.jpg: car,person,traffic light
example_images/image6.jpg: chair,couch
6 images found.
```

## ⚙️ Installation (Detailed)

1. Create and activate a virtual environment

```
   python -m venv venv
   source venv/bin/activate # On Windows: venv\Scripts\activate
```

2. Upgrade pip (optional but recommended)

   ```
   pip install --upgrade pip
   ```

3. Install all required packages
   ```
   pip install -r requirements.txt
   ```
4. Install additional dependencies (if not included)
   ```
   pip install tensorflow matplotlib gdown
   💡 Tip: If using an IDE like PyCharm or VS Code, select this environment as your Python interpreter.
   ```

## 🧠 Summary

ImageSeeker combines computer vision and search algorithms to make image organization and discovery simple and efficient — all within the command line
