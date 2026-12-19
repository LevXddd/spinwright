#include <stdlib.h>
#include <stdio.h>
#include <time.h>
#include <math.h>

double chi_square(int count_a, int count_b, int count_c);
double checking(double chi_square);

int main(void){
    
    srand((unsigned)time(NULL));
    int count_a = 0;
    int count_b = 0;
    int count_c = 0;
    
    for (int i = 0; i < 1000; ++i){
        int number = rand() % 100 + 1;
        if (number <= 50) {
        ++count_a;
    } else if (number <= 80) {
        ++count_b;
    } else {
        ++count_c;
    }
    }
    printf("A: %d, B: %d, C: %d\n", count_a, count_b, count_c);
    
    double chi = chi_square(count_a, count_b, count_c);
    printf("Chi-square: %f\n", chi);
    checking(chi);
    
    return EXIT_SUCCESS;
}

double chi_square(int count_a, int count_b, int count_c){
    double expected_a = 500.0;
    double expected_b = 300.0;
    double expected_c = 200.0;
    double chi = pow((count_a - expected_a), 2) / 500 + pow((count_b - expected_b),2) / 300 + pow((count_c - expected_c), 2) / 200;

    
    return chi;
}

double checking(double chi_square){
    if (chi_square >= 5.991){
        printf("Chi_square is biased");
    }
    else{
        printf("Truthworthy");
    }
    return EXIT_SUCCESS;
}




int degrees_of_freedom(void){
    int df = 2;
    return df;
}


