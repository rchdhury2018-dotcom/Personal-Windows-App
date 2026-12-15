# File Protector

A small Windows desktop app built with Python and Tkinter that lets you lock and unlock files behind a login screen. It uses the built-in Windows `icacls` command to deny or restore access to a file for specific user accounts.

## Features

- **Login screen** with username and password fields (press Enter or click Submit)
- **Three attempts** before the app closes, with a counter showing how many tries are left
- **Lock a File:** pick any file and deny the configured Windows accounts full access to it
- **Unlock a File:** pick a locked file and grant those accounts full access again

## How It Works

1. The login window checks the entered credentials.
2. On success, a second window opens with **Unlock a File** and **Lock a File** buttons.
3. Choosing a button opens a file picker. The app then runs `icacls` on the selected file:
   - Lock: `icacls "<file>" /deny "<account>":F`
   - Unlock: `icacls "<file>" /grant "<account>":F`

The accounts that are affected are listed in the `for i in [...]` loops inside `file_lock()` and `file_open()`.

## Requirements

- Windows (relies on `icacls`)
- Python 3.8 or newer
- Tkinter (included with the standard Python installer)
- [Pillow](https://pypi.org/project/pillow/)

```
pip install pillow
```

## Setup

1. Save the script as `file_protector.py`.
2. Update the hardcoded values to match your machine:
   - **Icon path:** `Image.open('C:\Machine Learning\Cyber\wolf.png')` should point to an image on your computer.
   - **Accounts:** the list of Windows usernames in `file_lock()` and `file_open()`.
   - **Credentials:** the username and password checked in `submit()`.
3. Run the app:

```
python file_protector.py
```

You may need to run it from an elevated (Administrator) terminal to change permissions on some files.

## Usage

1. Launch the app and log in.
2. Click **Lock a File** and choose the file you want to protect. Access is denied for the listed accounts.
3. To get access back, log in again, click **Unlock a File**, and choose the same file.

## Notes and Limitations

- **This is a learning project, not real security.** Anyone with administrator rights can reverse the permission changes, and the credentials are stored in plain text in the source code. Do not use it to protect sensitive data.
- Locked files cannot be opened by the listed accounts until they are unlocked with this app (or with `icacls` manually). Test on a copy of a file first.
- The file picker starts in `C:\`.
- The app only works on Windows.

## Possible Improvements

- Store credentials as a salted hash in a separate config file instead of in the code
- Read the account names from a config file or use the current user automatically
- Show a confirmation message after a file is locked or unlocked
- Use a relative path for the icon image

## Tech Stack

Python, Tkinter, Pillow, `subprocess`, Windows `icacls`

