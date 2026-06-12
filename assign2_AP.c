#include <stdio.h>
#include <stdlib.h>


// O(1) - Constant Space
// Only a few integer variables are used, no matter how large n is.
void constantSpace(int n) {
    int sum = 0;
    int i = 0;
    for (i = 0; i < n; i++) {
        sum += i;
    }
    printf("O(1)  - Constant Space: Used fixed variables for n=%d\n", n);
}


// O(n) - Linear Space
// Memory allocation grows directly with n (e.g., an array of size n).
void linearSpace(int n) {
    int *arr = (int *)malloc(n * sizeof(int));
    if (arr == NULL) return;


    for (int i = 0; i < n; i++) {
        arr[i] = i;
    }
   
    printf("O(n)  - Linear Space: Allocated an array of %d integers.\n", n);
    free(arr); // Freeing memory to avoid leaks
}


// O(n^2) - Quadratic Space
// Memory grows by n squared (e.g., a 2D matrix of size n x n).
void quadraticSpace(int n) {
    // Allocating an n x n matrix
    int **matrix = (int **)malloc(n * sizeof(int *));
    for (int i = 0; i < n; i++) {
        matrix[i] = (int *)malloc(n * sizeof(int));
    }


    printf("O(n^2)- Quadratic Space: Allocated a %dx%d matrix (%d elements).\n", n, n, n*n);


    // Freeing the 2D memory
    for (int i = 0; i < n; i++) {
        free(matrix[i]);
    }
    free(matrix);
}


int main() {
    int sizes[] = {10, 100, 1000};
    int numSizes = sizeof(sizes) / sizeof(sizes[0]);


    for (int i = 0; i < numSizes; i++) {
        printf("--- Testing for n = %d ---\n", sizes[i]);
        constantSpace(sizes[i]);
        linearSpace(sizes[i]);
        quadraticSpace(sizes[i]);
        printf("\n");
    }


    return 0;
}

