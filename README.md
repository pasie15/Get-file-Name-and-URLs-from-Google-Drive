# Google Drive File Extractor

A Python-based tool for extracting file names and shareable links from Google Drive folders using the Google Drive API. This project provides a simple, automated way to catalog files stored in Google Drive folders and export the information to CSV format.

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [File Structure](#file-structure)
- [Troubleshooting](#troubleshooting)
- [Security Considerations](#security-considerations)
- [Contributing](#contributing)
- [License](#license)

## Project Overview

This project consists of two main scripts that interact with the Google Drive API to extract file information:

- **`extract_drive_files.py`** - A general-purpose Google Drive file extractor
- **`extract_minecraft_videos.py`** - A specialized script for extracting Minecraft video files (legacy)

The primary script (`extract_drive_files.py`) connects to your Google Drive account, scans a specified folder, and creates a CSV file containing file names and their corresponding shareable links.

## Features

- 🔐 **Secure OAuth2 Authentication** - Uses Google's official authentication flow
- 📁 **Flexible Folder Targeting** - Extract files from any Google Drive folder
- 📊 **CSV Export** - Generates clean CSV files with filename and link columns
- ⚙️ **Configurable Defaults** - Easy customization via `config.py`
- 🎯 **Rate Limiting** - Respects Google Drive API rate limits
- 🔍 **Error Handling** - Comprehensive error handling and user feedback

## Prerequisites

Before using this project, ensure you have:

### System Requirements
- **Python 3.6 or higher**
- **Google Cloud Console account** (free tier available)
- **Google Drive folder ID** (the folder you want to extract files from)

### Google Cloud Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the **Google Drive API** for your project:
   - Navigate to "APIs & Services" → "Library"
   - Search for "Google Drive API"
   - Click "Enable"
4. Create OAuth2 credentials:
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "OAuth client ID"
   - Choose "Desktop app" as the application type
   - Download the credentials file and save it as `credentials.json` in the project directory

## Installation

### 1. Clone or Download the Project
```bash
# Clone the repository
git clone <repository-url>
cd google-drive-file-extractor

# Or download the files directly
# Ensure all files are in the same directory
```

### 2. Install Python Dependencies
```bash
# Install required packages
pip install -r requirements.txt
```

### 3. Set Up Google Cloud Credentials
Place your downloaded `credentials.json` file in the project root directory.

### 4. Verify Installation
```bash
# Test the installation
python extract_drive_files.py --help
```

## Configuration

The project uses [`config.py`](config.py) for default settings. You can customize these values:

```python
# config.py

# Default Google Drive folder ID to scan
DEFAULT_FOLDER_ID = '1zRcaTvPnbUpu8dM_PVhWlaFIFU2kP1Im'

# Default output CSV filename
DEFAULT_OUTPUT_FILENAME = 'drive_files.csv'
```

### Finding Your Folder ID
To extract files from a different folder:

1. Open Google Drive in your browser
2. Navigate to the folder you want to extract files from
3. Look at the URL: `https://drive.google.com/drive/folders/FOLDER_ID_HERE`
4. Copy the folder ID from the URL

### Custom Configuration
You can override defaults using command-line arguments:
- `--folder_id`: Specify a different folder ID
- `--output_file`: Specify a different output filename

## Usage

### Basic Usage (Using Defaults)
```bash
# Extract files using default settings from config.py
python extract_drive_files.py
```

### Custom Usage Examples

#### Extract from a Specific Folder
```bash
# Extract files from a custom folder
python extract_drive_files.py --folder_id "your-folder-id-here"
```

#### Custom Output Filename
```bash
# Extract with custom output filename
python extract_drive_files.py --output_file "my_files.csv"
```

#### Combine Custom Options
```bash
# Use both custom folder and filename
python extract_drive_files.py --folder_id "1a2B3c4D5e6F7g8H" --output_file "project_files.csv"
```

### First-Time Authentication
When running the script for the first time:

1. The script will open your default browser
2. Sign in with your Google account
3. Grant permission to access your Google Drive
4. A `token.json` file will be created for future use

### Output Format
The generated CSV file will contain:

| filename | link |
|----------|------|
| Document1.pdf | https://drive.google.com/file/d/FILE_ID/view |
| Image.jpg | https://drive.google.com/file/d/FILE_ID/view |
| Video.mp4 | https://drive.google.com/file/d/FILE_ID/view |

## File Structure

```
google-drive-file-extractor/
├── extract_drive_files.py      # Main extraction script
├── extract_minecraft_videos.py # Legacy Minecraft-specific script
├── config.py                   # Configuration defaults
├── requirements.txt            # Python dependencies
├── credentials.json             # Google Cloud credentials (create this)
├── token.json                 # OAuth token (auto-generated)
├── README.md                  # This file
└── drive_files.csv            # Output file (auto-generated)
```

### Key Files Explained

- **[`extract_drive_files.py`](extract_drive_files.py)**: Main script containing the `GoogleDriveExtractor` class
- **[`config.py`](config.py)**: Configuration file for default settings
- **[`requirements.txt`](requirements.txt)**: Python package dependencies
- **`credentials.json`**: Google Cloud OAuth2 credentials (you create this)
- **`token.json`**: Cached authentication token (auto-generated after first run)

## Troubleshooting

### Common Issues and Solutions

#### 1. "credentials.json file not found"
**Problem**: The script can't find your Google Cloud credentials
**Solution**:
- Ensure `credentials.json` is in the project root directory
- Verify the filename is exactly `credentials.json` (case-sensitive)
- Re-download credentials from Google Cloud Console if needed

#### 2. "Authentication failed"
**Problem**: OAuth flow fails or browser doesn't open
**Solution**:
- Check internet connection
- Ensure your Google Cloud project has the Drive API enabled
- Try manually opening the authentication URL in your browser
- Delete `token.json` and try again

#### 3. "No files found in the specified folder"
**Problem**: Folder appears empty but you know it has files
**Solution**:
- Verify the folder ID is correct
- Ensure you have permission to access the folder
- Check if files are in subfolders (script only scans the specified folder, not subfolders)
- Ensure files aren't in Google Drive's trash

#### 4. "Error creating CSV file"
**Problem**: Permission denied or disk space issues
**Solution**:
- Check write permissions in the current directory
- Ensure sufficient disk space
- Try running with elevated permissions if needed

#### 5. Rate Limiting Issues
**Problem**: API quota exceeded
**Solution**:
- Wait a few minutes and try again
- Check Google Cloud Console for API quotas
- Consider requesting higher quotas if needed

### Debug Mode
For detailed error information, run the script with Python's verbose flag:
```bash
python -v extract_drive_files.py
```

## Security Considerations

### Protecting Your Credentials

#### 1. credentials.json Security
- **Never commit** `credentials.json` to version control
- **Add to .gitignore**:
  ```bash
  echo "credentials.json" >> .gitignore
  echo "token.json" >> .gitignore
  ```

#### 2. Token Security
- **`token.json`** contains cached authentication tokens
- **Regenerate tokens** periodically for security
- **Delete token.json** to force re-authentication

#### 3. Google Cloud Best Practices
- **Use least-privilege permissions** in Google Cloud Console
- **Restrict API keys** to specific IP addresses if possible
- **Monitor API usage** in Google Cloud Console
- **Set up billing alerts** to prevent unexpected charges

### Environment Variables (Advanced)
For production deployments, consider using environment variables:
```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

---

### Support

If you encounter issues not covered in this documentation:
1. Check the [troubleshooting section](#troubleshooting)
2. Search existing [GitHub issues](https://github.com/your-username/google-drive-file-extractor/issues)
3. Create a new issue with detailed information about your problem

### Acknowledgments
- Google Drive API documentation
- Python Google API client library
- Contributors and testers