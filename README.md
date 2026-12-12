# Eye Saver
## Project Context
A application for those who like the light mode during the day and the night mode in the night. If so, that is perfect for you!

## Stacks
The project is done with python using the libs:
- **winreg** for managing the registry for changing the theme mode to light or dark;
- **pystray** for managing the application on the windows tray;
- **pillow** for loading images;
- **pyinstaller** for generating executable program.

## See how it works

https://github.com/user-attachments/assets/85d7a880-b156-43d0-9b2b-86105861a906


## Instructions for testing & building it
### Testing
```bash
git clone https://github.com/pireslopesvinicius/eye-saver.git
cd [directory_name]
uv sync
cd src/
uv run -m src.main
```

### Build
```bash
git clone https://github.com/pireslopesvinicius/eye-saver.git
cd [directory_name]
uv sync
pyinstaller eye_saver.spec
```
Done! Now in the dist/Eye Saver is the **executable program**.
Click to execute it (.exe if windows)
