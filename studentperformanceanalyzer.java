import java.util.*;
import java.util.stream.*;

class Student {

    private final int id;
    private final String name;
    private final List<String> courses;
    private final Map<String, Integer> scores;

    public Student(int id, String name,
                   List<String> courses,
                   Map<String, Integer> scores) {
        this.id = id;
        this.name = name;
        this.courses = new ArrayList<>(courses);
        this.scores = new HashMap<>(scores);
    }

    public int getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public List<String> getCourses() {
        return Collections.unmodifiableList(courses);
    }

    public Map<String, Integer> getScores() {
        return Collections.unmodifiableMap(scores);
    }

    public double averageScore() {
        if (courses.isEmpty()) {
            return 0.0;
        }

        return courses.stream()
                .mapToInt(course -> scores.getOrDefault(course, 0))
                .average()
                .orElse(0.0);
    }

    @Override
    public String toString() {
        return String.format(
                "Student{id=%d, name='%s', avg=%.2f, scores=%s}",
                id, name, averageScore(), scores
        );
    }
}

class StudentAnalyzer {

    // Top N students by average score
    public List<Student> getTopNStudents(List<Student> students, int n) {
        return students.stream()
                .sorted(
                        Comparator.comparingDouble(Student::averageScore)
                                .reversed()
                )
                .limit(n)
                .collect(Collectors.toCollection(ArrayList::new));
    }

    // Average score per course
    public Map<String, Double> getAverageScorePerCourse(List<Student> students) {

        return students.stream()
                .flatMap(student ->
                        student.getCourses().stream()
                                .map(course ->
                                        Map.entry(
                                                course,
                                                student.getScores()
                                                        .getOrDefault(course, 0)
                                        )
                                )
                )
                .collect(
                        Collectors.groupingBy(
                                Map.Entry::getKey,
                                HashMap::new,
                                Collectors.averagingInt(Map.Entry::getValue)
                        )
                );
    }

    // All unique courses
    public Set<String> getAllUniqueCourses(List<Student> students) {

        return students.stream()
                .flatMap(student -> student.getCourses().stream())
                .collect(Collectors.toCollection(HashSet::new));
    }
}

public class StudentPerformanceAnalyzer {

    public static void main(String[] args) {

        List<Student> students = new ArrayList<>(List.of(

                new Student(
                        1001,
                        "Aarav Mehta",
                        List.of("DSA", "OS", "DBMS"),
                        Map.of(
                                "DSA", 92,
                                "OS", 85,
                                "DBMS", 78
                        )
                ),

                new Student(
                        1002,
                        "Priya Sharma",
                        List.of("DSA", "CN", "DBMS"),
                        Map.of(
                                "DSA", 88,
                                "CN", 91,
                                "DBMS", 84
                        )
                ),

                new Student(
                        1003,
                        "Rohan Das",
                        List.of("OS", "CN", "SE"),
                        Map.of(
                                "OS", 74,
                                "CN", 68,
                                "SE", 80
                        )
                ),

                new Student(
                        1004,
                        "Sneha Iyer",
                        List.of("DSA", "OS", "CN", "SE"),
                        Map.of(
                                "DSA", 95,
                                "OS", 90,
                                "CN", 87,
                                "SE", 93
                        )
                ),

                new Student(
                        1005,
                        "Kabir Nair",
                        List.of("DBMS", "SE"),
                        Map.of(
                                "DBMS", 60,
                                "SE", 55
                        )
                ),

                new Student(
                        1006,
                        "Ananya Roy",
                        List.of("DSA", "DBMS", "SE"),
                        Map.of(
                                "DSA", 77,
                                "DBMS", 82
                                // SE score missing intentionally
                        )
                )
        ));

        StudentAnalyzer analyzer = new StudentAnalyzer();

        System.out.println("===========================================");
        System.out.println(" TOP 3 STUDENTS (Average Score Descending)");
        System.out.println("===========================================");

        analyzer.getTopNStudents(students, 3)
                .forEach(student ->
                        System.out.printf(
                                "ID: %d | %-15s | Average = %.2f%n",
                                student.getId(),
                                student.getName(),
                                student.averageScore()
                        )
                );

        System.out.println("\n===========================================");
        System.out.println("AVERAGE SCORE PER COURSE");
        System.out.println("===========================================");

        analyzer.getAverageScorePerCourse(students)
                .entrySet()
                .stream()
                .sorted(Map.Entry.<String, Double>comparingByValue().reversed())
                .forEach(entry ->
                        System.out.printf(
                                "%-6s : %.2f%n",
                                entry.getKey(),
                                entry.getValue()
                        )
                );

        System.out.println("\n===========================================");
        System.out.println("ALL UNIQUE COURSES");
        System.out.println("===========================================");

        System.out.println(
                analyzer.getAllUniqueCourses(students)
        );

        System.out.println("\nComplexity Analysis:");
        System.out.println("1. Computing course averages: O(S × C)");
        System.out.println("   S = number of students");
        System.out.println("   C = average number of courses per student");

        System.out.println("\n2. Sorting top N students: O(S log S)");
    }
}