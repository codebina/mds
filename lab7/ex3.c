#include <stdio.h>
#include <process.h>
#include <windows.h>

int counter = 0;

void increment_routine(void* arg) {
    for (int i = 0; i < 100000; i++) {
        counter++;
    }
    _endthread();
}

int main(void) {
    HANDLE t1, t2;
    t1 = (HANDLE)_beginthread(increment_routine, 0, NULL);
    t2 = (HANDLE)_beginthread(increment_routine, 0, NULL);
    
    HANDLE threads[2] = {t1, t2};
    WaitForMultipleObjects(2, threads, TRUE, INFINITE);
    
    printf("Valoare finala counter (Asteptat 200000): %d\n", counter);
    return 0;
}