void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

// Places the pivot in its correct sorted position
int partition(int arr[], int low, int high) {
    int pivot = arr[high]; // Choose the last element as the pivot
    int i = low - 1;       // Index of the smaller element boundary

    for (int j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            swap(&arr[i], &arr[j]);
        }
    }
    swap(&arr[i + 1], &arr[high]);
    return i + 1;
}

void quickSort(int arr[], int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);

        quickSort(arr, low, pi - 1);  // Sort left subarray
        quickSort(arr, pi + 1, high); // Sort right subarray
    }
}

int minDeletion(char* s, int k) {
    
    int *hash = (int*)calloc(26,sizeof(int));

    int n = 0;
    char c = s[0];
    while(c != '\0'){
        n += 1;
        c = s[n];
    }
    // printf("%d", n);

    for(int i = 0; i < n; i+= 1){
        int curr = (int)s[i] - 97;

        hash[curr] += 1;
    }

    int distinct = 0;

    for(int i = 0; i< 26; i+=1){
        if(hash[i] != 0) distinct += 1;
        // printf("hash of %d- %d\n", i,hash[i]);
    }

    // printf("%d", distinct - k);
    if(distinct - k <= 0) return 0;

    quickSort(hash,0,25);


    int d = distinct - k;
    int ans = 0;
    int i = 0;
    while(d){
        // printf("%d", hash[i]);
        if(hash[i] != 0){
            ans += hash[i];
            d -= 1;
        }
        i += 1;
    }
    free(hash);

    return ans;
}
