#!/usr/bin/env python3
"""
Google Drive API Script to extract files from a specific folder.

This script connects to the Google Drive API to extract all files from a specified
folder ID. It is general-purpose and can be used for any folder.

Requirements:
    pip install -r requirements.txt

Usage:
    python extract_drive_files.py [options]

Options:
    --folder_id FOLDER_ID   The Google Drive folder ID to scan.
                            (Default: loaded from config.py)
    --output_file FILENAME  The name for the output CSV file.
                            (Default: loaded from config.py)

The script will create a CSV file with the columns:
filename, link
"""

import os
import csv
import sys
import time
import argparse
from typing import List, Dict, Any

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

import config

# If modifying these SCOPES, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']


class GoogleDriveExtractor:
    """Handles Google Drive API authentication and file extraction."""

    def __init__(self):
        self.service = None

    def authenticate(self) -> bool:
        """
        Authenticate with Google Drive API using OAuth2.

        Returns:
            bool: True if authentication successful, False otherwise
        """
        creds = None

        # Check if token.json exists
        if os.path.exists('token.json'):
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)

        # If there are no (valid) credentials available, let the user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                try:
                    creds.refresh(Request())
                except Exception as e:
                    print(f"Error refreshing token: {e}")
                    return False
            else:
                # Check for credentials.json
                if not os.path.exists('credentials.json'):
                    print("Error: credentials.json file not found.")
                    print("Please download your OAuth2 credentials from Google Cloud Console")
                    print("and save as 'credentials.json' in the current directory.")
                    return False

                flow = InstalledAppFlow.from_client_secrets_file(
                    'credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)

            # Save the credentials for the next run
            with open('token.json', 'w') as token:
                token.write(creds.to_json())

        try:
            self.service = build('drive', 'v3', credentials=creds)
            return True
        except Exception as e:
            print(f"Error building service: {e}")
            return False

    def get_files_in_folder(self, folder_id: str) -> List[Dict[str, Any]]:
        """
        Get all files in a specific Google Drive folder.

        Args:
            folder_id: The Google Drive folder ID

        Returns:
            List of file dictionaries
        """
        if not self.service:
            raise ValueError("Service not initialized. Call authenticate() first.")

        files = []
        page_token = None

        try:
            while True:
                # Build query to get files in the specific folder
                query = f"'{folder_id}' in parents and trashed=false"

                results = self.service.files().list(
                    q=query,
                    pageSize=100,
                    fields="nextPageToken, files(id, name, webViewLink, webContentLink)",
                    pageToken=page_token
                ).execute()

                items = results.get('files', [])
                files.extend(items)

                page_token = results.get('nextPageToken')
                if not page_token:
                    break

                # Add small delay to respect rate limits
                time.sleep(0.1)

        except HttpError as error:
            print(f"An error occurred: {error}")
            return []

        return files

    def create_csv(self, files: List[Dict[str, Any]], output_file: str) -> bool:
        """
        Create CSV file with file information.

        Args:
            files: List of file dictionaries
            output_file: Path to output CSV file

        Returns:
            bool: True if successful, False otherwise
        """
        if not files:
            print("No files found to write to CSV")
            return False

        try:
            with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['filename', 'link']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

                writer.writeheader()

                for file in files:
                    filename = file.get('name', '')
                    link = file.get('webViewLink', '') or file.get('webContentLink', '')

                    writer.writerow({
                        'filename': filename,
                        'link': link
                    })

            print(f"Successfully created {output_file} with {len(files)} entries")
            return True

        except Exception as e:
            print(f"Error creating CSV file: {e}")
            return False


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description="Extract file names and links from a Google Drive folder.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        '--folder_id',
        default=config.DEFAULT_FOLDER_ID,
        help="The Google Drive folder ID to scan."
    )
    parser.add_argument(
        '--output_file',
        default=config.DEFAULT_OUTPUT_FILENAME,
        help="The name for the output CSV file."
    )
    args = parser.parse_args()

    print("Google Drive File Extractor")
    print("=" * 40)

    extractor = GoogleDriveExtractor()

    # Authenticate
    print("Authenticating with Google Drive API...")
    if not extractor.authenticate():
        print("Authentication failed. Exiting.")
        sys.exit(1)
    print("Authentication successful!")

    # Get files from folder
    print(f"Fetching files from folder ID: {args.folder_id}")
    files = extractor.get_files_in_folder(args.folder_id)

    if not files:
        print("No files found in the specified folder.")
        sys.exit(0)

    print(f"Found {len(files)} files in the folder")

    # Create CSV
    print(f"Creating CSV file: {args.output_file}")
    if extractor.create_csv(files, args.output_file):
        print("Extraction completed successfully!")
    else:
        print("Failed to create CSV file.")
        sys.exit(1)


if __name__ == "__main__":
    main()