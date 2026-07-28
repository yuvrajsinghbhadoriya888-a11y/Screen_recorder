# Screen Recorder

A simple Python-based screen recorder that captures your computer screen and saves it as a video file.

## 📌 About the Project

I built this project to understand how screen recording works using Python. While developing it, I learned how to capture screenshots continuously, convert them into video frames, and save them as a video using OpenCV.

This project helped me improve my understanding of image processing, video creation, loops, timing, and working with external Python libraries.

## ✨ Features

* Records the entire screen.
* Saves the recording as an AVI video.
* Records for a fixed duration (10 seconds by default).
* Uses the XVID codec for video encoding.
* Automatically stops after the specified recording time.

## 🛠 Technologies Used

* Python
* OpenCV
* PyAutoGUI
* NumPy
* PyWin32

## 📂 Project Structure

```
Screen_recorder/
│── screen_recorder.py
│── README.md
```

## 🚀 How to Run

1. Clone the repository.
2. Install the required libraries:

```bash
pip install opencv-python pyautogui numpy pywin32
```

3. Run the project:

```bash
python screen_recorder.py
```

The recorded video will be saved as:

```
SC1.avi
```

## 📚 What I Learned

* Capturing screenshots using PyAutoGUI.
* Converting images into NumPy arrays.
* Using OpenCV to create and write video files.
* Understanding video codecs (XVID).
* Working with FPS (Frames Per Second).
* Using loops and timers to control recording duration.
* Managing projects with Git and GitHub.

## 🔮 Future Improvements

* Record microphone audio.
* Record system audio.
* Allow custom recording duration.
* Save recordings with unique filenames based on date and time.
* Add keyboard shortcuts to start and stop recording.
* Improve recording performance and FPS.



This project is part of my Python learning journey as I continue building beginner-friendly projects to strengthen my programming skills.
