#include <stdio.h>
#include <stdlib.h>
#include <process.h>  // Biblioteca nativă de thread-uri pe Windows
#include <windows.h>  // Pentru HANDLE și WaitForMultipleObjects
#include <math.h>

#define ITERS 50000000

const char* files[4] = {"a.html", "b.html", "c.html", "d.html"};
double results[4];

double stretch_hash(const char* path) {
    FILE* f = fopen(path, "r");
    if (!f) return 0;
    fclose(f);

    double value = 1.0;
    for (int i = 0; i < ITERS; i++) {
        value = sin(value) + 0.5;
    }
    return value;
}

// Rutina pentru thread-uri pe Windows trebuie să aibă tipul void
void thread_routine(void* arg) {
    int idx = *(int*)arg;
    results[idx] = stretch_hash(files[idx]);
    _endthread();
}

int main(void) {
    HANDLE threads[4];
    int indices[4] = {0, 1, 2, 3};

    for (int i = 0; i < 4; i++) {
        // Creare thread nativ Windows
        threads[i] = (HANDLE)_beginthread(thread_routine, 0, &indices[i]);
    }

    // Așteptăm ca toate cele 4 thread-uri să termine (echivalentul lui pthread_join)
    WaitForMultipleObjects(4, threads, TRUE, INFINITE);

    for (int i = 0; i < 4; i++) {
        printf("Fisier %s procesat in paralel. Rezultat: %f\n", files[i], results[i]);
    }
    return 0;
}