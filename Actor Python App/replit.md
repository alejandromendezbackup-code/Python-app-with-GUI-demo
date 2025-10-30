# Actor Management Application

## Overview
This is a graphical desktop application for managing actor data. It allows users to view a list of actors and add new actors through a form interface.

## Technology Stack
- **Language**: Python 3.10
- **GUI Framework**: FreeSimpleGUI (migrated from PySimpleGUI on Oct 30, 2025)
- **Architecture**: Simple GUI application with data management functions

## Project Structure
- `main.py` - Main application entry point, displays the actor list table
- `actor.py` - Actor class definition
- `actorIntakeForm.py` - Form for adding new actors
- `dataFunctions.py` - Data management and validation functions

## Recent Changes (Oct 30, 2025)
1. **Migrated from PySimpleGUI to FreeSimpleGUI**: PySimpleGUI is no longer freely available, so the project now uses FreeSimpleGUI, a drop-in replacement that is free and open-source
2. **Fixed variable naming bug**: Changed `patient` to `actor` in `dataFunctions.try_to_create_actor()` function for consistency

## How to Run
The application runs in a VNC window for graphical display. Simply click the Run button in Replit.

## Features
- View all actors in a table format
- Add new actors with validation:
  - First and last names must be at least 2 characters
  - Date of birth cannot be in the future
  - Height and weight must be positive numbers
- Calendar picker for date selection
