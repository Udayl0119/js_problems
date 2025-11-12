// 1

// function rev(str){
//     return str.split("").reverse().join("")
// }
// console.log(rev("uday"));


function rev(str) {
    let str2 = ''
    for (let i = str.length - 1; i >= 0; i--) {
        str2 += str[i]
    }
    return str2
}
console.log(rev("uday"));
