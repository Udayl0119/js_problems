// 1

// function pali(str){

//     let str1 = str.split('').reverse().join('')
//     if(str===str1){
//         return "palindrome"
//     }else{
//         return "not a palindrome"
//     }

// }
// console.log(pali("mamdea"));


// 2

function pali(str){
    let str2=''

    for(let i=str.length-1;i>=0;i--){

        str2+=str[i];
    }
    if(str===str2){
            return "pal"
        }else{
            return "not pal"
        }
    
}
console.log(pali("mam"));
