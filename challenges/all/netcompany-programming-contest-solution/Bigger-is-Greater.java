/**
 * Keep the class name, and the static method so we can score the submission correctly
 */
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class biggerIsGreater {
    public String biggerIsGreater(String w) {
        char[] chars = w.toCharArray();
        int i = chars.length - 1;
        while (i > 0 && chars[i - 1] >= chars[i]) {
            i--;
        }
        if (i <= 0) {
            return "no answer";
        }
        int j = chars.length - 1;
        while (chars[j] <= chars[i - 1]) {
            j--;
        }
        char temp = chars[i - 1];
        chars[i - 1] = chars[j];
        chars[j] = temp;
        j = chars.length - 1;
        while (i < j) {
            temp = chars[i];
            chars[i] = chars[j];
            chars[j] = temp;
            i++;
            j--;
        }
        return new String(chars);
    }
}
