# Weak Evolution of Cosmic Atomic Hydrogen over the Past 4.5 Billion Years

![GitHub license](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-brightgreen)
![Research](https://img.shields.io/badge/research-paper-critical)
![Status](https://img.shields.io/badge/status-active-success)

## Overview

This repository contains the Python implementation of the research paper **"Weak Evolution of Cosmic Atomic Hydrogen over the Past 4.5 Billion Years"** by Chuan-Peng Zhang et al. The paper investigates the evolution of cosmic atomic hydrogen (HI) density, $Ω_{\mathrm{HI}}$, over the last 4.5 billion years. Using a combination of HI spectra from the Five-hundred-meter Aperture Spherical Telescope (FAST) and optical spectroscopy from the Dark Energy Spectroscopic Instrument (DESI), the study provides critical insights into the weak evolution of HI gas reservoirs and their role in the decline of the cosmic star formation rate density (CSFRD).

### Core Idea

The paper reveals that while the CSFRD has declined sharply toward the present day, the evolution of atomic hydrogen (HI) density is relatively weak. This weak evolution suggests that the depletion of HI gas is not the primary driver of the CSFRD decline. Instead, molecular gas density and other factors play a more significant role in regulating star formation. The study provides a stringent benchmark for models of gas accretion, phase conversion, and star formation regulation.

---

## How It Works

This implementation reproduces the key results of the paper using Python. The script, `implementation.py`, performs the following tasks:

1. **Data Preprocessing**: 
   - Combines HI spectra data from FAST with optical spectroscopy data from DESI for ~2.5 million galaxies.
   - Applies systematic corrections to account for observational biases.

2. **Cosmic HI Density Calculation**:
   - Computes $Ω_{\mathrm{HI}}$ over redshift intervals $0<z<0.41$ using the combined dataset.
   - Quantifies the evolution of $Ω_{\mathrm{HI}}$ over the past 4.5 billion years.

3. **Benchmarking Against CSFRD**:
   - Compares the decline in $Ω_{\mathrm{HI}}$ with the sharper decline in CSFRD.
   - Evaluates the HI gas fraction at fixed stellar mass to confirm weak evolution across the galaxy population.

4. **Visualization**:
   - Generates plots to visualize the evolution of $Ω_{\mathrm{HI}}$ and its comparison with CSFRD trends.

---

## Installation

To use this implementation, ensure you have Python 3.8 or higher installed. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/your-username/weak-evolution-hi.git
cd weak-evolution-hi
pip install -r requirements.txt
```

---

## Usage

The script `implementation.py` can be run directly to reproduce the results. Below are the usage instructions:

### Running the Script

```bash
python implementation.py
```

### Input Data

The script assumes access to the following datasets:
- **FAST HI Spectra**: High-resolution HI data from the Five-hundred-meter Aperture Spherical Telescope.
- **DESI Optical Spectroscopy**: Redshift and galaxy properties from the Dark Energy Spectroscopic Instrument.

Ensure the datasets are stored in the `data/` directory with filenames:
- `fast_hi_spectra.csv`
- `desi_optical_spectroscopy.csv`

### Output

The script generates the following outputs:
1. **Cosmic HI Density Evolution**:
   - A CSV file (`output/omega_hi_evolution.csv`) containing $Ω_{\mathrm{HI}}$ values across redshift intervals.
2. **Plots**:
   - A PNG file (`output/omega_hi_vs_csfrd.png`) comparing the evolution of $Ω_{\mathrm{HI}}$ with CSFRD.
3. **Summary Statistics**:
   - A text file (`output/summary_statistics.txt`) summarizing key findings.

---

## Example

Below is an example of running the script and interpreting the outputs:

```bash
python implementation.py
```

After execution, inspect the generated files in the `output/` directory:
- Open `omega_hi_vs_csfrd.png` to visualize the trends.
- Review `summary_statistics.txt` for numerical insights.

---

## Dependencies

This implementation relies on the following Python libraries:
- `numpy`: For numerical computations.
- `pandas`: For data manipulation.
- `matplotlib`: For plotting results.
- `scipy`: For statistical analysis.

Install all dependencies via `pip install -r requirements.txt`.

---

## Contributing

Contributions are welcome! If you find issues or want to improve the implementation, feel free to open an issue or submit a pull request.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## References

- **Paper**: [Weak Evolution of Cosmic Atomic Hydrogen over the Past 4.5 Billion Years](https://arxiv.org/pdf/2607.05326v1)
- **FAST Telescope**: [FAST Official Website](https://fast.bao.ac.cn/)
- **DESI Collaboration**: [DESI Official Website](https://www.desi.lbl.gov/)

---

## Contact

For questions or feedback, please reach out to [your-email@example.com](mailto:your-email@example.com).