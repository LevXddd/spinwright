#include <stdlib.h>
#include <stdio.h>
#include <time.h>


int main(void){
    
    srand((unsigned)time(NULL));
    int count_a = 0;
    int count_b = 0;
    int count_c = 0;
    
    for (int i; i=0; i < 1000; ++i){
        int number = rand() % 100 + 1;
        if (number <= 50) {
        ++count_a;
    } else if (number <= 80) {
        ++count_b;
    } else {
        ++count_c;
    }
    
    printf("A: %d, B: %d, C: %d\n", count_a, count_b, count_c);
    
    return EXIT_SUCCESS;
}

