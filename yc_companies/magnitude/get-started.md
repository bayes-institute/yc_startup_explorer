# Get Started - Magnitude

**URL:** https://docs.magnitude.dev/get-started
**Description:** Install Magnitude and start working with a local model

---

### On this page

Install
Run Magnitude
Windows
Terminal
Enable web search

## Get Started

### ​
Install

npm
bun
pnpm
yarn
npm install -g @magnitudedev/cli

### ​
Run Magnitude

From the directory you want Magnitude to work in:

cd your-project
magnitude

On first launch, Magnitude detects and profiles your hardware, recommends local models for your machine, and asks you to choose one. Magnitude then downloads, prepares, and loads the model automatically. Learn about model recommendations →

Once the model is ready, ask Magnitude to inspect files, run commands, analyze data, or complete another task in the current directory. Add skills for specialized work with browsers, spreadsheets, presentations, documents, and PDFs.

### ​
Windows

Magnitude requires WSL on Windows. Native Windows is not currently supported.

Restart your computer, open WSL, and follow the installation steps above.

### ​
Terminal

Magnitude renders best in a modern terminal emulator such as Ghostty or Kitty. The default macOS Terminal has limited color support and may look different.

### ​
Enable web search

Magnitude can use Exa to search the web. Create an Exa API key, then set it before starting Magnitude:

export EXA_API_KEY="your-api-key"
magnitude
