#include <stdio.h>
#include <pthread.h>

#define NUM_THREADS 4
#define ITERATIONS 1000000

// Shared global counter variable
long long counter = 0;

// Mutex for synchronization
pthread_mutex_t counter_mutex;

// 1. Thread function WITHOUT synchronization (Race Condition)
void* increment_unsync(void* arg) {
    for (int i = 0; i < ITERATIONS; i++) {
        // Critical Section (unprotected)
        counter++; 
    }
    return NULL;
}

// 2. Thread function WITH synchronization (Mutex)
void* increment_sync(void* arg) {
    for (int i = 0; i < ITERATIONS; i++) {
        // Lock the mutex before entering the critical section
        pthread_mutex_lock(&counter_mutex);
        
        // Critical Section (protected)
        counter++; 
        
        // Unlock the mutex after leaving the critical section
        pthread_mutex_unlock(&counter_mutex);
    }
    return NULL;
}

int main() {
    pthread_t threads[NUM_THREADS];
    long long expected_value = (long long)NUM_THREADS * ITERATIONS;

    printf("=====================================================\n");
    printf(" Thread Synchronization Demo (Assignment 15)\n");
    printf(" Expected Final Counter Value: %lld\n", expected_value);
    printf("=====================================================\n\n");

    // -----------------------------------------------------------------
    // TEST 1: Unsynchronized Execution (Observing the Race Condition)
    // -----------------------------------------------------------------
    printf("[Test 1] Launching %d unsynchronized threads...\n", NUM_THREADS);
    counter = 0; // Reset global counter

    // Thread creation
    for (int i = 0; i < NUM_THREADS; i++) {
        if (pthread_create(&threads[i], NULL, increment_unsync, NULL) != 0) {
            perror("Failed to create thread");
            return 1;
        }
    }

    // Thread completion
    for (int i = 0; i < NUM_THREADS; i++) {
        pthread_join(threads[i], NULL);
    }

    printf("-> Unsynchronized Final Counter: %lld\n", counter);
    if (counter != expected_value) {
        printf("-> Result: INCORRECT (Race condition successfully observed!)\n\n");
    } else {
        printf("-> Result: CORRECT (Unlikely fluke, run again!)\n\n");
    }

    // -----------------------------------------------------------------
    // TEST 2: Synchronized Execution (Using Mutex)
    // -----------------------------------------------------------------
    printf("[Test 2] Launching %d mutex-protected threads...\n", NUM_THREADS);
    counter = 0; // Reset global counter
    
    // Initialize the mutex
    if (pthread_mutex_init(&counter_mutex, NULL) != 0) {
        perror("Mutex initialization failed");
        return 1;
    }

    // Thread creation
    for (int i = 0; i < NUM_THREADS; i++) {
        if (pthread_create(&threads[i], NULL, increment_sync, NULL) != 0) {
            perror("Failed to create thread");
            return 1;
        }
    }

    // Thread completion
    for (int i = 0; i < NUM_THREADS; i++) {
        pthread_join(threads[i], NULL);
    }

    printf("-> Synchronized Final Counter:   %lld\n", counter);
    if (counter == expected_value) {
        printf("-> Result: CORRECT (Mutex solved the race condition.)\n\n");
    } else {
        printf("-> Result: INCORRECT\n\n");
    }

    // Destroy the mutex to free resources
    pthread_mutex_destroy(&counter_mutex);

    return 0;
}