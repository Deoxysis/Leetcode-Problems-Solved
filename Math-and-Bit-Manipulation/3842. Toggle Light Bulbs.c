#include <stdlib.h>

int* toggleLightBulbs(int* bulbs, int bulbsSize, int* returnSize) {
    int seen[101] = {0};

    for (int i = 0; i < bulbsSize; i++) {
        int num = bulbs[i];
        if (num >= 1 && num <= 100) {
            seen[num] ^= 1; //xor
        }
    }

    int count = 0;
    for (int i = 1; i <= 100; i++) {
        if (seen[i]) {
            count++;
        }
    }

    *returnSize = count;
    int* ans = (int*)malloc((count > 0 ? count : 1) * sizeof(int));
    if (!ans) {
        *returnSize = 0;
        return NULL;
    }

    int idx = 0;
    for (int i = 1; i <= 100; i++) {
        if (seen[i]) {
            ans[idx++] = i;
        }
    }

    return ans;
}
