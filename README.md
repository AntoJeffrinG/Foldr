# FOLDR 📁

### Smart File Organization Tool for Windows

FOLDR is a lightweight command-line utility that automatically organizes files into categorized folders based on their file extensions.

**One command. A cleaner computer.**

## Getting Started

New to FOLDR? Follow our step-by-step installation and usage guide:

**[Read the FOLDR Getting Started Guide](Getting-Started.md)**

## ✨ Features

- **Automatic organization:** Sort files into categories such as Images, Documents, Videos, Music, Spreadsheets, and Archives.
- **Dry Run:** Preview file movements without modifying anything.
- **Undo:** Restore files from the most recent organization operation.
- **History:** View previous organization operations.
- **Duplicate protection:** Avoid overwriting existing files.
- **Lightweight:** Built with Python's standard library.
- **Offline:** No internet connection or AI API required.

## 📂 Supported Categories

| Category | Supported extensions |
|---|---|
| Images | jpg, jpeg, png, gif, webp, svg |
| Documents | pdf, docx, doc, txt, pptx, ppt |
| Videos | mp4, mkv, mov, avi |
| Music | mp3, wav, flac |
| Spreadsheets | xlsx, xls, csv |
| Archives | zip, rar, 7z |
| Others | All other file types |

## 🚀 Getting Started

### Requirements

- Windows 10 or Windows 11
- Python 3 installed
- Git (for development)

### Run from source

Clone the repository:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/foldr.git
```

Navigate into the project:

```bash
cd foldr
```

Run FOLDR:

```powershell
.\foldr.bat --help
```

## 💻 Commands

### Organize files

```powershell
.\foldr.bat organize "C:\Users\YourName\Downloads"
```

FOLDR previews the planned organization and asks for confirmation before moving files.

### Preview without moving files

```powershell
.\foldr.bat organize "C:\Users\YourName\Downloads" --dry-run
```

### Undo the last organization

```powershell
.\foldr.bat undo
```

### View organization history

```powershell
.\foldr.bat history
```

### Display version

```powershell
.\foldr.bat --version
```

## 🔒 Privacy and Safety

- FOLDR works locally on your computer.
- Files are not uploaded to external servers.
- Dry Run allows you to inspect planned changes.
- Existing destination files are not overwritten.
- Undo checks for conflicts before restoring files.
- Organization history is stored locally in your Windows user profile.

Always keep backups of important files.

## 🛠️ Built With

- Python
- Python Standard Library
- Windows Command Prompt and PowerShell

## 🗺️ Roadmap

- [x] Basic file categorization
- [x] Automatic folder creation
- [x] File movement
- [x] Dry Run mode
- [x] Undo functionality
- [x] Organization history
- [ ] Improved recovery and error handling
- [ ] Standalone Windows executable
- [ ] Windows installer
- [ ] Custom file categories

## 🤝 Contributing

Contributions, bug reports, and feature suggestions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.

## 📄 License

FOLDR is intended to be released under the MIT License. See `LICENSE` for details.

---

**FOLDR — Keep your files in order.**