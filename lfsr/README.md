# README: Running PhotoMagic with LFSR in Java

## Overview
This guide provides instructions for compiling and running the **PhotoMagic** program, which applies a linear feedback shift register (LFSR) transformation to images. The program is implemented in Java and requires `stdlib.jar` for execution.

## Prerequisites
- **Java Development Kit (JDK)** installed on your system
- `stdlib.jar` library available in the working directory
- Image file (e.g., `pipe.png`) to be transformed

## Compilation
To compile the Java source files, navigate to the project directory (`lfsr`) and execute:
```sh
javac -cp .:stdlib.jar LFSR.java PhotoMagic.java
```
This command compiles both `LFSR.java` and `PhotoMagic.java`, generating `.class` files in the same directory.

## Running the Program
To run the **PhotoMagic** program and apply the transformation, use the following command:
```sh
java -cp .:stdlib.jar PhotoMagic <image_file> <seed> <tap>
```
### Example:
```sh
java -cp .:stdlib.jar PhotoMagic pipe.png 01101000010100010000 17
```
#### Explanation:
- **`pipe.png`**: Input image file
- **`01101000010100010000`**: Seed (initial state for LFSR)
- **`17`**: Tap position for feedback

### Expected Output:
```
Image file: pipe.png
Seed:       01101000010100010000
Tap:        17
Transformation complete. Displaying result...
```

## Reversing the Transformation
To recover the original image, run the program again using the transformed image as input, with the **same** seed and tap value:
```sh
java -cp .:stdlib.jar PhotoMagic <transformed_image> 01101000010100010000 17
```

## Common Issues
### `java-introcs: command not found`
This error occurs because `java-introcs` is not installed or not available in the system's PATH. Use `java -cp .:stdlib.jar PhotoMagic` instead.

### `NoClassDefFoundError`
Ensure that `stdlib.jar` is present in the working directory and referenced correctly in the classpath (`-cp .:stdlib.jar`).

### `FileNotFoundException`
- Verify that the image file exists in the working directory.
- Use `ls` to check available image files.

## Directory Structure
```
selected-topics/
└── codes/
    └── lfsr/
        ├── LFSR.java
        ├── LFSR.class
        ├── PhotoMagic.java
        ├── PhotoMagic.class
        ├── stdlib.jar
        ├── pipe.png
        ├── transformed_image.png
        ├── readme.txt (this file)
```

## Notes
- Ensure all necessary files (`LFSR.java`, `PhotoMagic.java`, `stdlib.jar`, and the image file) are in the same directory.
- Running the program with the same seed and tap on an already transformed image will restore the original image.

For further debugging, use:
```sh
java -cp .:stdlib.jar PhotoMagic pipe.png 01101000010100010000 17 -debug
```


