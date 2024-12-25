/**
 * Keep the class name, and the static method so we can score the submission correctly
 */
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Scanner;

public class dayOfProgrammer {
    public String dayOfProgrammer(Integer year) {
       String answerDate = "";
        Calendar ca = Calendar.getInstance();
        if (year < 1918 && year % 100 == 0) {
            answerDate = getAnswerDate(ca, year, 255);
        } else if (year == 1918) {
            answerDate = getAnswerDate(ca, year, 269);
        } else {
            answerDate = getAnswerDate(ca, year, 256);
        }
        return answerDate;
    }
 
    static String getAnswerDate(Calendar ca, int year, int day) {
        ca.set(ca.YEAR, year);
        ca.set(ca.DAY_OF_YEAR, day);
        SimpleDateFormat sdf = new SimpleDateFormat("dd.MM.yyyy");
        return sdf.format(ca.getTime());
 
    }
 
    
}
