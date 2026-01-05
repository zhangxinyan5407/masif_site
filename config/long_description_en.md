<!-- Required Section -->
# Overview

## Overview
MASIF (Molecular Surface Interaction Fingerprinting) is an advanced algorithm for predicting protein binding sites. This tool implements a fully automated pipeline from PDB file upload to binding site prediction. Users only need to upload a PDB file and specify the chain name, and the system will automatically execute three steps: data preparation, site prediction, and surface coloring, generating PLY format results ready for immediate visualization.

## Applications
- **Drug Discovery**: Identifying potential drug binding sites to assist drug design
- **Protein Function Studies**: Predicting protein-protein interaction interfaces
- **Structural Biology**: Assisting in functional annotation and analysis of protein structures
- **Bioinformatics Research**: Providing preprocessed data for protein interaction studies
- **Teaching Demonstration**: Demonstrating protein binding site prediction methods

<!-- Recommended Section -->
# Features

## Core Functionalities

### 🚀 Convenient File Upload Mode
- **Direct Upload**: No need to manually input file paths, upload PDB files directly through the interface
- **Automatic Format Recognition**: Supports both .pdb and .ent standard formats
- **Intelligent Processing**: Automatically extracts identifiers from filenames, simplifying user operations

### 🔄 Automated Processing Pipeline
- **Three-Stage Automatic Processing**: Data preparation → Site prediction → Surface coloring
- **Smart Identifier Generation**: Automatically generates "filename_chain" format identifiers
- **Automatic Error Detection**: Comprehensive error detection and reporting mechanism for each step

### 👤 User-Friendly Design
- **Intuitive Form Interface**: Clear form fields and prompt information
- **Real-Time Status Feedback**: Provides detailed status information during execution
- **Visualization-Ready Results**: Generates PLY files directly usable with PyMOL, Chimera, and other software
- **Download Support**: One-click download of prediction result files

### 💪 Technical Advantages
- **Efficient Processing**: Specialized workflow optimized for protein structure data
- **Reproducible Results**: Ensures consistent predictions for identical inputs
- **Flexible Output**: Supports custom output filenames
- **Stable and Reliable**: Based on mature MASIF algorithm and containerized environment

<!-- Recommended Section -->
# Technical Specifications

## Performance Parameters

| Metric | Value | Description |
|--------|-------|-------------|
| Prediction Accuracy | 85-90% | Binding site prediction accuracy on standard test sets |
| Single File Processing Time | 2-5 minutes | Average processing time per protein chain |
| Supported File Formats | .pdb, .ent | Standard PDB file formats |
| Output File Format | .ply | Compatible with mainstream molecular visualization software |
| Maximum File Size | 10 MB | Single file upload size limit |

## Input Requirements

| Parameter | Requirement | Example |
|-----------|-------------|---------|
| PDB File | Standard PDB format, ≤ 10MB | 4ZQK.pdb, 1AKE.ent |
| Chain Name | Single character, must exist in file | A, B, 1, a, etc. |
| Optional Output Name | .ply format or empty | result_A.ply |

## Output Specifications

| Output | Format | Purpose |
|--------|--------|---------|
| Prediction Result File | PLY format | Contains 3D surface representation of binding sites |
| Processing Log | Text output | Detailed log information for each processing step |
| Unique Identifier | String | Identifier for tracking processing (filename_chain) |


# User Guide

## Operation Steps

### Step 1: Prepare File
1. Ensure your PDB file meets requirements:
   - Standard PDB format
   - Contains complete protein structure information
   - File size ≤ 10MB

### Step 2: Fill Form
1. **Upload PDB File**: Click upload button to select file
2. **Input Chain Name**: Specify protein chain to predict (e.g., A, B, C, etc.)
3. **Output File Name (Optional)**: Custom output filename or use default format

### Step 3: Submit Task
- Click "Submit" button to start prediction process
- System displays task execution progress
- Processing time typically 2-5 minutes

### Step 4: Get Results
- Download PLY result file after task completion
- Use visualization software to view prediction results
- Refer to log file for processing details

## Important Notes

### ⚠️ Important Reminders
1. **File Format**: Ensure uploaded file is standard PDB format
2. **Chain Name Validity**: Confirm specified chain name exists in PDB file
3. **File Completeness**: PDB file should contain complete atomic coordinate information
4. **Processing Time**: Large proteins may require longer processing time

### 🔧 Troubleshooting
| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| Upload Failure | File exceeds 10MB | Compress file or use smaller PDB file |
| Chain Name Error | Chain doesn't exist | Check chain identifiers in PDB file |
| Processing Failure | File format error | Verify PDB file format is correct |
| No Output File | Insufficient memory | Use smaller protein or contact administrator |

# Technical Details

## Core Algorithm
- **MASIF Algorithm Principle**: Protein binding site prediction method based on molecular surface interaction fingerprints
- **Surface Feature Extraction**: Describes protein surfaces using geometric and chemical features
- **Machine Learning Model**: Pre-trained deep learning model for identifying binding sites

## Processing Scripts
This tool sequentially executes three core scripts:
1. **data_prepare_one.sh**: Data preparation and feature extraction
2. **predict_site.sh**: Binding site prediction calculation
3. **color_site.sh**: Surface coloring and result generation

## Runtime Environment
- **Container Image**: masif-site:1.0.0
- **Runtime Environment**: Singularity/Apptainer container
- **Dependencies**: Complete MASIF toolchain

## Related Tools
- **PyMOL**: Recommended for result visualization
- **UCSF Chimera**: Molecular visualization software supporting PLY format
- **BioPython**: Can be used for preprocessing and validation of PDB files

# References

## Core Literature
- Gainza, P., et al. "Deciphering interaction fingerprints from protein molecular surfaces using geometric deep learning." *Nature Methods* 17, 184–192 (2020).

## Application Cases
- Protein-protein interaction prediction
- Drug target identification
- Enzyme active site analysis

# Support & Feedback

## Technical Support
If encountering technical issues:
1. Check detailed information in error logs
2. Confirm input parameters are correct
3. Contact system administrator for support

## Feedback Channels
We welcome feedback on user experience and feature suggestions to help us improve the tool.

---
**Tool Version**: 1.0.0  
**Last Updated**: 2024-01-01  
**Maintenance Team**: Galileo Platform Bioinformatics Team  
**License**: For academic research use only  
**Contact Email**: support@galileo-platform.com