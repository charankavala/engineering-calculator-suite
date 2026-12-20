# Engineering Calculator Suite

## About the Project

I made this project to practise Python and use it for some basic engineering calculations.

While working on engineering problems, I noticed that calculations like stress, strain and unit conversions are repeated quite often. So I decided to write a few small Python programs that can perform these calculations by taking values from the user.

The project currently contains three programs that can be used separately.

## Programs Included

### 1. Stress Calculator
This program calculates stress based on the applied force and cross-sectional area.

- Takes force as input in Newtons.
- Accepts area in different units.
- Calculates stress using the formula:

  Stress = Force / Area

- Displays the result in Pa, kPa and MPa.

### 2. Strain Calculator
This program calculates strain based on the change in length of an object.

- Takes original length as input.
- Takes change in length as input.
- Calculates strain using:

  Strain = Change in Length / Original Length

### 3. Mechanical Unit Converter

This program converts commonly used engineering units.

The available conversions are:

- Newton to Kilonewton
- Kilonewton to Newton
- Meter to Millimeter
- Millimeter to Meter
- Celsius to Fahrenheit
- Fahrenheit to Celsius

## How to Run the Project

There are two ways to use these programs.

### Option 1: Run the Windows Applications

I have packaged the three Python programs into standalone Windows executable files using PyInstaller.

1. Download the ZIP file from the link below.
2. Extract the downloaded ZIP file.
3. Open the extracted folder.
4. Double-click the calculator you want to use.

No separate Python installation is needed to run the packaged applications.

### Option 2: Run the Python Source Files

If you want to run the original Python programs:

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run the required file:

```bash
python stress_calculator.py
```

You can also run:

```bash
python calc_strain.py
python unit_convertor.py
```

## Download

**Windows Applications:**

[Download Engineering Calculator Suite v1.0](https://github.com/charankavala/engineering-calculator-suite/releases/download/v1.0/Engineering-Calculator-Suite-v1.0.zip)

The ZIP contains all three executable applications.

## Tools Used

- Python 3
- Visual Studio Code
- Git and GitHub
- PyInstaller

## What I Learned

Through this project, I got practical experience writing Python programs, taking user input, performing calculations, handling invalid inputs and creating executable applications.

I also learned how to use GitHub to maintain my code and publish a downloadable release.

This is my first version of the Engineering Calculator Suite. I would like to add more engineering calculations and improve the programs as I learn more.
