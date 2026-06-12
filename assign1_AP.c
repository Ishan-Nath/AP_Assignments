#include <stdio.h>
#include <time.h>


// O(1) - Constant Time: Accesses a single element regardless of size
void constantTime(int n) {
    int temp = n * n;
}


// O(n) - Linear Time: A single loop that runs n times
void linearTime(int n) {
    long sum = 0;
    for (int i = 0; i < n; i++) {
        sum += i;
    }
}


// O(n^2) - Quadratic Time: Nested loops running n*n times
void quadraticTime(int n) {
    long sum = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            sum += i + j;
        }
    }
}


void measureTime(void (*func)(int), int n, char* label) {
    clock_t start, end;
    double cpu_time_used;


    start = clock();
    func(n);
    end = clock();


    cpu_time_used = ((double) (end - start)) / CLOCKS_PER_SEC;
    printf("%-15s | n = %-10d | Time: %f seconds\n", label, n, cpu_time_used);
}


int main() {
    int sizes[] = {1000, 10000, 30000}; // Adjust sizes based on your CPU speed
    int numSizes = sizeof(sizes) / sizeof(sizes[0]);


    printf("%-15s | %-15s | %-15s\n", "Complexity", "Input Size", "Execution Time");
    printf("------------------------------------------------------------\n");


    for (int i = 0; i < numSizes; i++) {
        measureTime(constantTime, sizes[i], "O(1) Constant");
        measureTime(linearTime, sizes[i], "O(n) Linear");
        measureTime(quadraticTime, sizes[i], "O(n^2) Quadratic");
        printf("------------------------------------------------------------\n");
    }


    return 0;
}
