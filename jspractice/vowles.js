function vowels(str) {
    let count = 0;
    const vowel = 'aeiouAEIOU'; 
    for (let i = 0; i < str.length; i++) {
        if (vowel.includes(str[i])) {
            count++;
        }
    }

    return count;
}

console.log(vowels("uday")); 