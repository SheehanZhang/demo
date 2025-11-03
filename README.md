# Demo



## For Users

### Prerequisites

  * Archicad 29
  * Anaconda
  * Node.js

### Installation & Setup

1.  **Create and activate a new Anaconda environment:**

    ```bash
    conda create --name myenv python=3.9
    conda activate myenv
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Load Add-Ons in Archicad:**

      * Open Archicad.
      * Go to the Add-On Manager.
      * Load the .apx files in addon
      * note: if you activate archicad 29 commercial or educational version, please refer to `addon/mdid`, if you run in demo mode, please refer to `addon/no_mdid`
          * `AddOnCommandTest.apx`
          * `Browser_Control.apx`
    

4.  **Create a new project** in Archicad.

5.  **Start the local server:**

      * Make sure your `myenv` environment is still active.
      * Run the script to launch the backend and frontend:

    <!-- end list -->

    ```bash
    python run.py
    ```

### Usage

1.  In Archicad's top menu bar, navigate to `Test > Browser Control > Selection Handler Palette`.

2.  In the palette that appears, click the `demo` link.

3.  You can now test two main features:

      * **FastAPI Module:** Tests the connection between the frontend and backend.

          * Enter any text in the input field.
          * The server will return your input along with a timestamp.

      * **Archicad Module:** Tests the `Create Wall` add-on functionality.

          * Enter the four coordinates for a new wall.
          * The server will return a success message and the parameters of the created wall (`uid`, `name`, `height`).
          * The current opened archicad project will create a wall.

-----

## For Developers

### Prerequisites

  * CMake
  * Visual Studio 17 2022 (This specific version is required).

### Building the Add-Ons

1.  **Navigate to the source directory:**

    ```bash
    cd src/AddOnCommandTest
    # OR
    cd src/Browser_Control
    ```

2.  **Generate the Visual Studio project with CMake.**

    > **Note:** Run one of the following commands. The correct one depends on the DevKit path configuration in the `CMakeLists.txt` file. Replace `E:/path/to/API...` with the actual path to your Archicad API Development Kit.
    Please download the kit [here](https://github.com/GRAPHISOFT/archicad-api-devkit/releases/download/29.3100/API.Development.Kit.WIN.29.3100.zip).

    ```bash
    # Option 1
    cmake -B Build -G "Visual Studio 17 2022" -A x64 -T v143 -DAC_API_DEVKIT_DIR="E:/path/to/API.Development.Kit.WIN.29.3000" -DAC_VERSION=29

    # Option 2
    cmake -B Build -G "Visual Studio 17 2022" -A x64 -T v143 -DAC_API_DEVKIT_DIR="E:/path/to/API.Development.Kit.WIN.29.3000/Support" -DAC_VERSION=29
    ```

3.  **Develop and compile:**

      * After the command succeeds, open the `.sln` file inside the `Build` directory with Visual Studio.
      * Make your code changes.
      * Build the solution (e.g., `Build > Build Solution`).
      * The compiled add-on (`.apx` file) will be located in the `Build/Debug/` directory. This is the file to be loaded into Archicad.

### Troubleshooting

1.  **Warnings treated as errors:** If the build fails due to warnings being treated as errors, follow these steps in Visual Studio:

      * Go to `Project > AddOn Properties`.
      * Navigate to `C/C++ > General`.
      * Set **Treat Warnings As Errors** to **No (/WX-)**.

2.  **Developer ID:** If you do not have an official Archicad developer ID, do not register for an educational license. The provided add-ons can be fully tested using the **demo mode**.

## Archicad AddOn Project Structure



### C++ Add-On Framework

The core logic of the Archicad Add-On is defined by the following files and functions:

  * `Main.cpp`: The main entry point for the Add-On.

      * `MenuCommandHandler()`: Called to execute commands initiated by the user from a menu.
      * `CheckEnvironment()`: Defines dependencies and performs environment checks.
      * `RegisterInterface()`: Defines the Add-On's interfaces.
      * `Initialize()`: Called once after the Add-On is loaded into memory.
      * `FreeData()`: Called just before the Add-On is unloaded, used for cleanup.

  * `AddOnCommand.cpp`: Implements the logic for a specific command callable via an C++ API.

      * `GetNamespace()` & `GetName()`: Expose the command's namespace and name to external APIs (e.g., Python).
      * `GetSchemaDefinitions()`: Returns the command's parameter definitions in JSON schema format.
      * `GetInputParametersSchema()`: Returns the required input parameters in JSON schema format.
      * `GetResponseSchema()`: Returns the structure of the response data in JSON schema format.
      * `Execute()`: Contains the core logic that the command executes.

  * `AddOnCommand.hpp`: The header file for the command.

      * The primary class inherits from `API_AddOnCommand` and must override its virtual methods.

  * `AddOnCommand.grc`: The resource file for defining UI elements like strings and dialogs.

  * `CMakeLists.txt`: The build script used by CMake to generate the project build files.

### Project Structure

```
.
├── fastapi/              # FastAPI backend source code
├── ui/                   # Vue.js frontend source code
├── src/                  # Source code for the Archicad Add-ons
│   ├── AddOnCommandTest/   # Source for the "Create Wall" command
│   └── Browser_Control/    # Source for the web browser control add-on
├── test/                 # Python test scripts for the Archicad API
├── addon                  #.apx addon files
├── run.py                # Main script to launch the web application
├── requirements.txt      # Python dependencies for the virtual environment
└── README.md
```
