/*#include<stdio.h>
#include<stdlib.h>

void main()
{   char name[50];
    printf("hello, welcome to our outlet\n");
    printf("kindly enter your name\n");
    scanf("%s",&name);
    printf("what would you like to order today\n");
    printf(" we have following optionsak\n");
    printf("cold coffee-69\n pizza-99\n burger-49\n french fries-39\n momos-59\n chat-19\n sushi-199\n");
    

}*/
#include <stdio.h>
#include <stdlib.h>

struct Customer {
    char name[50];
    char dish[50];
    int quantity;
    char address[100];
    char paymentMode[20];
};

int main() {
    struct Customer c1;  

    printf("---- Welcome to Our Outlet ----\n");
    printf("Kindly enter your name: ");
    scanf("%s", c1.name);

    // Show menu
    printf("\nNice to meet you, %s!\n", c1.name);
    printf("What would you like to order today?\n");
    printf("We have the following options:\n");
    printf("1. Cold coffee - 69\n");
    printf("2. Pizza       - 99\n");
    printf("3. Burger      - 49\n");
    printf("4. French fries- 39\n");
    printf("5. Momos       - 59\n");
    printf("6. Chat        - 19\n");
    printf("7. Sushi       - 199\n");

    
    printf("\nEnter dish name: ");
    scanf("%s", c1.dish);

    printf("\nEnter quantity: ");
    scanf("%d", &c1.quantity);

    printf("\nEnter delivery address: ");
    scanf(" %s", c1.address);  

    printf("\nEnter mode of payment (Cash/UPI/Card): ");
    scanf("%s", c1.paymentMode);

    
    printf("\n---- ORDER SUMMARY ----\n");
    printf("Name: %s\n", c1.name);
    printf("Dish: %s\n", c1.dish);
    printf("Quantity: %d\n", c1.quantity);
    printf("Delivery Address: %s\n", c1.address);
    printf("Payment Mode: %s\n", c1.paymentMode);

    printf("\nThank you %s! Your order will be delivered soon.\n", c1.name);

    return 0;
}
