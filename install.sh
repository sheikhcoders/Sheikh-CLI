#!/bin/bash

# Define the installation directory
INSTALL_DIR="$HOME/.sheikh"

# Detect the user's shell
SHELL_TYPE=$(basename "$SHELL")
CONFIG_FILE="$HOME/.bashrc"
if [ "$SHELL_TYPE" = "zsh" ]; then
    CONFIG_FILE="$HOME/.zshrc"
elif [ "$SHELL_TYPE" = "fish" ]; then
    CONFIG_FILE="$HOME/.config/fish/config.fish"
fi

# Create the installation directory
mkdir -p "$INSTALL_DIR"

# Clone the repository
git clone https://github.com/sheikh-cli/sheikh.git "$INSTALL_DIR"

# Install the project and its dependencies
cd "$INSTALL_DIR"
pip install .

# Add the installation directory to the user's PATH
echo '' >> "$CONFIG_FILE"
echo '# Add Sheikh CLI to the PATH' >> "$CONFIG_FILE"
if [ "$SHELL_TYPE" = "fish" ]; then
    echo 'set -gx PATH "$HOME/.local/bin" $PATH' >> "$CONFIG_FILE"
else
    echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$CONFIG_FILE"
fi

echo "Sheikh has been installed successfully. You can now use the 'sheikh' command."
echo "Please restart your terminal session for the changes to take effect."
