# Linear Regression from Scratch

A small Python project exploring Simple Linear Regression through mathematical calculations rather than relying on machine learning libraries.

## About the Project

This project implements a basic Linear Regression model using the Least Squares Method.

The program accepts two datasets (X and Y), calculates the slope and intercept of the regression line, and uses the resulting equation to predict values.

It also provides an option to visualize the original data points and the calculated regression line.

## Features

- Accepts custom X and Y datasets.
- Calculates regression coefficients mathematically.
- Generates predictions for user-provided inputs.
- Displays the regression equation.
- Visualizes data points and the regression line.
- Provides an interactive command-line interface. (with a little animation too!)

## Mathematical Approach

The program calculates the regression equation:

`y = mx + c`

Where:
- `m` is the slope.
- `c` is the y-intercept.

Both coefficients are calculated using the Least Squares Method.

## Technologies Used

- Python
- Matplotlib (data visualization)

The regression calculations are implemented directly using Python arithmetic and loops, without NumPy or Scikit-learn.

## How to Run

Install Matplotlib:

`pip install matplotlib`

Run:

`python RegressIN.py`

Enter the X and Y datasets as numerical lists when prompted.

Example:

X: `[1, 2, 3, 4, 5]`

Y: `[20, 35, 45, 60, 75]`

## Project History

Originally developed on **4 January 2024**.

An early experiment in understanding regression mathematics and translating mathematical calculations into a working Python program.

The original implementation is preserved alongside the corrected version.

---

*Built by Sai Varshith.*
