#include <stdio.h>
#include <stdlib.h>
#include <process.h>
#include <windows.h>
#include <math.h>

#define ITERS 50000000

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

typedef struct {
    const char* filename;
    double result;
} Task;

void worker_routine(void* arg) {
    Task* t = (Task*)arg;
    t->result = stretch_hash(t->filename);
    printf("Procesat dinamic %s -> Rezultat: %f\n", t->filename, t->result);
    _endthread();
}

int main(int argc, char** argv) {
    if (argc < 2) {
        printf("Utilizare: ex2 fisier1.html fisier2.html ...\n");
        return 1;
    }

    int num_files = argc - 1;
    HANDLE* threads = malloc(num_files * sizeof(HANDLE));
    Task* tasks = malloc(num_files * sizeof(Task));

    for (int i = 0; i < num_files; i++) {
        tasks[i].filename = argv[i + 1];
        threads[i] = (HANDLE)_beginthread(worker_routine, 0, &tasks[i]);
    }

    WaitForMultipleObjects(num_files, threads, TRUE, INFINITE);

    free(threads);
    free(tasks);
    return 0;
}