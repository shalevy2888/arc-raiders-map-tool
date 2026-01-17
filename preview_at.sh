#!/bin/bash

# Function to get current terminal window bounds
get_terminal_bounds() {
    if [ "$TERM_PROGRAM" == "iTerm.app" ]; then
        BOUNDS=$(osascript -e 'tell application "iTerm" to get bounds of front window' 2>/dev/null)
    elif [ "$TERM_PROGRAM" == "Apple_Terminal" ]; then
        BOUNDS=$(osascript -e 'tell application "Terminal" to get bounds of front window' 2>/dev/null)
    fi

    if [ -z "$BOUNDS" ]; then
        echo "Could not detect terminal bounds. Defaulting to 100 100 800 600"
        echo "100 100 800 600"
        return
    fi

    # Parse comma-separated bounds: Left, Top, Right, Bottom
    IFS=',' read -r L T R B <<< "$BOUNDS"
    
    # Calculate Width and Height
    W=$((R - L))
    H=$((B - T))
    
    echo "$L $T $W $H"
}

if [ "$#" -eq 1 ]; then
    # Resolve absolute path
    if [[ "$1" = /* ]]; then
        FILE_PATH="$1"
    else
        FILE_PATH="$(pwd)/$1"
    fi
    
    # Get bounds from terminal
    read X Y WIDTH HEIGHT <<< $(get_terminal_bounds)

elif [ "$#" -eq 5 ]; then
    # Resolve absolute path
    if [[ "$1" = /* ]]; then
        FILE_PATH="$1"
    else
        FILE_PATH="$(pwd)/$1"
    fi
    X=$2
    Y=$3
    WIDTH=$4
    HEIGHT=$5

else
    echo "Usage:"
    echo "  $0 <file>                               (Matches current terminal position)"
    echo "  $0 <file> <x> <y> <width> <height>      (Explicit position and size)"
    exit 1
fi

# Calculate Right and Bottom for bounds {left, top, right, bottom}
RIGHT=$((X + WIDTH))
BOTTOM=$((Y + HEIGHT))

# Use a here-doc for cleaner AppleScript syntax
osascript <<EOF
tell application "Preview"
    open POSIX file "$FILE_PATH"
    delay 0.5
    set bounds of front window to {$X, $Y, $RIGHT, $BOTTOM}
    activate
end tell
EOF
