bool isPrefixString(char* s, char** words, int wordsSize) {
    
    int maxsize = 1200;
    char *temp = (char*)malloc(sizeof(char)* maxsize);
    temp[0] = '\0';
    for(int i = 0 ; i < wordsSize; i += 1){
        char *currWord = words[i];

        strcat(temp, currWord);

        int len = strlen(temp);

        //valid prefix
        if(len <= strlen(s) && strcmp(temp, s) == 0) return 1;

        //invalid prefix
        if(len > strlen(s)) break;
    }
    return 0;
}
