#include <stdlib.h>
#include <time.h>
#include <stdio.h>


int main(void){
    srand((unsigned)time(NULL));
    for (int i = 0; i < 1000; i++) {
        int value = rand();
        printf("%d", value);
    }
    
    return EXIT_SUCCESS;
}
