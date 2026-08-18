# Quickstart - Embedder

**URL:** https://docs.embedder.com/

---

## Quickstart

### ​
Before you begin

A terminal application (see recommendations below)
A firmware project to work with (or start a new one)

#### ​
Recommended terminals

macOS / Linux
Windows
Ghostty for the best experience on macOS and Linux.
macOS (Homebrew):
brew install --cask ghostty

Linux:
# See https://ghostty.org/docs/install for distribution-specific instructions

### ​
Step 1: Install and Launch Embedder

To install Embedder, use one of the following methods:

macOS / Linux
Windows
Enterprise customers have a custom install script. Contact your organization’s point of contact or reach out to founders@embedder.com for your installation instructions. After you install, you can proceed from step 2. Do not use the installation script below!
curl -fsSL https://embedder.com/install | bash

Native installations automatically update in the background to keep you on the latest version.

To launch embedder, run embedder in your projects directory:

cd your-project
embedder

### ​
Step 2: Log in to your account

Embedder requires an account to use. When you start an interactive session with the embedder command, you’ll need to log in:

embedder
# You'll be prompted to log in on first use

Follow the prompts to log in with your account. If the web app doesn’t automatically open, click the link on your screen.

Once logged in, your credentials are stored and you won’t need to log in again. To switch accounts later, use the /logout command.

### ​
Step 3: Start your first session

Open your terminal in any project directory and start Embedder:

cd /path/to/your/project
embedder

You’ll see the Embedder project selection screen.

#### ​
Creating a project

Project selection interface

#### ​
Select your platform

After booting up, Embedder prompts you to select your hardware platform. Use the search box to filter platforms, then use the arrow keys to navigate and press Enter to select.

Platform selection interface showing Nordic Semiconductor options

Select the platform that matches your hardware. Embedder uses the official documentation for your platform to ground its code generation and answers.

To add custom platforms, see common workflows.

The /console command lets you upload additional documentation to existing platforms and peripherals in your project.

#### ​
Select your peripherals

After selecting your platform, Embedder prompts you to configure your peripherals — the external components your project uses. See Add a Peripheral for the full walkthrough, including how to upload a custom peripheral with its datasheet.

You can change your peripheral configuration later using the /peripheral command.

### ​
Step 4: Ask your first question

Once your platform and peripherals are configured, you can ask hardware-specific questions in natural language. Embedder references the relevant datasheets, reference manuals, and errata automatically. If a device is connected, it also reads serial output in real time.

Try asking about your hardware:

tell me about the nrf9151 gps capabilities

Embedder responding to a query about nRF9151 GPS capabilities with live serial output

Embedder presents relevant documentation, including hardware requirements, pin configurations, and timing specifications. The serial monitor displays real-time output from your connected device.

You can also ask about your codebase:

### ​
Step 5: Make your first code change

Now let’s have Embedder generate some firmware.

add a function to toggle the LED on GPIO pin 13

Find the appropriate file
Read the relevant register definitions from the datasheet
Show you the proposed changes with citations
Ask for your approval
Make the change

Embedder always asks for permission before modifying files unless told otherwise.

### ​
Step 6: Use Git with Embedder

Embedder makes Git operations conversational:

what files have I changed?

commit my changes with a descriptive message

You can also prompt for more complex Git operations:

create a new branch called feature/uart-driver

show me the last 5 commits

### ​
Step 7: Fix a bug or add a feature

Describe the issue you’re seeing and Embedder will help you debug it:

my SPI peripheral isn't responding - help me debug

I'm getting a hard fault when I call HAL_UART_Transmit - why?

Check your code against the datasheet
Look for common configuration mistakes
Cross-reference known errata for your MCU
Suggest and test fixes

### ​
Step 8: Test out other common workflows

There are a number of ways to work with Embedder:

write an I2C driver for the BME280 temperature sensor

Configure a peripheral

set up PWM on Timer 2 with a 1kHz frequency

Generate initialization code

### ​
Pro tips for beginners

Be specific with your requests

Use step-by-step instructions

Let Embedder explore first

See best practices for more tips.

### ​
What’s next?

Continue with Best Practices for tips on getting the best results, or Common Workflows for practical examples.

### ​
Getting help

In Embedder: Type /help or ask “how do I…”
Documentation: Browse our guides for detailed information
Community: Join our Discord community for tips and support

### On this page

Before you begin
Recommended terminals
Step 1: Install and Launch Embedder
Step 2: Log in to your account
Step 3: Start your first session
Creating a project
Select your platform
Select your peripherals
Step 4: Ask your first question
Step 5: Make your first code change
Step 6: Use Git with Embedder
Step 7: Fix a bug or add a feature
Step 8: Test out other common workflows
Pro tips for beginners
What’s next?
Getting help

---
## Images

![SELECT PROJECT dialog with search box showing create new project button and previous projects list](images/02_select-project.png)
![SELECT PLATFORM dialog with search box showing nRF9xxx platforms from Nordic Semiconductor](images/03_select-platform.png)
![Embedder interface showing a prompt about nRF9151 GPS capabilities, document search results with hardware requirements table, and serial monitor displaying satellite information](images/04_example-prompt.png)
