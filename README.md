# MS_Spectrum_SNR v1.1

## What's new in v1.1

* **The window size is now in Da**, as labelled. v1.0 used it as a number of data points, so the noise could include the sides of the peak and did not match the shaded region. SNR values will differ from v1.0, so please recalculate earlier results.
* CSV files with a header row now load correctly.
* Debug messages are no longer printed.
* Added `requirements.txt` and tests.

## Version history

| Version | File | Changes |
| --- | --- | --- |
| v1.1 | `SNRatio_MassSpec.ipynb` | Fixes listed above |
| v1.0 | [`older_versions/SNRatio_MassSpec_v1.0.ipynb`](older_versions/SNRatio_MassSpec_v1.0.ipynb) | First version |

A graphical application for analyzing mass spectral data and calculating Signal-to-Noise Ratio (SNR).

[![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

## Overview
--------

The MS_Spectrum_SNR provides an intuitive interface for loading and analyzing mass spectrometry data. It features:

* CSV file loading for mass spectral data
* Interactive SNR calculation
* Real-time visualization
* Error handling and validation

## Installation
------------

```bash
pip install -r requirements.txt notebook
```

## Features
--------

### Data Loading
* Supports CSV files with m/z and intensity values
* Automatic data validation
* Error handling for invalid files

### Analysis
* SNR calculation with customizable window size
* Real-time spectrum visualization
* Peak detection and marking

### Visualization
* Interactive matplotlib plots
* Clear peak and noise region highlighting
* Detailed result display

## Usage
-----

### Basic Usage

Open the notebook and run its first cell:

```bash
jupyter notebook SNRatio_MassSpec.ipynb
```

### Example Workflow

1. Load CSV file containing mass spectral data
2. Enter target m/z value
3. Set window size (default: 50 Da). Points further than this from the peak count as noise, so use a smaller value for a narrow m/z range
4. Click "Calculate SNR"
5. View results in the visualization window

## Technical Details
-----------------

### SNR Calculation

The SNR is calculated using the formula:

SNR = Signal Height / Noise Standard Deviation

Where:
- Signal Height: Intensity at the target m/z value
- Noise Standard Deviation: Standard deviation of intensities outside the specified window

The signal height includes any background under the peak, and other peaks outside the window raise the noise value.

### Implementation Notes

* Uses NumPy for efficient numerical operations
* Matplotlib for visualization
* Tkinter for GUI components
* Error handling for invalid inputs and edge cases

## Output Example

![image](https://github.com/user-attachments/assets/313e5c49-99c5-4f36-b8bd-d0fa28e07279)




## Contributing
------------

Contributions are welcome! Please submit pull requests with:

1. Clear documentation of changes
2. Updated tests if applicable
3. Consistent code style

## License
-------

MIT License

Copyright (c) [2025] [Rohith Krishna]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
