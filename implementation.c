#include <stdlib.h>
#include <stdio.h>
#include <time.h>


int main(void){
    srand((unsigned)time(NULL));
    int count_a = 0;
    int count_b = 0;
    int count_c = 0;
    
    int count {}; 'however, here we need a list, or like this'
    for (int i; i=0; i < 1000; ++i){
        int number = rand() % 100 + 1;
        if (number >= 1 && number <= 50)
            printf("%d", variable );
            ++count_a;
        }
        else if (number > 50 && number <= 80){
            ++count_b;
        }
        else if (number > 80 && number <= 100){
            ++count_c;
        }
    
    printf("%d", count_a, count_b, count_c);
    
    return EXIT_SUCCESS;
}


