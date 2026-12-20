long long max(long long a, long long b){
    if(a>b) return a;
    return b;
}

long long min(long long a, long long b){
    if(a<b) return a;
    return b;
}

long long subArrayRanges(int* nums, int numsSize) {
    
    // max of subarray from i to j  = max(sub(i,j) , nums[j])

    long long maxval = -10000000000;
    long long minval = 10000000000;
    
    unsigned long long sum = 0;
    for(int i = 0; i < numsSize; i+=1){
        for(int j = i; j < numsSize; j += 1){
            maxval = max(maxval, nums[j]);
            minval = min(minval, nums[j]);

            sum += maxval - minval;
        }
        maxval = -10000000000;
        minval = 10000000000;
    }
    return sum;
}
