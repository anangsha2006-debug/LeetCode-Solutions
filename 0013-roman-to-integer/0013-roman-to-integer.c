#include <stdio.h>
#include <string.h>

int getVal(char c){
    switch(c){
        case 'I':
            return 1;
            break;
        case 'V':
            return 5;
            break;
        case 'X':
            return 10;
            break;
        case 'L':
            return 50;
            break;
        case 'C':
            return 100;
            break;
        case 'D':
            return 500;
            break;
        case 'M':
            return 1000;
            break;
        default:
            return 0;
    }
}

int romanToInt(const char *s) {
    int sum=0;
    int l=strlen(s);
    if(l==0) return 0;
    int prev = getVal(s[l-1]);
    sum+=prev;
    for(int i=l-2 ; i>=0 ; i--){
        int cur = getVal(s[i]);
        if(cur<prev){
            sum-=cur;
        }else{
            sum+=cur;
        }
        prev=cur;
    }
    return sum; 
}