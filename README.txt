FRACTION SIMPLIFIER — BUILD A WINDOWS .EXE FROM UBUNTU

This package uses GitHub Actions to build a real Windows executable on a
GitHub-hosted Windows runner. No Windows installation is needed on Ubuntu.

STEPS

1. Sign in to https://github.com or create a free account.
2. Create a new repository. Give it a name such as FractionSimplifier.
   Public or private is fine.
3. Upload the contents of this extracted folder to the repository:
   - fraction_simplifier.py
   - .github/workflows/build-windows.yml
   IMPORTANT: preserve the .github/workflows folder structure.
4. Commit the uploaded files to the main branch.
5. Open the repository's Actions tab.
6. Select "Build Windows EXE" on the left.
7. Click "Run workflow" if it has not started automatically after the upload.
8. Wait for the run to finish successfully (green check mark).
9. Open the completed workflow run. Under Artifacts, download
   "FractionSimplifier-Windows".
10. Extract the downloaded artifact ZIP. It contains FractionSimplifier.exe.
11. Send FractionSimplifier.exe to your friend.

Your friend does not need Python installed. Windows may show a SmartScreen
warning because this is an unsigned personal application. They should only
run it if they trust the source and expect the file.

The EXE is built for Windows 10/11 on 64-bit x86 Windows. It is not a Linux
program. The source code remains fraction_simplifier.py.
