/******************************************************************************
 *  Name:       Your Name
 *  NetID:      Your NetID
 *  Precept:    Your Precept
 *
 *  Description:
 *  A client program that uses an LFSR to encrypt or decrypt a given image file.
 *
 *  Command-line arguments:
 *      1) name of an image file (e.g. pipe.png)
 *      2) a binary password (e.g. 01101000010100010000)
 *      3) an integer tap (e.g. 17)
 *
 *  The program reads the picture from the file, constructs an LFSR using
 *  the given seed and tap, transforms the picture by xoring each color
 *  component with newly generated 8-bit values, displays the resulting
 *  picture, and prints some diagnostic info to standard output.
 *
 *  Running the same command on the transformed picture recovers the original!
 ******************************************************************************/

import java.awt.Color;     // from standard Java
// import edu.princeton.cs.introcs.Picture; 
// If you have stdlib.jar, you can use "import edu.princeton.cs.introcs.Picture;"
// or simply "import Picture;" if your environment is set up accordingly.
// Adjust as necessary based on your environment.

public class PhotoMagic {

    // -------------------------------------------------------------------------
    // Returns a transformed copy of the specified picture, using the specified lfsr.
    // For each pixel (col, row), in column-major order:
    //   1) extract (r, g, b) from the pixel
    //   2) generate 8 new bits from lfsr, xor them with r
    //   3) generate 8 new bits from lfsr, xor them with g
    //   4) generate 8 new bits from lfsr, xor them with b
    //   5) set the pixel in the new picture
    // Return the new picture.
    // -------------------------------------------------------------------------
    public static Picture transform(Picture picture, LFSR lfsr) {
        int width  = picture.width();
        int height = picture.height();

        // Create a new Picture object for the transformed image
        Picture newPic = new Picture(width, height);

        // Column-major order: (col=0..width-1, row=0..height-1)
        for (int col = 0; col < width; col++) {
            for (int row = 0; row < height; row++) {
                Color color = picture.get(col, row);

                int r = color.getRed();
                int g = color.getGreen();
                int b = color.getBlue();

                // XOR each component with 8 fresh bits from the LFSR
                int rXor = r ^ lfsr.generate(8); 
                int gXor = g ^ lfsr.generate(8);
                int bXor = b ^ lfsr.generate(8);

                // form a new color and set it in the newPic
                Color newColor = new Color(rXor, gXor, bXor);
                newPic.set(col, row, newColor);
            }
        }
        return newPic;
    }

    // -------------------------------------------------------------------------
    // Main method:
    //   1) Reads command-line args: filename, seed, tap
    //   2) Constructs the LFSR
    //   3) Reads the Picture from filename
    //   4) Transforms the picture
    //   5) Displays the new picture
    //   6) Prints info to standard output
    // -------------------------------------------------------------------------
    public static void main(String[] args) {
        // Example usage:
        //   java PhotoMagic pipe.png 01101000010100010000 17

        if (args.length != 3) {
            System.out.println("Usage: java PhotoMagic <image-file> <seed> <tap>");
            return;
        }

        String filename = args[0];
        String seed     = args[1];
        int tap         = Integer.parseInt(args[2]);

        System.out.println("Image file: " + filename);
        System.out.println("Seed:       " + seed);
        System.out.println("Tap:        " + tap);

        // Read the picture
        Picture picture = new Picture(filename);

        // Create the LFSR
        LFSR lfsr = new LFSR(seed, tap);

        // Transform the picture
        Picture transformed = transform(picture, lfsr);

        // Display the transformed picture
        transformed.show();

        // Optionally, you could save it:
        // transformed.save("X" + filename);

        // Print a confirmation
        System.out.println("Transformation complete. Displaying result...");
        System.out.println("Re-run PhotoMagic with the same seed and tap on "
                           + "the output image to recover the original.");
    }
}

