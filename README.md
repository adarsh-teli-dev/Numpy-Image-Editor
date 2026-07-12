# 🖼️ NumPy Image Editor

A simple menu-driven image editor built using **Python**, **NumPy**, and **OpenCV**.

This project was built to understand how images are represented as NumPy arrays and how common image processing operations can be implemented using NumPy without relying on OpenCV's built-in editing functions.

---

## 📌 Features

- 🌞 Increase Brightness
- 🌑 Decrease Brightness
- 🎭 Negative Image
- ⚫ Grayscale Conversion
- ⚪ Black & White Conversion (Thresholding)
- ↔️ Horizontal Flip
- ↕️ Vertical Flip
- ✂️ Image Cropping
- 🔵 Blue Channel Extraction
- 🟢 Green Channel Extraction
- 🔴 Red Channel Extraction
- ℹ️ Image Information Viewer

All processed images are saved as:

```
images/output.jpg
```

---

## 📂 Project Structure

```
numpy-image-editor/
│
├── images/
│   ├── input.jpg
│   ├── handwritten.jpg
│   └── output.jpg
│
├── main.py
├── operations.py
├── README.md
└── requirements.txt
```

---

## 🚀 Technologies Used

- Python
- NumPy
- OpenCV

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/your-username/numpy-image-editor.git
```

Go into the project directory

```bash
cd numpy-image-editor
```

Install dependencies

```bash
pip install numpy opencv-python
```

---

## ▶️ Running the Project

Run

```bash
python main.py
```

You will see the following menu

```
========== NUMPY IMAGE EDITOR ==========

1. Increase Brightness
2. Decrease Brightness
3. Negative Image
4. Grayscale
5. Black & White
6. Flip Horizontal
7. Flip Vertical
8. Crop
9. Blue Channel
10. Green Channel
11. Red Channel
12. Image Information
0. Exit
```

Choose any option and the processed image will be saved inside the **images** folder.

---

## 🧠 NumPy Concepts Used

This project demonstrates several important NumPy concepts including:

- Creating and manipulating arrays
- 3D NumPy arrays
- Image representation using NumPy
- Array slicing
- Boolean Indexing
- Broadcasting
- Vectorization
- Data type conversion (`astype`)
- Clipping values (`np.clip`)
- Image channel manipulation
- Thresholding using `np.where`
- Working with axes

---

## 📷 Implemented Operations

### Brightness Adjustment

Uses broadcasting and clipping to safely increase or decrease brightness.

---

### Negative Image

Creates the image negative using

```python
255 - image
```

---

### Grayscale Conversion

Converts RGB images into grayscale using

```python
image.mean(axis=2)
```

and also supports weighted grayscale conversion.

---

### Black & White

Converts grayscale images into binary images using thresholding with

```python
np.where()
```

---

### Flip Operations

Implemented using NumPy slicing.

Horizontal Flip

```python
image[:, ::-1]
```

Vertical Flip

```python
image[::-1]
```

---

### Cropping

Implemented using NumPy slicing.

```python
image[row_start:row_end,
      col_start:col_end]
```

---

### RGB Channel Extraction

Extracts individual color channels by setting unwanted channels to zero.

---

## 🎯 Learning Objectives

This project was built to understand

- How images are stored as NumPy arrays
- Image manipulation without OpenCV image processing functions
- Practical applications of broadcasting
- Boolean indexing in real-world scenarios
- Channel-wise image processing
- Writing reusable Python functions

---



## 👨‍💻 Author

**Adarsh Teli**

B.Tech Artificial Intelligence & Machine Learning

---

## ⭐ If you like this project

Give the repository a ⭐ on GitHub if you found it useful or learned something from it.