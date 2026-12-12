import file.XMLCodec;
import grammar.Grammar;
import grammar.parse.BruteParser;
import grammar.parse.ParseNode;
import java.io.File;
import java.util.HashMap;

/** Dùng trực tiếp bộ phân tích của JFLAP.jar, không cài lại thuật toán nhận diện. */
public class VerifyT21Jflap {
    public static void main(String[] args) throws Exception {
        if (args.length < 2) throw new IllegalArgumentException("Usage: VerifyT21Jflap grammar.jff word...");
        Grammar grammar = (Grammar) new XMLCodec().decode(new File(args[0]), new HashMap<>());
        System.out.println("Engine: JFLAP BruteParser (headless); java=" + System.getProperty("java.version"));
        System.out.println("Grammar: " + new File(args[0]).getName() + "; start=" + grammar.getStartVariable());
        for (int i = 1; i < args.length; i++) {
            String word = args[i].equals("EPSILON") ? "" : args[i];
            BruteParser parser = BruteParser.get(grammar, word);
            parser.start();
            long deadline = System.nanoTime() + 10_000_000_000L;
            while (!parser.isFinished() && System.nanoTime() < deadline) Thread.sleep(5);
            if (!parser.isFinished()) {
                parser.pause();
                throw new IllegalStateException("JFLAP timeout: " + args[i]);
            }
            ParseNode answer = parser.getAnswer();
            System.out.println("word=" + args[i] + "; accepted=" + (answer != null)
                + "; nodes=" + parser.getTotalNodeCount());
            if (answer != null) System.out.println("yield=" + answer.getDerivation());
        }
    }
}
