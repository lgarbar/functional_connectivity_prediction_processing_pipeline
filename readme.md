# Functional Connectivity Behavioral Prediction Pipeline

This repository contains a modular Python pipeline to compute functional connectivity (FC) correlations from fMRI data, predict behavioral measures, cluster the results, and generate annotated heatmaps. It is designed to be flexible for different network parcellations and behavioral datasets.

## Table of Contents

- [Overview](#overview)  
- [Directory Structure](#directory-structure)  
- [Dependencies](#dependencies)  
- [Usage](#usage)  
- [Pipeline Modules](#pipeline-modules)  
- [Output](#output)  
- [License](#license)

## Overview

The pipeline performs the following steps:

1. Loads participant behavioral and FC data.
2. Filters participants based on median framewise displacement (FD).
3. Computes edge-wise correlations between predefined networks.
4. Fits linear models predicting behavioral measures from FC edges.
5. Generates a prediction matrix of t-values for each network pair.
6. Performs hierarchical clustering on the prediction matrix.
7. Creates heatmaps showing:
   - Upper triangle: FC correlation values  
   - Lower triangle: prediction t-values
   - Adaptive font and colorbar sizing based on matrix size
8. Saves both `.parquet` matrices and `.pdf` figures for each behavioral feature.

## Directory Structure
rest_corr_pipeline/
├── config.py              # Paths, environment settings
├── data_io.py             # Functions to load and filter data
├── processing.py          # Edge extraction, t-value computation, clustering
├── visualization.py       # Heatmap plotting
├── main.py                # Orchestrates the pipeline
├── utils.py               # (Optional) helper functions
├── README.md              # This documentation
└── outputs/               # Generated results (parquet + figures)

## Dependencies

Python packages required:

- numpy  
- pandas  
- scipy  
- statsmodels  
- matplotlib  
- seaborn  
- fastparquet (for saving parquet files)  

Install via pip:
```bash
pip install numpy pandas scipy statsmodels matplotlib seaborn fastparquet
```

## Usage

1. Clone the repository:
```bash
git clone https://github.com/yourusername/rest_corr_pipeline.git
cd rest_corr_pipeline
```

2. Configure paths in `config.py` to point to your FC data, behavioral files, and output directories.

3. Run the main pipeline:
```bash
python main.py
```

4. Outputs (parquet files and annotated heatmaps) will be saved in the destination folder specified in `config.py`.

## Pipeline Modules

### config.py
- Contains all file paths, constants, and environment settings.

### data_io.py
- Functions for reading CSV/TSV data.
- Filters participants based on median FD.

### processing.py
- Extracts upper-triangle FC edges.
- Generates t-value prediction matrices.
- Clusters matrices hierarchically.

### visualization.py
- Generates heatmaps with adaptive figure and annotation sizing.
- Displays both FC correlations and prediction t-values.

### main.py
- Calls all functions in order.
- Iterates over behavioral measures.
- Saves intermediate parquet files and PDF heatmaps.

## Output

For each behavioral feature:

- `*_cluster_results.parquet`: clustered t-value matrix.  
- `*_cluster_results.pdf`: annotated heatmap figure.  

## License

This repository is licensed under the MIT License.
